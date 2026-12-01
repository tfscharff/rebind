"""The page's inline JavaScript is the whole app UI; a syntax error in it is a blank screen.

The HTML/CSS/JS is inlined in `ui.py` as one string, so nothing type-checks or parses it at build
time. These tests parse it the way a browser would.
"""

from __future__ import annotations

import re
import shutil
import subprocess

import pytest

from rebind.ui import index_html


def _script() -> str:
    match = re.search(r"<script>(.*?)</script>", index_html(), re.DOTALL)
    assert match, "the page should carry an inline script"
    return match.group(1)


@pytest.mark.skipif(shutil.which("node") is None, reason="node is not installed")
def test_the_inline_script_parses():
    # `--check` parses without executing, which is exactly the question: would the browser have
    # thrown before running a line of it?
    # encoding must be explicit: the page contains non-ASCII (arrow glyphs in the key legend, an
    # em dash or two) and Windows' default for a pipe is cp1252, which cannot carry them.
    result = subprocess.run(
        ["node", "--check", "-"], input=_script(), capture_output=True, text=True,
        encoding="utf-8")
    assert result.returncode == 0, result.stderr


def test_every_function_the_page_calls_is_defined():
    # A typo in a handler name is invisible until a user clicks the thing. Cheap structural check:
    # every name called as `name(` must be declared as `function name(` somewhere, unless it is a
    # browser built-in or a local variable's method.
    script = _script()
    defined = set(re.findall(r"function\s+([A-Za-z_$][\w$]*)\s*\(", script))
    called = set(re.findall(r"(?<![.\w$])([a-z][\w$]*)\s*\(", script))
    builtins = {
        "function", "if", "for", "while", "switch", "catch", "return", "typeof", "fetch",
        "setInterval", "clearInterval", "setTimeout", "parseInt", "parseFloat", "String",
        "Number", "Boolean", "encodeURIComponent", "decodeURIComponent", "isNaN", "alert",
    }
    missing = {name for name in called - defined - builtins if name.islower() or "_" in name}
    # Names that are properties/locals rather than free calls slip through the regex; keep the
    # assertion to names that look like our own helpers.
    ours = {name for name in missing if name in {
        "renderFigures", "renderWalk", "renderGoto", "renderWorking", "drawReport", "checkRow",
        "drawTodo", "drawStage", "wireTodo", "wireStage", "loadEditor", "tagLabel", "keyFor",
        "elementsOnPage", "kindOf", "structureBadge", "showError", "watch", "done", "say",
        "start", "tick", "esc", "openPalette", "closePalette", "setKind", "showType", "boxHtml",
        "focusBox", "goToPage", "turnPage", "revealChecks", "statusWord", "idleBanner",
        "actionFor", "applyEdits", "applyDescriptions", "applyFix", "stripArtifacts",
        "renderFixField", "renderFixButton", "effectiveStatus", "allPagesWalked", "walkedCount",
        "noteWalked", "readingOrderProgress"}}
    assert not ours, f"called but never defined: {sorted(ours)}"


def test_the_workspace_is_report_document_todo():
    # The three columns the result view is built from. Renaming one without renaming its CSS is a
    # silently broken layout, which no other test would catch.
    page = index_html()
    for marker in ('id="report"', 'id="stage"', 'id="todo"', 'class="workspace"'):
        assert marker in page, marker
    assert "display:grid" in page
    # The document column is the wide one -- that is the whole point of the layout.
    assert "minmax(0,2.2fr)" in page


def test_the_workspace_fits_the_window_and_the_columns_start_level():
    # No page scroll: the window is the frame, each column scrolls inside itself, and the page
    # picture is sized by the height left over so a whole page is always visible.
    page = index_html()
    assert "body.wide{height:100vh;overflow:hidden" in page
    assert ".col-report,.col-todo,.col-stage{min-height:0;height:100%" in page
    assert "body.wide .panel{margin-top:0}" in page, "columns must start on the same line"
    assert ".sheet img{display:block;height:100%;width:auto}" in page


def test_every_element_on_the_page_is_a_tab_stop():
    # The elements are tabbed through on the page itself, not in a list beside it, so each overlay
    # box has to be focusable and named for a screen reader.
    script = _script()
    assert 'tabindex="0"' in script and 'role="button"' in script
    assert "aria-label=" in script


def test_not_read_shows_as_the_element_type_but_is_sent_as_a_removal():
    # The x key looked broken because setting "Not read" deleted the type override instead of
    # storing it: the element kept showing its old type, so the keystroke appeared to do nothing.
    # It now shows as the type like any other -- and still reaches the server as a removal, since
    # there is no /Artifact structure element to tag content with.
    script = _script()
    assert "ed.tags_edit[elementId]=tag;" in script
    assert "function stripArtifacts(" in script
    assert "tags:stripArtifacts(ed.tags_edit)" in script


def test_tabbing_off_the_end_of_a_page_carries_on_to_the_next():
    script = _script()
    assert "key==='Tab' && !ev.shiftKey && index===boxes.length-1" in script
    assert "key==='Tab' && ev.shiftKey && index===0" in script


def test_clicking_a_failing_check_goes_to_it_in_the_document():
    script = _script()
    report = script[script.index("function drawReport("):script.index("function reportIsOpen(")]
    assert "task=needOf(c)" in report and "if(task && task.go) task.go();" in report
    need = script[script.index("function needOf("):script.index("function remaining(")]
    assert "goToPage(page)" in need and "goToPage(first)" in need
    assert "goToPage(pictures[0].page); focusBox(pictures[0].id);" in need


def test_the_run_from_the_report_to_the_document_is_only_what_is_wrong():
    # The tab order is the product here. Everything that used to sit between the report and
    # element 1 -- the download in the header, the fix fields under "Needs you" -- was a stop the
    # person paid on every pass through the document, to reach a control they wanted once.
    script = _script()
    # Every failing check is reachable, whether or not it names a page; passes are not stops.
    assert "var open=(status!=='pass'&&status!=='n/a');" in script
    # ...and nothing else in the report is.
    assert "'.check .fixfield input, .check .dofix, .check .jump'" in script
    assert "el.tabIndex=-1;" in script
    # A field out of the tab order still has to be finished from the keyboard: Enter sets it.
    actions = script[script.index("function wireActions("):script.index("function stripArtifacts(")]
    assert "if(ev.key!=='Enter') return;" in actions and "set.click()" in actions
    # The header holds the save state and nothing you can tab to.
    header = script[script.index("function drawHeader("):script.index("function setSaveState(")]
    assert "id=\"dl\"" not in header and "reset" not in header


def test_the_document_and_a_fresh_start_are_the_last_two_stops():
    script = _script()
    todo = script[script.index("function drawTodo("):script.index("function actionFor(")]
    finish = todo[todo.index('class="panel finish"'):]
    assert finish.index('id="dl"') < finish.index('class="reset"'), \
        "the download must come before the link that throws the document away"


def test_reading_order_is_a_walk_the_person_completes():
    # No measurement can settle reading order, so the check passes when every page has actually
    # been tabbed through -- a verdict only the browser can reach.
    script = _script()
    assert "function allPagesWalked(" in script and "function noteWalked(" in script
    assert "noteWalked(ed.page)" in script
    assert "c.key==='logical-reading-order'" in script


def test_a_hotkey_sets_the_type_without_opening_anything():
    # Enter is for when you cannot remember the key. Knowing it must never cost you a menu, and
    # setting a type must move you on without a Tab, so a page is one stream of keystrokes.
    script = _script()
    assert "keysFor(e).forEach(function(k){ if(k.key===key.toLowerCase()) hit=k.tag; });" in script
    assert "if(hit){ ev.preventDefault(); setKind(e.id, hit); }" in script
    assert "if(at>=0 && at+1<boxes.length){ boxes[at+1].focus(); return; }" in script


def test_the_middle_column_holds_the_document_and_nothing_else():
    # The keys and the element chooser moved to the right column, beside the reading-order block
    # they belong with. The middle is the page and its pager.
    script = _script()
    stage = script[script.index("function drawStage("):script.index("function idleBanner(")]
    assert 'class="sheetwrap"' in stage and 'class="pager"' in stage
    assert 'class="typebar"' not in stage and 'class="stagetop"' not in stage
    # The key beside the name, so it is learned by meeting it rather than by reading a legend.
    assert '<kbd class="tag">' in script and "key.key" in script
    assert ".typebar .what kbd.tag{" in index_html()


def test_the_right_column_is_the_walk_the_element_and_the_keys():
    script = _script()
    todo = script[script.index("function drawTodo("):script.index("function actionFor(")]
    assert "Reading order" in todo
    assert 'id="typebar"' in todo, "the element chooser lives here now"
    assert 'id="keysbody"' in todo, "and so do the keys"
    assert "keysHtml(null)" in todo, "which start as the document's, before you land on anything"


def test_the_key_legend_follows_the_element_you_are_standing_on():
    # The legend used to be drawn once and never redrawn, so the row keys could not be found; then
    # a row swapped it for a two-key map and every other key went dead. Now every element shows
    # the whole keymap, and a row says which keys are its own.
    script = _script()
    keys = script[script.index("function keysHtml("):script.index("function drawKeys(")]
    assert "keysFor(e||{})" in keys, "the legend asks the same question the keyboard does"
    assert "On a table row" in keys
    show = script[script.index("function showType("):script.index("// The best opening line")]
    assert "drawKeys(e);" in show, "landing on an element redraws its legend"


def test_adding_and_removing_an_element_are_an_obvious_pair():
    # Retagging answers "what is this?". Adding and removing do not, so they get their own pair of
    # controls and the obvious pair of keys rather than hiding among the twenty types.
    script = _script()
    assert "key==='+'||key==='='" in script
    assert "key==='-'||key==='_'" in script
    assert "function addElement(" in script
    assert "key==='Insert'" in script and "deleteElement(e, key==='Backspace')" in script
    assert 'id="addel"' in script and 'id="delel"' in script


def test_reading_order_and_the_element_share_one_panel():
    script = _script()
    todo = script[script.index("function drawTodo("):script.index("function actionFor(")]
    assert 'class="walkhead"' in todo and 'id="typebody"' in todo
    # The explanatory paragraph and the progress bar are gone; the count stays, because the check
    # cannot tick without it.
    assert "walkbar" not in script
    assert 'id="roprogress"' in todo


def test_nothing_has_to_be_saved_by_hand():
    # No Apply button anywhere: an edit goes to the server on its own and the header says where
    # the rebuild has got to. State that exists only in the tab is state that can be lost.
    script = _script()
    assert "edapply" not in script, "the Apply button should be gone"
    assert "function applyEdits(" in script and "setTimeout(sendEdits" in script
    assert "applyEdits();" in script
    # The rebuild must not throw the workspace away -- that would lose the user's place mid-edit.
    assert "function awaitRebuild(" in script
    assert "renderWorking" not in script[script.index("function sendEdits("):
                                         script.index("function refreshElements(")]


def test_descriptions_are_asked_for_in_the_walk_and_nowhere_else():
    # Two places to type the same description is one place too many, and the report is the wrong
    # one: a column of thumbnails stripped of the page they came from, asking for work the walk is
    # already about to ask for on the picture itself.
    script = _script()
    assert "renderFigures" not in script
    assert "applyDescriptions" not in script
    assert "figlist" not in script and "figthumb" not in script
    assert "'describe'" not in script, "the report must not offer a describe control"


def test_landing_on_an_undescribed_picture_asks_for_a_description():
    # A picture is the one thing the machine cannot finish, so the walk stops for it rather than
    # leaving a list of homework behind. It asks where the person is already looking -- on the
    # element, as they tab onto it -- with Rebind's own guess already in the box.
    script = _script()
    assert "function openAltPrompt(" in script
    assert "if(describable(e)) openAltPrompt(e.id, false);" in script
    prompt = script[script.index("function openAltPrompt("):script.index("function closeAltPrompt(")]
    assert "altGuess(e)" in prompt, "the guess must be pre-filled, not an empty box"
    # It asks in the right column, not in a sheet over the page: the picture being described is in
    # the middle column, and a dialog on top of it hides the one thing you look at to answer.
    assert "getElementById('typebody')" in prompt
    assert "'aria-modal'" not in prompt, "an inline panel must not claim to be a modal"
    # The keys are no use while a sentence is being written, and the column is only so tall.
    assert "setKeysCollapsed(true);" in prompt
    assert "function setKeysCollapsed(" in script
    # Accepting is one key, and it carries on with the walk; skipping leaves the document alone.
    assert "ev.key==='Enter' && !ev.shiftKey" in prompt
    assert "function focusNext(" in script
    assert 'id="altskip"' in prompt


def test_landing_on_a_picture_never_captures_the_walk():
    """Showing the description is not the same as taking focus, and the difference is the whole
    keyboard flow: the walk has to stay one unbroken run of Tab from the first element of the
    document to the last, whether or not there are pictures in the way.

    So landing on a figure only shows the box. Enter goes in and edits it; Tab from inside it takes
    what is written and carries on to the next element, exactly as Tab does everywhere else.
    """
    script = _script()
    assert "function openAltPrompt(elementId, enter){" in script
    assert "if(enter){" in script, "focus is taken only when the person asked to go in"
    prompt = script[script.index("function openAltPrompt("):script.index("function closeAltPrompt(")]
    assert "if(ev.key==='Tab' && !ev.shiftKey){ ev.preventDefault(); accept(); return; }" in prompt
    # Enter on a picture edits the description; everywhere else it still opens the type list.
    assert "if(describable(e)) openAltPrompt(e.id, true); else openPalette(e.id);" in script


def test_enter_opens_the_hotkey_palette_and_escape_leaves_it_alone():
    script = _script()
    # Everywhere except a picture, where Enter goes into the description instead -- that is the
    # work on a picture, and the list of types is not.
    assert "if(describable(e)) openAltPrompt(e.id, true); else openPalette(e.id);" in script
    assert "ev.key==='Escape'" in script
    assert "'aria-modal','true'" in script, "the palette must trap a screen reader inside it"


def test_typing_on_a_picture_writes_its_description():
    # You should not have to press Enter before you can start saying what a picture is. The cost is
    # that the type keys no longer retag a figure, so the way back out has to stay: "−" takes it
    # out of the reading order and "+" puts it back as a paragraph, and both are handled before
    # this. A description starting with "-" is not a thing; a mis-detected figure is.
    script = _script()
    handler = script[script.index("host.addEventListener('keydown'"):script.index("var hit=null;")]
    assert handler.index("key==='-'||key==='_'") < handler.index("kindOf(e)==='Figure' && key.length===1")
    assert "typing.value=key;" in script


def test_a_description_is_saved_when_it_changes_not_on_every_keystroke():
    # Every keystroke used to start a save, and a save re-runs the whole conversion -- so typing a
    # sentence queued a rebuild per letter and the page stuttered under its own autosave.
    script = _script()
    assert "box.addEventListener('change'" in script, "the inline box saves on leaving it"
    assert "if(text!==before){" in script, "accepting the guess unchanged must not rebuild"
    # And redrawing a page that has not changed must not re-decode its picture.
    assert "sheet.getAttribute('data-page')!==String(ed.page)" in script


def test_a_picture_is_named_as_a_figure_with_its_key():
    # The panel used to say "Describe this", which told you what to do but not what Rebind had
    # decided this was -- and the type is exactly what describing it confirms. Named like every
    # other element, with the key that sets it beside the name.
    script = _script()
    prompt = script[script.index("function openAltPrompt("):script.index("function closeAltPrompt(")]
    assert "var fkey=keyFor(formula? 'Formula' : 'Figure');" in prompt
    assert "Describe this<" not in prompt and "'Describe this'" not in prompt
    assert "<kbd class=\"tag\">" in prompt


def test_x_takes_a_picture_out_of_the_reading_order_like_anywhere_else():
    # Typing on a picture writes its description, which swallowed the one key that means "this is
    # not a picture". It is checked first, so x means x on a figure too.
    script = _script()
    handler = script[script.index("host.addEventListener('keydown'"):script.index("var hit=null;")]
    assert handler.index("ed.artifact&&ed.artifact.key") < handler.index("key.length===1")
    assert "setKind(e.id, 'Artifact'); return;" in handler


def test_a_formula_is_described_like_a_picture_but_still_retags_on_its_keys():
    # The layout model tags displayed equations as /Formula, and a formula's text read out as
    # written ("y = ax2 + bx + c") is not the equation. So a formula gets the same description box
    # as a picture -- but typing on it still retags it, because the model can be wrong about what is
    # an equation, and its own text pre-filled and accepted unchanged is not a description.
    script = _script()
    assert "return k==='Figure' || k==='Formula';" in script
    handler = script[script.index("host.addEventListener('keydown'"):script.index("var hit=null;")]
    assert "if(kindOf(e)==='Figure' && key.length===1){" in handler
    prompt = script[script.index("function openAltPrompt("):script.index("function closeAltPrompt(")]
    assert "if(formula && !before && text===(e.text||'').trim()) text='';" in prompt


def test_a_formula_offers_its_drafted_description_and_says_to_check_it():
    # The equation reader drafts a description from the formula's picture. It is offered in the
    # box, labelled as something to check against the page -- and on landing, Tab moves on
    # without it, so a draft is only ever saved by someone who opened it and accepted it.
    script = _script()
    guess = script[script.index("function altGuess(e){"):script.index("function focusBox(")]
    assert "if(e.alt_guess) return e.alt_guess;" in guess
    prompt = script[script.index("function openAltPrompt("):script.index("function closeAltPrompt(")]
    assert "check it against the equation" in prompt
    assert "Tab moves on without it" in prompt


def test_page_up_and_page_down_turn_the_page():
    script = _script()
    assert "key==='PageDown'||key===']'? 1 : key==='PageUp'||key==='['? -1 : 0" in script
    assert script.count("turnPage(pageKey(key))") == 2, "on an element, and on an empty page"
    assert "<b>PgUp</b> <b>PgDn</b> turn the page" in script


def test_what_still_needs_the_person_is_counted_above_the_download():
    # Ten real documents went through with no descriptions typed and eight came out short of
    # WCAG 1.1.1, and the page said "Your accessible PDF is ready." What is left for the person
    # was then listed above the download, which took too much of the column. It is now one line
    # there -- how many things, or that none are left -- and the detail is in the report.
    page = index_html()
    script = _script()
    assert "accessible PDF is ready" not in page
    assert "Still needs you" not in page and 'id="remaining"' not in page
    assert page.index('id="leftline"') < page.index('id="dl"')
    for name in ("needOf", "remaining", "remainingSummary", "drawLeft", "refreshNeeds"):
        assert re.search(rf"function\s+{name}\s*\(", script), name
    line = script[script.index("function drawLeft("):script.index("function refreshNeeds(")]
    assert "Every check passes. The PDF is ready." in line
    assert "things still need you" in line and "addEventListener('click', openReport)" in line
    # Kept current as the person works: after the editor loads, a page is walked, an edit, and a
    # rebuild.
    assert script.count("refreshNeeds();") >= 4
    # Said aloud when the document opens, as before.
    assert "say('Done. '+remainingSummary(remaining()));" in script


def test_what_a_check_needs_is_written_under_it_in_the_report():
    # The detail the list above the download used to give -- what is wrong and how many, what to
    # do, the press that goes to the first one -- is under the check marked "!" that it belongs
    # to, and under no check that passes.
    script = _script()
    row = script[script.index("function checkRow("):script.index("function whyHtml(")]
    assert "var task=open? needOf(c) : null;" in row
    assert "'<p class=\"why\" id=\"why-'+key+'\">'+whyHtml(task)+'</p>'" in row
    # Read with its item: the detail is the button's description.
    assert "' aria-describedby=\"why-'+key+'\">'" in row
    assert ": '<span class=\"name\">'+label+'</span>';" in row, "a passing check stays one line"
    need = script[script.index("function needOf("):script.index("function remaining(")]
    # Pictures, under the figures check; pages not walked, under reading order.
    assert "'Describe '+pictures.length" in need and "ASKED_IN_THE_WALK[c.key]" in need
    assert "'Check the reading order of '" in need and "c.key==='logical-reading-order'" in need
    # The old "Needs you" block at the foot of the report is gone with the panel: one place each.
    assert "<h3>Needs you</h3>" not in script


def test_a_failed_structure_check_is_explained_under_tagged_pdf():
    # It is not one of Adobe's rules, so it had no row: only the list above the download said it.
    # A tag tree that fails the structure check is not a pass for "Tagged PDF".
    script = _script()
    status = script[script.index("function effectiveStatus("):script.index("function allPagesWalked(")]
    assert "c.key==='tagged-pdf' && c.status==='pass' && structureFailed()" in status
    need = script[script.index("function needOf("):script.index("function remaining(")]
    assert "wrong='The tags did not pass the structure check'; how=issues;" in need
    left = script[script.index("function remaining("):script.index("function remainingSummary(")]
    assert "structureFailed() && !structure" in left, "still said when there is no such check"


def test_the_report_keeps_focus_and_typing_when_it_is_redrawn():
    # A rebuild lands whenever it lands. Replacing the rows under someone typing a title put focus
    # back at the top of the page and threw the title away.
    script = _script()
    report = script[script.index("function drawReport("):script.index("function reportIsOpen(")]
    assert "if(active && host.contains(active)){" in report
    assert "if(input.value) typed[input.id]=input.value;" in report
    assert "if(input) input.value=typed[id];" in report and "again.focus()" in report
    # Counts change in place, so a page walked or a picture described redraws nothing.
    refresh = script[script.index("function refreshNeeds("):script.index("function statusClass(")]
    assert "if(why.innerHTML!==words) why.innerHTML=words;" in refresh


def test_a_narrow_window_really_does_hide_the_report():
    # The rule that hides it was written above the rule that sets every column to flex, which has
    # the same weight, so it never applied: the report took half of a column in a page that does
    # not scroll, and the download went off the bottom.
    page = index_html()
    assert page.index(".col-report,.col-todo,.col-stage{min-height:0") < page.index(
        ".col-report{display:none}")


def test_the_report_opens_over_the_page_when_the_window_is_too_narrow_to_show_it():
    # A narrow window hides the report, and with it the only fields that set a title or a
    # language, and now everything a check needs. The line above the download brings the report
    # out over the page; Close or Esc puts it away, and so does a press that goes to a page.
    page = index_html()
    script = _script()
    assert ".workspace.report-open .col-report{display:flex;position:fixed" in page
    assert page.index(".col-report{display:none}") < page.index(
        ".workspace.report-open .col-report{display:flex")
    # Close shows only on the report that is over the page, and by a rule strong enough to beat
    # the one that hides it: written with equal weight, the later rule won and it never showed.
    assert ".report .closerep{display:none}" in page
    assert ".workspace.report-open .report .closerep{display:inline-flex}" in page
    for name in ("openReport", "leaveReport", "closeReport", "reportIsOpen"):
        assert re.search(rf"function\s+{name}\s*\(", script), name
    assert "if(ev.key==='Escape' && reportIsOpen()){ ev.preventDefault(); closeReport(); }" in script
    need = script[script.index("function needOf("):script.index("function remaining(")]
    assert need.count("leaveReport(); goToPage(") == 3
    # Controls are wired per list: wired document-wide, a second list fired every fix twice.
    assert "document.querySelectorAll('.dofix')" not in script
    assert "Widen the window" not in script
