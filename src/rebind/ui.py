"""The browser UI: a thin shell over the conversion pipeline.

Rebind runs as a local web app (the OpenRefine pattern), so a librarian hands over a broken scan
and gets back a born-accessible document. The page's signature is the *condition report* -- Adobe's
own accessibility checklist, ticked off item by item against the document Rebind actually produced,
because "know what you don't know" is the product's whole thesis. What cannot be ticked moves to
the right, next to the one thing that would fix it. The document itself sits in the middle, marked
up, and every element in it is a tab stop. The HTML/CSS/JS is inlined (no static files, no external
requests) so it works offline and needs nothing extra bundled into the frozen build.
"""

from __future__ import annotations


def index_html() -> str:
    """The single-page app, fully self-contained (no external requests)."""
    return _PAGE


_PAGE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Rebind — make a PDF accessible</title>
<link rel="icon" type="image/png" href="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAACAAAAAgCAYAAABzenr0AAAEv0lEQVR4nMVXTWhcVRT+zr33vTeT1qqN0qL0l2ISsdJQEWmFEbTgogu1TKHEoMSF4M6Vy2nAZUXQjUZIFLQIEX/ApZu2i4jaNiU2WqppamkjuOhPbDLz3r33yHlvJp38zGTyA57hzsy779xzvnPud+47D1hCCoWCwTpL1SYtnKdF18wAEaNUUvunph6zjraiXAawCkzGQHn+NypvuPjj8Puz6VyppNDf75cCQABY/nS/3tfHrN4G0KW01oJpMfbWhJ344mtEGJpR/sSlwcHpUqmk+qsgqD7yvT1vPaCD+CMdREe9TeCdAzP7VfquWiYipUiHIXySnPdx3Hfh5GejtUwo0SkWiwrHj5PS5U9MLn/Ulmdjb20KXZZjLQMg9o7FptK6m4z5ev+xYw/V4Ckhx/DwsNs3cbXXRPkjyd27MYjC2uK1BF+fBoDCpFKJdRjusip6T6IvFAqaJBUFQN38868xHQQdLkmyqOe8c4ZljiGt+sz0fUqgOZELJqWsS1zX2MmhCSNI7vS+0UFa7/HWouZcJCGCJw0fV8DOrSJuQi4M500Jp3QQhN775wBMZLXl+REVGOOd8ylpwKiQwRPlm3hq6jK2HjqMriOvIq7MAmoOX0Px3iOKcvh5fBwffvUt2qKoPhNMICHGDrlIAbDSdmE9WiI8msyg487f6Ni5DZ2Pd644A5FR+GD4m6VvKpXcA+A9EeZHRtUtmFUBZqxF7BxOj4wgYYZKc7S0SP7iJMGz3d0ox4mU8ZJ6zJzGbJpFIBoKmUOlFEgRlM+cNCoPuVfTl7GcmGU1MrQwRHj+wEGsRGxG6rUDICGWUPbKhJxMzXWJUse7tm2HXq8MEBEcM0YujKHiHJSihmeC6FbiGO0PbobWuiEHVgTAMyMgQu9LhwHoFlZkT68/rl9fdgsU/mcxrSgJq6X8vvzu+5a34MihFxAasz5bwMzQRDi470nIiZGltd5wXVmSsN9h08aNcDdurE8VcHWvdu/ctYxW7a8cFnrhg2jtZTg5eWVBBig999tyOWxp3zyX7vRZkGtrxTSaAhBzaVcCpEfxmXOjVQ5IPjhNfMUm2LZlC148eADeuxScABEQMloCQEotypVMBMzIe4u8Mchpjddeebm5taD26M2ysyGfb6hK0viiCsAz6/rqljuGGdeDNlzatBW3J69hevx3VCqzWfrreZU20dnZXxOJPAgi/DR+sSEJPXPq28iXYjvNntJeILNJCNlhPHc/ft39NPxv18D97zaPvklDspiMLKS+VQNAekN4MZlJ/lFaP8ze10ifbgHYgoIACIP1aMlkWjnr4D2fToMvlEr67MDADIE+NmGoWJg0hzPLhhgRXOlvq6OqPy9uZqujSLFNzozt2TGKYlELTmlMaf/41H02786YINxrK2XpjIP164oz50pryfgMnDsw+vnQhWKxqNN6KgE4Ozxw21vX4729bHI5oTMx2MnCNQ2kv96EkSGlptm6N2vO5XXgXoTVN5XO3t72nM6dYO97dBgGjXufFiOXj7USzw82id8Z++LTc/IucurUKZnEfOt1L457e/o6dGCeAbvtaR4o6+FaFg8oo+SwugWtRs4PDvwi07XImy0lUVpFsM1FmlAJcIH8ByYamJYOK3O2AAAAAElFTkSuQmCC">
<style>
:root{
  --paper:#fbfaf8; --panel:#ffffff; --ink:#1e2321; --muted:#6b7671;
  --cloth:#2f5d62; --cloth-deep:#234a4e; --stamp:#a6412e; --stamp-deep:#873625;
  --line:#e4e0d8; --info:#2f5d62; --attention:#a6412e; --pass:#3d7a4e;
  --radius:10px; --maxw:56rem;
  --serif:Georgia,"Iowan Old Style","Times New Roman",serif;
  --sans:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
  --mono:ui-monospace,"SFMono-Regular","Cascadia Code",Consolas,monospace;
}
@media (prefers-color-scheme:dark){
  :root{
    --paper:#15191a; --panel:#1c2122; --ink:#eef0ec; --muted:#9aa39e;
    --cloth:#6bb3ba; --cloth-deep:#8fccd2; --stamp:#e08066; --stamp-deep:#eb9a83;
    --line:#2c3335; --info:#8fccd2; --attention:#e08066; --pass:#7fbf90;
  }
}
*{box-sizing:border-box}
html{color-scheme:light dark}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);
  line-height:1.55;-webkit-font-smoothing:antialiased}
.wrap{max-width:var(--maxw);margin:0 auto;padding:0 1.25rem;transition:max-width .2s}
/* The workspace is far wider than the reading measure the upload page is set to. */
body.wide .wrap{max-width:104rem}
header.site{border-bottom:1px solid var(--line);padding:1.4rem 0}
.brand{display:flex;align-items:baseline;gap:.7rem}
.brand h1{font-family:var(--serif);font-weight:600;font-size:1.7rem;margin:0;letter-spacing:-.01em}
.brand .tag{color:var(--muted);font-size:.92rem}
/* The finished document is always one click away, from anywhere in the workspace. */
.headright{margin-left:auto;display:flex;align-items:center;gap:.8rem}
.saved{font-size:.78rem;color:var(--muted);font-family:var(--mono)}
.saved.working{color:var(--stamp)}
main{padding:2.4rem 0 4rem}
/* Drop zone */
.drop{position:relative;border:1.5px dashed var(--cloth);border-radius:var(--radius);
  background:var(--panel);padding:2.6rem 1.5rem;text-align:center;transition:border-color .15s,background .15s}
.drop.over{border-color:var(--stamp);background:color-mix(in srgb,var(--stamp) 6%,var(--panel))}
.drop svg{width:34px;height:34px;color:var(--cloth);margin-bottom:.6rem}
.drop p{margin:.2rem 0;color:var(--muted)}
.drop .file-label{display:inline-block;margin-top:.9rem;background:var(--cloth);color:#fff;
  font-weight:600;padding:.62rem 1.1rem;border-radius:8px;cursor:pointer}
.drop .file-label:focus-within{outline:3px solid var(--stamp);outline-offset:2px}
.drop input[type=file]{position:absolute;width:1px;height:1px;opacity:0;overflow:hidden}
/* Status */
.panel{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);
  padding:1.1rem 1.2rem;margin-top:1rem}
.status{display:flex;align-items:center;gap:.9rem}
.spinner{width:20px;height:20px;border:3px solid var(--line);border-top-color:var(--cloth);
  border-radius:50%;animation:spin 1s linear infinite;flex:none}
@keyframes spin{to{transform:rotate(360deg)}}
@media (prefers-reduced-motion:reduce){.spinner{animation:none}}
.status .what{font-weight:600}
.status .elapsed{color:var(--muted);font-size:.86rem;font-family:var(--mono)}
.btn{display:inline-flex;align-items:center;gap:.5rem;font-weight:600;text-decoration:none;
  padding:.62rem 1.05rem;border-radius:8px;border:1px solid transparent;font-size:.95rem;
  cursor:pointer;font-family:inherit}
.btn.primary{background:var(--cloth);color:#fff}
.btn.primary:hover{background:var(--cloth-deep)}
.btn.ghost{background:transparent;color:var(--cloth);border-color:var(--line)}
.btn.small{padding:.2rem .6rem;font-size:.85rem}
.btn:disabled{opacity:.5;cursor:default}
.btn:focus-visible{outline:3px solid var(--stamp);outline-offset:2px}
h2{font-family:var(--serif);font-size:1.15rem;margin:0 0 .3rem}
.sub{color:var(--muted);font-size:.88rem;margin:0 0 .8rem}

/* ---- The workspace: report | document | what needs you --------------------------------------
   The document is the point, so the middle column is twice either side of it. The whole thing is
   sized to the window: the page never scrolls, each column scrolls inside itself if it must, and
   every column starts at the same line so the three read as one surface. */
body.wide{height:100vh;overflow:hidden;display:flex;flex-direction:column}
body.wide header.site{flex:none;padding:.7rem 0}
body.wide main{flex:1;min-height:0;padding:.7rem 0;display:flex}
body.wide .wrap{flex:1;min-height:0;display:flex}
body.wide #work{flex:1;min-height:0;display:flex}
body.wide .panel{margin-top:0}
.workspace{flex:1;min-height:0;display:grid;
  grid-template-columns:minmax(13rem,1fr) minmax(0,2.2fr) minmax(14rem,1fr);gap:1rem}
.col-report,.col-todo,.col-stage{min-height:0;height:100%;display:flex;flex-direction:column}
/* In a narrow window the report gives way to the document, and comes back over the page when it
   is asked for: the line above the download (`.leftline`) opens it, Close or Esc puts it away.
   After the rule above, which would otherwise show it again. */
@media (max-width:80rem){ .workspace{grid-template-columns:minmax(0,1.6fr) minmax(13rem,1fr)}
  .col-report{display:none}
  .workspace.report-open .col-report{display:flex;position:fixed;z-index:40;top:0;left:0;bottom:0;
    height:auto;width:min(25rem,94vw);padding:.7rem;background:var(--paper);
    border-right:1px solid var(--line);
    box-shadow:0 0 0 100vmax color-mix(in srgb,#000 40%,transparent)}
  .workspace.report-open .report .closerep{display:inline-flex} }
.col-report>.panel{flex:1;min-height:0;overflow-y:auto}
/* The right column stacks what you have landed on, what you can press, and the way out. The first
   takes the room to spare. In a short window it is the list of keys that gives way and scrolls,
   not the element: its Insert and Delete buttons were pushed out of sight, and every key is a
   press of ? away. Only once the keys are down to a few lines does the element scroll too. */
.col-todo{gap:.6rem}
.col-todo>.panel{flex:none}
.col-todo>.typebar{flex:1 1 auto;min-height:8rem;overflow-y:auto}
.col-todo>.keys{flex:0 1000 auto;min-height:4.5rem;overflow-y:auto}
.col-todo>.keys.folded{min-height:0}
.walkhead{display:flex;align-items:baseline;justify-content:space-between;gap:.6rem;
  border-bottom:1px solid var(--line);padding-bottom:.35rem;margin-bottom:.5rem}
.walkhead h2{margin:0;font-size:1rem}
.walknum{font-family:var(--mono);font-size:.74rem;color:var(--muted);white-space:nowrap}
.walknum.done{color:var(--pass);font-weight:700}
.addrem{display:flex;align-items:center;gap:.4rem;flex-wrap:wrap;margin-top:.5rem}
.addrem .hint{margin:0;flex:1;min-width:9rem}
.addrem b{font-size:1rem;line-height:1}
.keys h2{font-size:1rem}
.keys .sub{margin:0 0 .4rem}
.keys .sub b{color:var(--ink)}
.keylist{margin:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(7.5rem,1fr));
  gap:.1rem .5rem}
.keylist>div{display:flex;gap:.35rem;align-items:baseline}
.keylist dt{margin:0;flex:none}
.keylist dd{margin:0;font-size:.75rem;color:var(--muted);overflow:hidden;text-overflow:ellipsis;
  white-space:nowrap}
.altlab{display:block;font-size:.78rem;font-weight:600;margin:.5rem 0 0}
.altlab .req{color:var(--attention);font-weight:400}

/* ---- Left: the checklist, ticked off one at a time ---- */
.rephead{display:flex;align-items:baseline;justify-content:space-between;gap:.5rem}
.report .closerep{display:none}
.report .score{font-family:var(--mono);font-size:.78rem;color:var(--muted);margin:0 0 .3rem}
.report .note{font-size:.78rem;color:var(--muted);margin:0 0 .7rem;
  border-left:2px solid var(--pass);padding-left:.5rem}
.group{margin:.9rem 0 0}
.group h3{font-size:.72rem;text-transform:uppercase;letter-spacing:.07em;color:var(--muted);
  margin:0 0 .25rem;font-weight:600;font-family:var(--sans)}
ul.checks{list-style:none;margin:0;padding:0}
li.check{display:flex;gap:.5rem;align-items:baseline;padding:.16rem 0;font-size:.86rem;
  opacity:0;transform:translateY(-2px);transition:opacity .18s ease,transform .18s ease}
li.check.shown{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){li.check{transition:none}}
li.check .mark{flex:none;width:1.1rem;text-align:center;font-weight:700}
li.check.pass .mark{color:var(--pass)}
li.check.pass .name{color:var(--muted)}
li.check.needs-you .mark,li.check.manual .mark{color:var(--attention)}
li.check.needs-you .name,li.check.manual .name{font-weight:600}
li.check.na{opacity:.45}
li.check.na.shown{opacity:.45}
li.check .name{min-width:0}
/* An item with a place in the document is a button that takes you there. */
li.check button.where{font:inherit;font-size:.86rem;background:none;border:none;padding:0;
  color:inherit;text-align:left;cursor:pointer;display:flex;gap:.4rem;align-items:baseline;
  min-width:0;font-weight:600}
li.check button.where:hover{text-decoration:underline}
li.check button.where:focus-visible{outline:2px solid var(--stamp);outline-offset:2px;
  border-radius:3px}
li.check .at{font-family:var(--mono);font-size:.7rem;color:var(--muted);flex:none;font-weight:400}
/* Under a check that needs the person, and only there: what is wrong and how many, what to do
   about it, and the field or the pages that settle it. A check that passes stays one line. */
li.check .body{min-width:0;flex:1}
li.check .why{margin:.05rem 0 .3rem;font-size:.78rem;line-height:1.4;color:var(--muted)}
li.check .why .what{color:var(--ink)}
li.check .fixfield,li.check .body>.dofix{margin:.1rem 0 .4rem}
li.check .pagejump{margin:0 0 .4rem}
li.check .caveat{margin-top:0;align-self:center}

/* ---- Middle: the document, and only the document ---- */
.col-stage{gap:.55rem}
/* The page fills whatever height is left, and its width follows from that -- so the whole page is
   always visible, whatever shape it is, without the window ever scrolling. */
.sheetwrap{flex:1;min-height:0;display:flex;justify-content:center;align-items:stretch}
.sheet{position:relative;height:100%;border:1px solid var(--line);border-radius:6px;
  overflow:hidden;background:#fff}
.sheet img{display:block;height:100%;width:auto}
/* The chooser sits under the page: the element's name in large type, what it is, and its nearest
   HTML equivalent, which is the part most people recognise on sight. */
/* Content sits at the TOP of the panel. Centring it looked deliberate while the panel held two
   short lines, and left a hand's width of empty panel above the heading once it grew a picture and
   a description box -- the heading floating in the middle of nothing. */
.typebar{border:1px solid var(--line);border-radius:var(--radius);background:var(--panel);
  padding:.55rem .9rem;display:flex;flex-direction:column;justify-content:flex-start}
.typebar .what{font-family:var(--serif);font-size:1.9rem;line-height:1.1;margin:0;
  letter-spacing:-.02em;display:flex;align-items:baseline;gap:.55rem;flex-wrap:wrap}
.typebar .what kbd.tag{font-size:.95rem;padding:.1rem .45rem;border-color:var(--stamp);
  color:var(--stamp);letter-spacing:0;font-weight:700;background:var(--paper)}
.typebar .what.idle{font-size:1.05rem;color:var(--muted);font-family:var(--sans)}
.typebar .why{margin:.2rem 0 0;color:var(--muted);font-size:.85rem}
.typebar .hint{margin:.25rem 0 0;font-size:.75rem;color:var(--muted);font-family:var(--mono)}
.typebar .altbox{margin:.35rem 0 0;display:flex;gap:.5rem;align-items:flex-start}
.typebar .altbox textarea{flex:1;font:inherit;font-size:.86rem;padding:.3rem .5rem;
  border:1px solid var(--line);border-radius:5px;background:var(--paper);color:var(--ink);
  resize:none}
.ob{position:absolute;border:1.5px solid var(--stamp);border-radius:2px;
  background:color-mix(in srgb,var(--stamp) 7%,transparent);cursor:pointer}
.ob i{position:absolute;left:-1.5px;top:-1.5px;font-style:normal;font-family:var(--mono);
  font-size:.68rem;line-height:1;padding:.15rem .28rem;background:var(--stamp);color:#fff;
  border-radius:2px 0 2px 0}
.ob.fig{border-style:dashed}
/* A page with nothing on it to read still takes a Tab stop, so walking the document with Tab
   carries on across it instead of leaving the page for the browser's own controls. */
.blankstop{position:absolute;left:12%;right:12%;top:42%;padding:.7rem .9rem;text-align:center;
  border:1.5px dashed var(--muted);border-radius:6px;background:var(--paper);color:var(--muted);
  font-size:.86rem}
.blankstop:focus{outline:none;border-color:var(--stamp);color:var(--ink);
  box-shadow:0 0 0 3px color-mix(in srgb,var(--stamp) 45%,transparent)}
.ob.gone{border-color:var(--muted);background:repeating-linear-gradient(45deg,
  color-mix(in srgb,var(--muted) 18%,transparent) 0 4px,transparent 4px 8px)}
.ob.gone i{background:var(--muted)}
.ob:focus{outline:none;border-width:3px;background:color-mix(in srgb,var(--stamp) 18%,transparent);
  box-shadow:0 0 0 3px color-mix(in srgb,var(--stamp) 45%,transparent)}
/* A frame that can be reshaped says so: a grip in its lower-right corner while it has focus, and
   the resize cursor over its edges (set as the pointer moves -- see frameZone). */
.ob.frame{touch-action:none}
.ob.frame:focus::after{content:"";position:absolute;right:-5px;bottom:-5px;width:9px;height:9px;
  background:var(--stamp);border:1.5px solid var(--paper);border-radius:2px}
.ob.framed{border-style:solid;border-color:var(--stamp);
  box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--stamp) 40%,transparent)}
.pager{flex:none;display:flex;gap:.5rem;align-items:center;justify-content:center}
.pager .pageno{font-family:var(--mono);font-size:.8rem;color:var(--muted)}

/* ---- Right: what is not ticked, and what would tick it ---- */
.todo .item{border:1px solid var(--line);border-left:4px solid var(--attention);border-radius:8px;
  background:var(--panel);padding:.7rem .8rem;margin-bottom:.6rem}
.todo .item.manual{border-left-color:var(--info)}
.todo .item .title{font-weight:600;font-size:.92rem}
.todo .item .detail{color:var(--muted);font-size:.85rem;margin:.25rem 0 0}
.todo .item .need{font-size:.85rem;margin:.4rem 0 0}
.todo .allclear{color:var(--pass);font-weight:600}
.pagejump{display:flex;flex-wrap:wrap;gap:.3rem;margin-top:.45rem}
.fixfield{display:flex;gap:.4rem;margin-top:.5rem}
.fixfield input{flex:1;min-width:0;font:inherit;font-size:.85rem;padding:.3rem .45rem;
  border:1px solid var(--line);border-radius:5px;background:var(--paper);color:var(--ink)}
.ratios{list-style:none;margin:.5rem 0 0;padding:0;font-size:.82rem}
.ratios li{display:flex;gap:.4rem;align-items:baseline;padding:.25rem 0;
  border-top:1px solid var(--line)}
.ratios li:first-child{border-top:none}
.ratios .swatch{font-family:var(--serif);padding:.05rem .3rem;border-radius:3px;
  border:1px solid var(--line);flex:none}
.ratios .ratio{font-family:var(--mono);font-weight:700;color:var(--attention)}
.ratios .where{font-family:var(--mono);font-size:.74rem;color:var(--muted)}
.ratios .sample{color:var(--muted);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.caveat{font-size:.78rem;color:var(--muted);display:block;margin-top:.4rem}
.actions{display:flex;flex-direction:column;gap:.5rem;margin-bottom:.8rem}

/* ---- The floating hotkey palette, opened with Enter ---- */
.palette{position:fixed;inset:0;background:color-mix(in srgb,#000 45%,transparent);
  display:flex;align-items:center;justify-content:center;z-index:50;padding:1rem}
.palette .card{background:var(--panel);border:1px solid var(--line);border-radius:12px;
  padding:1.1rem 1.3rem;max-width:44rem;width:100%;max-height:88vh;overflow-y:auto;
  box-shadow:0 18px 50px rgba(0,0,0,.3)}
.palette h2{margin:0}
.palette .keys{list-style:none;margin:.7rem 0 0;padding:0;display:grid;
  grid-template-columns:repeat(auto-fill,minmax(15rem,1fr));gap:.15rem .9rem}
.palette .keys li{display:flex;gap:.5rem;align-items:baseline;padding:.2rem .3rem;border-radius:5px}
.palette .keys li.current{background:color-mix(in srgb,var(--stamp) 12%,transparent)}
/* An action, not a type: set apart from the list of things an element can be. */
.palette .keys li.action{grid-column:1 / -1;margin-top:.5rem;padding-top:.5rem;
  border-top:1px solid var(--line)}
.palette .keys .lab{font-size:.88rem}
.palette .keys .what{font-size:.76rem;color:var(--muted)}
/* ---- The description prompt: in the right column, where the element panel already is ---- */
.altprompt .sub{margin:.2rem 0 .6rem;font-size:.82rem;color:var(--muted)}
.altshot{display:block;max-width:100%;max-height:9rem;object-fit:contain;margin:0 0 .6rem;
  border:1px solid var(--line);border-radius:6px;background:var(--paper)}
#altinput{width:100%;font:inherit;font-size:.86rem;padding:.4rem .55rem;border-radius:6px;
  border:1px solid var(--line);background:var(--paper);color:var(--ink);resize:vertical}
.altact{display:flex;gap:.5rem;align-items:center;flex-wrap:wrap;margin-top:.5rem}
.altprompt .hint{font-size:.74rem;color:var(--muted);margin:.45rem 0 0}
/* Folded while a description is being written: the keys are no use then, and the column is only
   so tall. The heading stays so the panel does not vanish out from under the eye. */
.keys.folded .keylist,.keys.folded .sub{display:none}
.keys.folded{padding-top:.6rem;padding-bottom:.6rem}
kbd{font-family:var(--mono);font-size:.72rem;background:var(--paper);border:1px solid var(--line);
  border-bottom-width:2px;border-radius:4px;padding:.05rem .32rem;color:var(--ink);flex:none;
  min-width:1.35rem;text-align:center}
.error{border-left:4px solid var(--attention)}
.error .detail{color:var(--ink)}
.visually-hidden{position:absolute;width:1px;height:1px;clip:rect(0 0 0 0);overflow:hidden}
a.reset{display:inline-block;margin-top:1rem;color:var(--cloth);font-size:.9rem}
/* The last block on the page: take the document, or start another. */
.finish{display:flex;flex-direction:column;align-items:stretch;gap:.15rem}
.finish #dl{text-align:center}
/* One line directly above the way out: how many things still need the person, or that none do.
   Nobody should take the document without having been told. The detail is in the report, under
   each check it belongs to, and this line is the way to it. */
.leftline{margin:0 0 .5rem;font-size:.86rem}
.leftline.clear{color:var(--pass);font-weight:600}
.leftline .mark{font-weight:700;margin-right:.35rem}
.leftline button{font:inherit;display:flex;flex-wrap:wrap;gap:0 .35rem;align-items:baseline;
  width:100%;background:none;border:none;padding:.15rem .1rem;color:inherit;text-align:left;
  cursor:pointer;border-radius:4px}
.leftline button .mark{color:var(--attention);margin:0}
.leftline button .count{font-weight:600}
.leftline button .see{margin-left:auto;font-size:.76rem;color:var(--cloth);
  text-decoration:underline}
.leftline button:focus-visible{outline:3px solid var(--stamp);outline-offset:1px}
.finish a.reset{margin-top:.5rem;text-align:center}
.struct-badge{font-family:var(--mono);font-size:.74rem;text-transform:uppercase;
  letter-spacing:.03em;margin:.2rem 0 .6rem}
.struct-badge.ok{color:var(--pass)}
.struct-badge.attention{color:var(--attention);text-transform:none;letter-spacing:normal}
</style>
</head>
<body>
<header class="site"><div class="wrap brand">
  <h1>Rebind</h1><span class="tag">accessible PDF remediation</span>
  <div class="headright" id="headright"></div>
</div></header>

<main class="wrap">
  <section id="intake" aria-labelledby="intake-h">
    <h2 id="intake-h" class="visually-hidden">Choose a PDF</h2>
    <div class="drop" id="drop">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 16V4m0 0l-4 4m4-4l4 4"/><path d="M4 16v2a2 2 0 002 2h12a2 2 0 002-2v-2"/></svg>
      <p><strong>Drop a PDF here</strong></p>
      <p>or</p>
      <label class="file-label">Choose a file
        <input type="file" id="file" accept="application/pdf,.pdf">
      </label>
    </div>
  </section>

  <div id="live" role="status" aria-live="polite" class="visually-hidden"></div>
  <section id="work" hidden aria-labelledby="work-h"></section>
</main>

<script>
(function(){
  var drop=document.getElementById('drop');
  var file=document.getElementById('file');
  var work=document.getElementById('work');
  var live=document.getElementById('live');
  var poll=null;

  function say(msg){ live.textContent=msg; }

  // Rebind has no window of its own, so closing this tab is the only way a user can quit it.
  // The heartbeat is what the server actually watches: stop sending it and the process exits,
  // which is what keeps an invisible instance from lingering (and from blocking the next
  // install). The beacon on the way out is a courtesy that makes quitting immediate; it is not
  // relied upon, because it is never sent by a browser that was killed rather than closed.
  fetch('/heartbeat').catch(function(){});
  setInterval(function(){ fetch('/heartbeat').catch(function(){}); }, 5000);
  window.addEventListener('pagehide', function(){
    if(navigator.sendBeacon) navigator.sendBeacon('/shutdown', '');
  });

  ['dragenter','dragover'].forEach(function(e){
    drop.addEventListener(e,function(ev){ev.preventDefault();drop.classList.add('over');});
  });
  ['dragleave','drop'].forEach(function(e){
    drop.addEventListener(e,function(ev){ev.preventDefault();drop.classList.remove('over');});
  });
  drop.addEventListener('drop',function(ev){
    var f=ev.dataTransfer.files[0]; if(f) start(f);
  });
  file.addEventListener('change',function(){ if(file.files[0]) start(file.files[0]); });

  function esc(s){return String(s).replace(/[&<>"]/g,function(c){
    return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}

  function start(f){
    if(f.type && f.type.indexOf('pdf')===-1 && !/\.pdf$/i.test(f.name)){
      showError("That doesn't look like a PDF. Choose a .pdf file.");
      return;
    }
    document.getElementById('intake').hidden=true;
    var started=Date.now();
    renderWorking(f.name, started);
    say('Working on '+f.name);
    fetch('/convert?filename='+encodeURIComponent(f.name),{
      method:'POST',headers:{'content-type':'application/pdf'},body:f
    }).then(function(r){return r.json();}).then(function(j){
      if(j.error){showError(j.error);return;}
      watch(j.job_id, f.name, started);
    }).catch(function(){ showError('Could not reach the converter. Is Rebind still running?'); });
  }

  function renderWorking(name, started){
    document.body.classList.remove('wide');
    work.hidden=false;
    work.innerHTML='<h2 id="work-h" class="visually-hidden">Progress</h2>'+
      '<div class="panel"><div class="status">'+
      '<div class="spinner" aria-hidden="true"></div>'+
      '<div><div class="what" id="what">Reading '+esc(name)+'…</div>'+
      '<div class="elapsed" id="elapsed">0s</div></div></div></div>';
    tick(started);
  }
  var elapsedTimer=null;
  function tick(started){
    if(elapsedTimer) clearInterval(elapsedTimer);
    elapsedTimer=setInterval(function(){
      var el=document.getElementById('elapsed');
      if(!el){clearInterval(elapsedTimer);return;}
      el.textContent=Math.round((Date.now()-started)/1000)+'s';
    },1000);
  }

  function watch(id, name, started){
    poll=setInterval(function(){
      fetch('/jobs/'+id).then(function(r){return r.json();}).then(function(s){
        var what=document.getElementById('what');
        if(what && s.stage) what.textContent=s.stage;
        if(s.status==='done'){ clearInterval(poll); done(id, name, s); }
        else if(s.status==='error'){ clearInterval(poll); showError(s.error||'Conversion failed.'); }
      }).catch(function(){});
    },1200);
  }

  // Checks whose fix is asked for in the walk itself. They keep their row in the report -- the
  // rule did not pass and the report says so, with how many are left and the way to the first --
  // but no field underneath asking for the same work in a worse place.
  var ASKED_IN_THE_WALK={'figures-alternate-text':true};

  // ---- State ---------------------------------------------------------------------------------
  var ed={id:null,name:null,elements:[],pages:{},tags:[],keys:[],page:1,pageList:[],
          tags_edit:{},removed:{},alts:{},focused:null,figures:[],checks:[],status:null,
          palette:false,walked:{},artifact:null,allKeys:[],rowKeys:[],after:{},
          frames:{},dragging:false,redrawAfterDrag:false};

  function done(id, name, s){
    if(elapsedTimer) clearInterval(elapsedTimer);
    ed.id=id; ed.name=name; ed.status=s;
    ed.figures=s.figures||[]; ed.checks=s.checklist||[];
    document.body.classList.add('wide');
    work.innerHTML='<h2 id="work-h" class="visually-hidden">Your accessible PDF</h2>'+
      '<div class="workspace">'+
      '<aside class="col-report" id="report" aria-labelledby="rep-h"></aside>'+
      '<div class="col-stage" id="stage"></div>'+
      '<aside class="col-todo" id="todo" aria-labelledby="todo-h"></aside>'+
      '</div>';
    drawHeader();
    drawReport();
    // The right column is drawn by loadEditor, once the page list is known: the reading-order
    // block counts pages, and it cannot count them before they have arrived.
    loadEditor(id, name);
  }

  // Only the save state lives in the header. The download used to sit here too, which put a tab
  // stop in front of every one of the document's elements -- the header is the first thing in the
  // page, and getting to element 1 meant tabbing past it every time.
  function drawHeader(){
    var host=document.getElementById('headright');
    if(!host) return;
    host.innerHTML='<span class="saved" id="savestate">All changes saved</span>';
  }

  function setSaveState(text, working){
    var el=document.getElementById('savestate');
    if(!el) return;
    el.textContent=text;
    el.className='saved'+(working?' working':'');
  }

  // ---- Left column: Adobe's checklist, ticked off as it goes ----------------------------------
  function reportSignature(){
    return JSON.stringify([ed.checks, ed.status&&ed.status.structure_ok,
                           ed.status&&ed.status.structure_issues]);
  }

  function drawReport(){
    var host=document.getElementById('report');
    if(!host) return;
    ed.reportSig=reportSignature();
    var groups=[], byGroup={};
    ed.checks.forEach(function(c){
      if(!byGroup[c.group]){ byGroup[c.group]=[]; groups.push(c.group); }
      byGroup[c.group].push(c);
    });
    // A redraw replaces every row, so whatever in the report had focus is found again afterwards,
    // and every field keeps what was typed in it: a rebuild landing while a title is being typed
    // must not throw the person out of the field or lose what they had typed so far.
    var active=document.activeElement, held=null, typed={};
    if(active && host.contains(active)){
      var row=active.closest? active.closest('li.check') : null;
      held={id:active.id, check:row? row.getAttribute('data-check') : null};
    }
    Array.prototype.slice.call(host.querySelectorAll('.fixfield input')).forEach(function(input){
      if(input.value) typed[input.id]=input.value;
    });
    var h='<section class="panel report"><div class="rephead">'+
      '<h2 id="rep-h">Accessibility report</h2>'+
      '<button type="button" class="btn ghost small closerep" id="closerep">Close</button></div>'+
      '<p class="score" id="score">'+esc(scoreText())+'</p>';
    groups.forEach(function(g){
      h+='<div class="group"><h3>'+esc(g)+'</h3><ul class="checks">';
      byGroup[g].forEach(function(c){ h+=checkRow(c); });
      h+='</ul></div>';
    });
    h+=structureBadge(ed.status.structure_ok, ed.status.structure_issues||[])+'</section>';
    host.innerHTML=h;
    wireActions(host);
    // The report's tab stops are its failing checks and nothing else, so that the run from the
    // first "!" to element 1 is exactly as long as the list of things wrong. The controls under
    // a check are still reachable -- its "!" row is what takes you to them -- but they are out
    // of the natural order, because otherwise every one of them stands between the report and the
    // document, and the document is where the work is.
    Array.prototype.slice.call(
      host.querySelectorAll('.check .fixfield input, .check .dofix, .check .jump'))
      .forEach(function(el){ el.tabIndex=-1; });
    // Activating a failing check takes you to whatever would fix it: the first place it applies,
    // with the middle column turned to it, or the field under the check that sets it.
    Array.prototype.slice.call(host.querySelectorAll('.check button.where')).forEach(function(b){
      b.addEventListener('click',function(){
        var key=b.getAttribute('data-need');
        var task=null;
        ed.checks.forEach(function(c){ if(c.key===key) task=needOf(c); });
        if(task && task.go) task.go();
        else say('Nothing to do for that one here.');
      });
    });
    document.getElementById('closerep').addEventListener('click', function(){ closeReport(); });
    if(!host.getAttribute('data-wired')){
      host.setAttribute('data-wired','1');
      host.addEventListener('keydown', function(ev){
        if(ev.key==='Escape' && reportIsOpen()){ ev.preventDefault(); closeReport(); }
      });
    }
    // The tick-through plays once, when the report first appears; replayed after every save it was
    // the column flickering in the corner of your eye while you worked.
    if(ed.revealed){
      Array.prototype.slice.call(host.querySelectorAll('li.check')).forEach(function(r){
        r.classList.add('shown'); });
    } else { ed.revealed=true; revealChecks(host); }
    Object.keys(typed).forEach(function(id){
      var input=document.getElementById(id);
      if(input) input.value=typed[id];
    });
    if(held){
      var again=(held.id&&document.getElementById(held.id))||
        (held.check&&host.querySelector('.check[data-check="'+held.check+'"] button.where'))||
        host.querySelector('.check button.where')||document.getElementById('closerep');
      if(again && again.offsetParent) again.focus();
    }
  }

  // ---- The report over the page, in a window too narrow to show both --------------------------
  function reportIsOpen(){
    var space=document.querySelector('.workspace');
    return !!space && space.classList.contains('report-open');
  }

  // Asked for from the line above the download. In a wide window the report is already there and
  // this only moves to its first open check; in a narrow one it brings the report out first.
  function openReport(){
    var space=document.querySelector('.workspace');
    var host=document.getElementById('report');
    if(!space || !host) return;
    space.classList.add('report-open');
    var first=host.querySelector('.check button.where')||document.getElementById('closerep');
    if(first){ first.scrollIntoView({block:'nearest'}); first.focus(); }
  }

  // Put away without moving focus: for a press that goes on to a place in the document.
  function leaveReport(){
    var space=document.querySelector('.workspace');
    if(space) space.classList.remove('report-open');
  }

  function closeReport(){
    leaveReport();
    var back=document.getElementById('tolist')||document.getElementById('dl');
    if(back) back.focus();
  }

  // Counted as the rows are marked: reading order passes once every page has been walked.
  function scoreText(){
    var passed=0, total=0;
    ed.checks.forEach(function(c){
      var status=effectiveStatus(c);
      if(status!=='n/a'){ total++; if(status==='pass') passed++; }
    });
    return passed+' of '+total+' checks pass';
  }

  function checkRow(c){
    var status=effectiveStatus(c);
    var cls=status==='n/a'?'na':status;
    var mark=status==='pass'?'✓':(status==='n/a'?'–':'!');
    var label=esc(c.title)+'<span class="visually-hidden">: '+esc(statusWord(status))+'</span>';
    // Every check that did not pass is a tab stop, whether or not it names a page: the walk
    // through the report is the walk through what is wrong, and a failing check you cannot reach
    // by keyboard is one you cannot act on. Passing and not-applicable rows are read, not visited.
    var open=(status!=='pass'&&status!=='n/a');
    var task=open? needOf(c) : null;
    var key=esc(c.key);
    // What the check needs is written under it and nowhere else, and is the button's description,
    // so a screen reader hears "Title: needs you" and then what to do, as one item.
    var body=task
      ? '<div class="body"><button type="button" class="where" data-need="'+key+'"'+
        ' aria-describedby="why-'+key+'">'+label+
        '<span class="at">'+(task.page? 'p. '+task.page : '')+'</span></button>'+
        '<p class="why" id="why-'+key+'">'+whyHtml(task)+'</p>'+
        (task.walk? '' : actionFor(c))+'</div>'
      : '<span class="name">'+label+'</span>';
    return '<li class="check '+cls+'" data-check="'+key+'">'+
      '<span class="mark" aria-hidden="true">'+mark+'</span>'+body+'</li>';
  }

  function whyHtml(task){
    return '<span class="what">'+esc(task.text)+'.</span>'+
      (task.how? ' <span class="how">'+esc(task.how)+'</span>' : '');
  }

  // Two verdicts live in the browser. Reading order passes when the person has actually walked
  // every page, which is a thing only the page can know. And a tag tree that failed Rebind's own
  // structure check is not a pass for "Tagged PDF", whatever the file's flags say: that check is
  // where the failure is explained, since no rule of Adobe's is named for it.
  function effectiveStatus(c){
    if(c.key==='logical-reading-order') return allPagesWalked()? 'pass' : 'manual';
    if(c.key==='tagged-pdf' && c.status==='pass' && structureFailed()) return 'needs-you';
    return c.status;
  }

  function structureFailed(){ return !!ed.status && !ed.status.structure_ok; }

  function allPagesWalked(){
    return ed.pageList.length>0 && ed.pageList.every(function(p){ return ed.walked[p]; });
  }

  function walkedCount(){
    return ed.pageList.filter(function(p){ return ed.walked[p]; }).length;
  }

  // Called whenever a page is tabbed into. Only the places that show reading order are repainted:
  // the count under its check and the line above the download, each in place, so nothing that has
  // focus is replaced. Redrawing the right column would discard half-typed descriptions.
  function noteWalked(page){
    if(ed.walked[page]) return;
    ed.walked[page]=true;
    var progress=document.getElementById('roprogress');
    if(progress) progress.textContent=readingOrderProgress();
    refreshNeeds();
    if(allPagesWalked()) say('Every page walked — reading order checked off.');
  }

  function readingOrderProgress(){
    return walkedCount()+' of '+ed.pageList.length+' pages walked.';
  }

  function statusWord(status){
    if(status==='pass') return 'passes';
    if(status==='n/a') return 'not applicable';
    if(status==='manual') return 'needs your eye';
    return 'needs you';
  }

  // Ticked off one at a time, so the report reads as something being worked through rather than a
  // wall that was always there. Capped in total length, and skipped outright for anyone who has
  // asked the system for less motion.
  function revealChecks(host){
    var rows=Array.prototype.slice.call(host.querySelectorAll('li.check'));
    var still=window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if(still){ rows.forEach(function(r){ r.classList.add('shown'); }); return; }
    var step=Math.max(12, Math.min(45, 1400/(rows.length||1)));
    rows.forEach(function(row,i){
      setTimeout(function(){ row.classList.add('shown'); }, i*step);
    });
  }

  // ---- Right column: everything not ticked, next to what would tick it ------------------------
  // The right column: the one check that is still yours, then the element you are standing on,
  // then the keys. Everything here is about the page in the middle, in the order you need it --
  // why you are walking, what you have landed on, and what you can press.
  function drawTodo(){
    var host=document.getElementById('todo');
    if(!host) return;
    var done=allPagesWalked();
    // Reading order and the element you are standing on are the same act -- you learn the order by
    // walking it, and the walk is what the element list is for -- so they share one panel.
    var h='<section class="panel typebar" id="typebar" aria-labelledby="todo-h">'+
      '<div class="walkhead"><h2 id="todo-h">Reading order</h2>'+
      '<span class="walknum'+(done?' done':'')+'" id="roprogress">'+
      esc(readingOrderProgress())+'</span></div>'+
      '<div id="typebody">'+idleBanner()+'</div>'+
      '</section>'+
      '<section class="panel keys" id="keys"><div id="keysbody">'+keysHtml(null)+'</div></section>'+
      // Last on the page, and last in the tab order, because they are what you do when the work is
      // finished. Taking the document is the second-to-last stop and starting over is the last:
      // nobody should reach "do another document" without passing the download first.
      '<section class="panel finish"><p class="leftline" id="leftline"></p>'+
      '<a class="btn primary" id="dl" href="/jobs/'+ed.id+'/pdf" download>Download PDF</a>'+
      '<a class="reset" href="/">Do another document</a></section>';
    host.innerHTML=h;
    ed.leftSig=null;
    // The report was drawn before the pages and the saved corrections had arrived: its counts
    // (pages to walk, pictures to describe) are brought up to date now that they have.
    refreshNeeds();
  }

  // ---- What is still the person's to do -------------------------------------------------------
  // What one check needs from the person, as a thing to do rather than a rule that failed: how
  // many, in plain words, what to do about it, and a press (`go`) that takes you to the first of
  // them. It is written under the check in the report. Null for a check that needs nothing.
  function undescribed(){
    return ed.figures.filter(function(f){ return !ed.alts[f.id] && !ed.removed[f.id]; });
  }

  function needOf(c){
    var status=effectiveStatus(c);
    if(status!=='needs-you' && status!=='manual') return null;
    if(c.key==='logical-reading-order'){
      // Before the pages have arrived there is nothing to count them by.
      var unwalked=ed.pageList.filter(function(p){ return !ed.walked[p]; });
      var first=unwalked.length? unwalked[0] : 1;
      return {key:c.key, walk:true, page:first,
        text:'Check the reading order of '+(!unwalked.length? 'every page' :
          unwalked.length+(unwalked.length===1?' page':' pages')),
        how:'Tab through each page: the numbers are the order a screen reader reads in.',
        go:function(){ leaveReport(); goToPage(first); }};
    }
    if(ASKED_IN_THE_WALK[c.key] && ed.figures.length){
      var pictures=undescribed();
      // The last picture has just been described or set aside, and the rebuild that will tick
      // this check has not landed yet: nothing is left to do, so nothing is asked.
      if(!pictures.length) return {key:c.key, walk:true, settled:true, page:null,
        text:'Every picture is described or set aside',
        how:'This is checked off as soon as your changes are saved.',
        go:function(){ say('Every picture is described or set aside.'); }};
      var notRead=ed.artifact&&ed.artifact.key? ', or press '+ed.artifact.key+
        ' on one that is only decoration' : '';
      return {key:c.key, walk:true, page:pictures[0].page,
        text:'Describe '+pictures.length+(pictures.length===1?' picture':' pictures'),
        how:'A screen reader passes over a picture with no description. Type what each shows'+
          notRead+'.',
        go:function(){ leaveReport(); goToPage(pictures[0].page); focusBox(pictures[0].id); }};
    }
    var page=(c.locations&&c.locations.length)? c.locations[0].page : null;
    // What is wrong in the report's own words -- "4 tables have rows with differing numbers of
    // cells" -- rather than the name of Adobe's rule for it ("Regularity").
    var wrong=(c.detail||'').split(/\.\s/)[0].replace(/\.$/,'');
    var how=c.need||'';
    if(c.key==='tagged-pdf' && structureFailed()){
      var issues=(ed.status.structure_issues||[]).join(', ');
      if(issues) issues=issues.charAt(0).toUpperCase()+issues.slice(1)+'.';
      if(c.status==='pass'){ wrong='The tags did not pass the structure check'; how=issues; }
      else how=(how? how+' ' : '')+issues;
    }
    return {key:c.key, page:page, text:wrong||c.title, how:how,
      go:function(){
        if(page){ leaveReport(); goToPage(page); return; }
        // The field or button that settles it is under the check itself.
        var row=document.querySelector('.check[data-check="'+c.key+'"]');
        var field=row? row.querySelector('.fixfield input, .dofix') : null;
        if(field && field.offsetParent){
          field.scrollIntoView({block:'nearest'}); field.focus(); return;
        }
        say(c.title+': '+(how||c.detail));
      }};
  }

  // Everything between this document and a pass, in the report's order.
  function remaining(){
    var out=[], structure=false;
    ed.checks.forEach(function(c){
      var task=needOf(c);
      if(c.key==='tagged-pdf' && task) structure=true;
      if(task && !task.settled) out.push(task);
    });
    // A report with no "Tagged PDF" check still has to say the structure check failed.
    if(structureFailed() && !structure){
      out.push({text:'The tags did not pass the structure check',
        how:(ed.status.structure_issues||[]).join(', '), go:null});
    }
    return out;
  }

  function remainingSummary(left){
    if(!left.length) return 'Nothing is left for you: every check passes.';
    return (left.length===1? 'One thing still needs you: ' : left.length+' things still need you: ')+
      left.map(function(t){ return t.text; }).join('; ')+
      '. Each is explained under its check in the accessibility report.';
  }

  // The one line above the download: how many things are left, as the way to the first of them,
  // or that none are. Redrawn only when the count changes, so focus on it is not disturbed by
  // every edit.
  function drawLeft(){
    var host=document.getElementById('leftline');
    if(!host) return;
    var count=remaining().length;
    if(count===ed.leftSig) return;
    var held=host.contains(document.activeElement);
    ed.leftSig=count;
    if(!count){
      host.className='leftline clear';
      host.innerHTML='<span class="mark" aria-hidden="true">✓</span>'+
        'Every check passes. The PDF is ready.';
      if(held){ var dl=document.getElementById('dl'); if(dl) dl.focus(); }
      return;
    }
    host.className='leftline';
    host.innerHTML='<button type="button" id="tolist">'+
      '<span class="mark" aria-hidden="true">!</span><span class="count">'+
      (count===1? '1 thing still needs you' : count+' things still need you')+'</span>'+
      '<span class="see">See the report</span></button>';
    var button=document.getElementById('tolist');
    button.addEventListener('click', openReport);
    if(held) button.focus();
  }

  // Brings what is written under each open check up to date with what the person has done since
  // the report was drawn -- a page walked, a picture described -- by changing the words in place,
  // so nothing that has focus is replaced. Only when a check opens or closes is the report redrawn
  // (and that puts focus back where it was).
  function refreshNeeds(){
    var redraw=false;
    ed.checks.forEach(function(c){
      var row=document.querySelector('.check[data-check="'+c.key+'"]');
      if(!row) return;
      var task=needOf(c);
      var why=row.querySelector('.why');
      if(!!task!==!!why || !row.classList.contains(statusClass(c))){ redraw=true; return; }
      if(!task) return;
      var words=whyHtml(task);
      if(why.innerHTML!==words) why.innerHTML=words;
      var at=row.querySelector('.at');
      var page=task.page? 'p. '+task.page : '';
      if(at && at.textContent!==page) at.textContent=page;
    });
    if(redraw && document.getElementById('report')) drawReport();
    var score=document.getElementById('score');
    if(score) score.textContent=scoreText();
    drawLeft();
  }

  function statusClass(c){
    var status=effectiveStatus(c);
    return status==='n/a'? 'na' : status;
  }

  // Every open item gets a control. A fix Rebind can perform is a button; a fault that can only
  // be corrected by retagging gets the buttons that take you to it. Nothing is reported without
  // a way to act on it -- an issue with no route to a fix is just a complaint.
  function actionFor(c){
    // Describing a picture is not done here. It is asked for in the walk, on the picture itself,
    // at the moment you reach it -- so what the report offers is the way into the walk at the page
    // that needs it, not a second place to type the same descriptions from a list of thumbnails.
    if(c.action==='set-title') return renderFixField(c, 'A short, meaningful title');
    if(c.action==='set-language') return renderFixField(c, 'e.g. en, en-GB, fr');
    if(c.action==='strip-scripts') return renderFixButton(c, 'Remove the scripts');
    return renderGoto(c);
  }

  // The check itself goes to the first page. The rest are offered only when there is more than
  // one, and by number alone: a row of "Show me" buttons under every check was most of the
  // report's height.
  function renderGoto(c){
    if(!c.locations || c.locations.length<2) return '';
    var out='<div class="pagejump">';
    c.locations.slice(0,12).forEach(function(loc){
      out+='<button type="button" class="btn ghost small jump" data-page="'+esc(loc.page)+
        '" aria-label="Show page '+esc(loc.page)+'">p. '+esc(loc.page)+'</button>';
    });
    if(c.locations.length>12){ out+='<span class="caveat">and '+(c.locations.length-12)+
      ' more</span>'; }
    return out+'</div>';
  }

  function renderFixField(c, placeholder){
    var id='fix-'+esc(c.key);
    return '<div class="fixfield"><input type="text" id="'+id+'" '+
      'aria-label="'+esc(c.title)+'" placeholder="'+esc(placeholder)+'">'+
      '<button type="button" class="btn small dofix" data-fix="'+esc(c.action)+'" '+
      'data-field="'+id+'">Set</button></div>';
  }

  function renderFixButton(c, label){
    return '<button type="button" class="btn small dofix" data-fix="'+esc(c.action)+'">'+
      esc(label)+'</button>';
  }

  function applyFix(fix, value){
    renderWorking(ed.name, Date.now()); say('Applying the fix…');
    fetch('/jobs/'+ed.id+'/fix',{method:'POST',headers:{'content-type':'application/json'},
      body:JSON.stringify({fix:fix, value:value||''})})
      .then(function(r){return r.json();}).then(function(j){
        if(j.error){ showError(j.error); return; }
        watch(ed.id, ed.name, Date.now());
      }).catch(function(){ showError('Could not apply that fix.'); });
  }

  function structureBadge(ok, issues){
    if(ok) return '<p class="struct-badge ok">PDF/UA-2 tagged</p>';
    return '<p class="struct-badge attention">Structure check: '+
      issues.map(function(i){return esc(i);}).join(', ')+'</p>';
  }

  function wireActions(root){
    Array.prototype.slice.call(root.querySelectorAll('.dofix')).forEach(function(b){
      b.addEventListener('click', function(){
        var field=b.getAttribute('data-field');
        var input=field? document.getElementById(field) : null;
        if(input && !input.value.trim()){ say('Type something first.'); input.focus(); return; }
        applyFix(b.getAttribute('data-fix'), input? input.value.trim() : '');
      });
    });
    // Enter in a field sets it: the Set button is out of the tab order (see drawReport), so the
    // keyboard needs a way to finish that does not go through it.
    Array.prototype.slice.call(root.querySelectorAll('.fixfield input')).forEach(function(input){
      input.addEventListener('keydown', function(ev){
        if(ev.key!=='Enter') return;
        ev.preventDefault();
        var set=root.querySelector('.dofix[data-field="'+input.id+'"]');
        if(set) set.click();
      });
    });
    Array.prototype.slice.call(root.querySelectorAll('.jump')).forEach(function(b){
      b.addEventListener('click', function(){
        leaveReport();
        goToPage(parseInt(b.getAttribute('data-page'),10));
      });
    });
  }

  // /Artifact is not a structure type, so it never goes to the server as a tag: the same element
  // is in `removed`, which is what actually keeps it out of the reading order.
  function stripArtifacts(tags){
    var out={};
    Object.keys(tags).forEach(function(k){ if(tags[k]!=='Artifact') out[k]=tags[k]; });
    return out;
  }

  // Nothing is ever "unsaved". An edit goes to the server on its own, the document is rebuilt in
  // the background, and the header says where that has got to -- there is no button to forget to
  // press and no state that exists only in this tab. Edits are coalesced so that a run of
  // keystrokes is one rebuild rather than one per press.
  var saveTimer=null, saving=false, pending=false;

  function applyEdits(){
    refreshNeeds();
    if(saveTimer) clearTimeout(saveTimer);
    setSaveState('Saving…', true);
    saveTimer=setTimeout(sendEdits, 900);
  }

  function sendEdits(){
    if(saving){ pending=true; return; }
    saving=true; pending=false;
    setSaveState('Saving…', true);
    var removed=Object.keys(ed.removed).filter(function(k){ return ed.removed[k]; });
    fetch('/jobs/'+ed.id+'/edits',{method:'POST',headers:{'content-type':'application/json'},
      body:JSON.stringify({tags:stripArtifacts(ed.tags_edit), removed:removed, alts:ed.alts,
                           frames:ed.frames, after:ed.after})})
      .then(function(r){return r.json();}).then(function(j){
        if(j.error){ saving=false; setSaveState('Could not save', true); return; }
        awaitRebuild();
      }).catch(function(){ saving=false; setSaveState('Could not save', true); });
  }

  // The rebuild is watched quietly: the workspace stays exactly where it is, keeping the page you
  // are on and the element you are standing on, and only the report and the element list are
  // refreshed when it lands. Throwing the view away mid-edit would lose your place.
  function awaitRebuild(){
    var tick=setInterval(function(){
      fetch('/jobs/'+ed.id).then(function(r){return r.json();}).then(function(s){
        if(s.status==='running') return;
        clearInterval(tick);
        saving=false;
        if(s.status==='error'){ setSaveState('Could not save', true); return; }
        ed.status=s; ed.figures=s.figures||[]; ed.checks=s.checklist||[];
        refreshElements();
      }).catch(function(){});
    }, 900);
  }

  function refreshElements(){
    fetch('/jobs/'+ed.id+'/elements').then(function(r){return r.json();}).then(function(d){
      if(!d.error){
        ed.elements=withInserted(d.elements||[]); ed.pages=d.pages||{};
        ed.pageList=Object.keys(ed.pages).map(Number).sort(function(a,b){return a-b;});
        if(ed.pageList.indexOf(ed.page)<0) ed.page=ed.pageList[0]||1;
      }
      // Redrawing the boxes mid-drag would pull the frame out from under the pointer; the page
      // is redrawn when the drag lets go instead.
      // Only what changed is redrawn: the report when a check did, the boxes in place, and the
      // panel beside them only if the element you are on was itself changed by the rebuild.
      if(reportSignature()!==ed.reportSig) drawReport();
      if(ed.dragging) ed.redrawAfterDrag=true; else drawStage();
      refreshFocused();
      var progress=document.getElementById('roprogress');
      if(progress) progress.textContent=readingOrderProgress();
      refreshNeeds();
      setSaveState('All changes saved', false);
      if(pending) sendEdits();
    }).catch(function(){ setSaveState('All changes saved', false); });
  }

  // ---- Middle column: the document, every element a tab stop ----------------------------------
  function loadEditor(id, name){
    var host=document.getElementById('stage');
    if(!host) return;
    host.innerHTML='<div class="panel"><p class="sub" style="margin:0">Laying out the page…</p></div>';
    fetch('/jobs/'+id+'/elements').then(function(r){return r.json();}).then(function(d){
      if(d.error){ host.innerHTML=''; return; }
      ed.elements=d.elements||[]; ed.pages=d.pages||{}; ed.tags=d.tags||[]; ed.keys=d.keys||[];
      ed.rowKeys=d.rowKeys||[];
      // "Not read" is an action, not a type, so it arrives separately -- but it answers to a key
      // exactly like the types do, so the editor holds them in one list for lookup.
      ed.artifact=d.artifact||null;
      ed.allKeys=ed.artifact? ed.keys.concat([ed.artifact]) : ed.keys;
      ed.tags_edit=(d.edits&&d.edits.tags)||{};
      ed.removed={}; ((d.edits&&d.edits.removed)||[]).forEach(function(k){ ed.removed[k]=true; });
      ed.alts=(d.edits&&d.edits.alts)||{};
      ed.frames=(d.edits&&d.edits.frames)||{};
      ed.after=(d.edits&&d.edits.after)||{};
      ed.elements=withInserted(ed.elements);
      ed.pageList=Object.keys(ed.pages).map(Number).sort(function(a,b){return a-b;});
      if(ed.pageList.indexOf(ed.page)<0) ed.page=ed.pageList[0]||1;
      drawStage();
      drawTodo();
      say('Done. '+remainingSummary(remaining()));
    }).catch(function(){ host.innerHTML=''; });
  }

  function elementsOnPage(){
    return ed.elements.filter(function(e){ return e.page===ed.page; });
  }

  function kindOf(e){ return ed.tags_edit[e.id]||e.kind; }

  function keyFor(tag){
    var found=null;
    // TH/TD are in both keymaps, with the same keys: a table row's own labels ("Header cell") are
    // written for a row, so the whole-element ones are found first and win.
    ed.allKeys.concat(ed.rowKeys).forEach(function(k){ if(k.tag===tag && !found) found=k; });
    return found;
  }

  // Every element answers to the whole keymap. On a table row, h and d set that row; any other
  // type is about the table the row belongs to (setKind), so p on a row of a false table turns the
  // whole thing back into a paragraph instead of doing nothing.
  function keysFor(e){
    return ed.allKeys;
  }

  function tableOfRow(elementId){
    var row=false;
    ed.elements.forEach(function(x){ if(x.id===elementId && x.row) row=true; });
    return row? elementId.replace(/r\d+$/, '') : null;
  }

  function tagLabel(t){
    var k=keyFor(t);
    return k? k.label : (t==='Artifact'? 'Not read' : t);
  }

  // The page and its pager are built once; after that only what changed is touched. A rebuild
  // lands after every edit, and redrawing the whole column for it -- the page picture decoded again,
  // every box thrown away and focus put back -- is what made the walk stutter: the box you were on
  // flickered, the panel beside it reset, and a description being typed lost its cursor.
  function drawStage(){
    var host=document.getElementById('stage');
    if(!host) return;
    var sheet=document.getElementById('sheet');
    if(!sheet){
      host.innerHTML='<div class="sheetwrap"><div class="sheet" id="sheet"></div></div>'+
        '<div class="pager">'+
        '<button type="button" class="btn ghost small" id="edprev">‹ Previous</button>'+
        '<span class="pageno" id="pageno"></span>'+
        '<button type="button" class="btn ghost small" id="ednext">Next ›</button></div>';
      sheet=document.getElementById('sheet');
      if(!host.getAttribute('data-wired')){ host.setAttribute('data-wired','1'); wireStage(host); }
      else wirePager();
    }
    if(sheet.getAttribute('data-page')!==String(ed.page)){
      sheet.setAttribute('data-page', String(ed.page));
      var img=sheet.querySelector('img');
      if(!img){ img=document.createElement('img'); sheet.insertBefore(img, sheet.firstChild); }
      img.alt='Page '+ed.page;
      img.src=ed.pages[ed.page]||'';
      img.hidden=!ed.pages[ed.page];
      preloadAround();
    }
    var pos=ed.pageList.indexOf(ed.page);
    document.getElementById('edprev').disabled=pos<=0;
    document.getElementById('ednext').disabled=pos>=ed.pageList.length-1;
    var pageno=document.getElementById('pageno');
    var label='Page '+ed.page+' of '+(ed.pageList.length||1);
    if(pageno.textContent!==label) pageno.textContent=label;
    var items=elementsOnPage();
    patchBoxes(sheet, items);
    var blank=document.getElementById('blankstop');
    if(!items.length && !blank){
      blank=document.createElement('div');
      blank.id='blankstop'; blank.className='blankstop'; blank.tabIndex=0;
      blank.setAttribute('role','note');
      blank.textContent='Nothing on this page is read. Tab goes on to the next page.';
      sheet.appendChild(blank);
    }else if(items.length && blank){
      blank.remove();
    }
  }

  // The boxes over the page, changed in place when the page holds the same elements as before (the
  // usual case after a save: a type or a description changed), and replaced only when elements were
  // added, removed or reordered. Focus goes back only to a box it was lost with -- never pulled out
  // of a description box or the report.
  function patchBoxes(sheet, items){
    var boxes=Array.prototype.slice.call(sheet.querySelectorAll('.ob'));
    var same=boxes.length===items.length && boxes.every(function(b,i){
      return b.getAttribute('data-box')===items[i].id; });
    if(same){
      boxes.forEach(function(b,i){ updateBox(b, items[i], i); });
      return;
    }
    // Matched up by id: boxes still on the page are kept and updated, the rest added or dropped.
    // The box you are standing on is never moved -- moving a focused node blurs it, and that blur
    // and re-focus is a flicker of the panel beside it -- so the others are placed around it.
    var active=document.activeElement;
    var byId={};
    boxes.forEach(function(b){ byId[b.getAttribute('data-box')]=b; });
    var wanted=items.map(function(e,i){
      var b=byId[e.id];
      delete byId[e.id];
      if(b){ updateBox(b, e, i); return b; }
      var t=document.createElement('div');
      t.innerHTML=boxHtml(e,i);
      return t.firstChild;
    });
    Object.keys(byId).forEach(function(id){ sheet.removeChild(byId[id]); });
    var pivot=wanted.indexOf(active);
    wanted.forEach(function(b,i){
      if(i===pivot) return;
      if(pivot<0 || i>pivot) sheet.appendChild(b); else sheet.insertBefore(b, active);
    });
    if(ed.focused && (pivot<0) && (!document.activeElement || document.activeElement===document.body)){
      var again=sheet.querySelector('[data-box="'+ed.focused+'"]');
      if(again) again.focus({preventScroll:true});
    }
  }

  function updateBox(box, e, i){
    var t=document.createElement('div');
    t.innerHTML=boxHtml(e,i);
    var n=t.firstChild;
    if(box.className!==n.className) box.className=n.className;
    ['aria-label','style'].forEach(function(a){
      if(box.getAttribute(a)!==n.getAttribute(a)) box.setAttribute(a, n.getAttribute(a));
    });
    if(box.innerHTML!==n.innerHTML) box.innerHTML=n.innerHTML;
  }

  // The pages either side, decoded ahead of time so turning to them is immediate. Only a few are
  // held: a scanned page decoded is megabytes, and a 300-page book is walked one page at a time.
  var preloaded=[];
  function preloadAround(){
    var at=ed.pageList.indexOf(ed.page);
    [at+1, at-1].forEach(function(i){
      var page=ed.pageList[i];
      if(page===undefined || !ed.pages[page]) return;
      if(preloaded.some(function(p){ return p.page===page; })) return;
      var img=new Image();
      img.src=ed.pages[page];
      if(img.decode) img.decode().catch(function(){});
      preloaded.push({page:page, img:img});
      if(preloaded.length>4) preloaded.shift();
    });
  }

  function elementById(id){
    for(var i=0;i<ed.elements.length;i++){ if(ed.elements[i].id===id) return ed.elements[i]; }
    return null;
  }

  function boxOf(node){
    return node && node.closest? node.closest('.ob') : null;
  }

  // The legend lists the keys that answer on the element you are standing on, because those are
  // not always the document's keys. On a table row `h` and `d` set the row and every other type
  // key retypes the whole table, which the legend has to say: the two row keys used to be printed
  // nowhere on the screen.
  function keysHtml(e){
    var row=!!(e&&e.row);
    var sub='<b>Tab</b> next element · <b>Shift + Tab</b> previous · '+
        '<b>Ins</b> new element below (or put back one not read) · '+
        '<b>Del</b> delete, next · <b>Backspace</b> delete, previous · '+
        '<b>PgUp</b> <b>PgDn</b> turn the page · '+
        '<b>Enter</b> lists every type';
    if(row) sub+='<br>On a table row, <b>h</b> and <b>d</b> set the row, <b>Ins</b> adds a row '+
        'below it and <b>Del</b> takes the row out. Every other type key applies to the whole '+
        'table.';
    // Only said where it works: a frame is the lines an element holds, which a picture's region
    // does not have.
    if(e && frameable(e)){
      sub+='<br><b>Shift + arrows</b> move the frame’s bottom and right edges · '+
        '<b>Ctrl + Shift + arrows</b> its top and left · or drag it with the mouse. '+
        (row? 'The row becomes the cells inside it.' : 'The element becomes the lines inside it.');
    }
    return '<h2>Keys</h2>'+
      '<p class="sub">'+sub+'</p>'+
      '<dl class="keylist">'+keysFor(e||{}).map(function(k){
        return '<div><dt><kbd>'+esc(k.key)+'</kbd></dt><dd>'+esc(k.label)+'</dd></div>';
      }).join('')+'</dl>';
  }

  function drawKeys(e){
    var host=document.getElementById('keysbody');
    if(host) host.innerHTML=keysHtml(e);
  }

  // Nothing until you land on something. The panel used to open with a paragraph explaining what
  // the walk is; it was read once and then sat in the way of the thing it was explaining.
  function idleBanner(){
    return '<p class="what idle">Tab into the page</p>'+
      '<p class="hint">Then press <kbd>?</kbd> on anything to see every key</p>';
  }

  function boxHtml(e,i){
    var k=kindOf(e);
    var untagged=(k==='Artifact');
    var gone=!!ed.removed[e.id]||untagged;
    var f=frameOf(e);
    var cls='ob'+(gone?' gone':'')+(k==='Figure'?' fig':'')+(frameable(e)?' frame':'')+
      (ed.frames[e.id]?' framed':'');
    return '<span class="'+cls+'" tabindex="0" role="button" data-box="'+esc(e.id)+'"'+
      ' aria-label="'+esc((untagged?'Not read':tagLabel(k))+', item '+(i+1)+': '+
        (e.text||e.alt||(e.inserted? 'empty, frame it over lines' : 'picture')).slice(0,80))+'"'+
      ' style="left:'+f.left+'%;top:'+f.top+'%;width:'+f.width+'%;height:'+f.height+'%">'+
      '<i aria-hidden="true">'+(untagged?'—':(i+1))+'</i></span>';
  }

  // ---- Frames ---------------------------------------------------------------------------------
  // An element's frame is the region whose lines it holds. Reshaping it is how lines are moved
  // between elements -- drag the bottom edge of a paragraph Rebind cut short down over the lines it
  // left behind, and they join it; pull it back up and they are given away. The rebuild decides
  // membership by which lines' centres the frame encloses. Only elements made of text lines have
  // one, a detected table's rows among them (a cell the table missed is dragged into its row). So
  // does a picture, whose frame is simply its box: what it covers, and the labels it holds.
  var FRAME_STEP=0.5;     // percent of the page per arrow press -- under a line on any real page

  function frameable(e){
    // n: found by Rebind; a: inserted; o: lines a frame released, which can be gathered up again.
    return kindOf(e)!=='Artifact' && (kindOf(e)==='Figure' || /[nao]\d+x?(r\d+)?$/.test(e.id));
  }

  // What is drawn: the frame a person set, where there is one, rather than the box around the lines
  // it ended up enclosing. Snapping to the lines would undo every press that did not yet reach the
  // next line, and a frame nudged down three times has to stay three nudges down.
  function frameOf(e){
    var f=ed.frames[e.id];
    return f? {left:f[0],top:f[1],width:f[2],height:f[3]}
            : {left:e.left,top:e.top,width:e.width,height:e.height};
  }

  function tidyFrame(f){
    var r=function(v){ return Math.round(v*100)/100; };
    var left=Math.min(Math.max(f.left,0),99), top=Math.min(Math.max(f.top,0),99);
    return {left:r(left), top:r(top),
            width:r(Math.min(Math.max(f.width,FRAME_STEP),100-left)),
            height:r(Math.min(Math.max(f.height,FRAME_STEP),100-top))};
  }

  function placeBox(box, f){
    box.style.left=f.left+'%'; box.style.top=f.top+'%';
    box.style.width=f.width+'%'; box.style.height=f.height+'%';
  }

  function commitFrame(e, f, box){
    f=tidyFrame(f);
    ed.frames[e.id]=[f.left,f.top,f.width,f.height];
    if(box){ placeBox(box, f); box.classList.add('framed'); }
    applyEdits();
  }

  // Which edges a point on the box is close enough to grab: none of them means the whole frame.
  function frameZone(box, x, y){
    var b=box.getBoundingClientRect(), edge=7;
    var z={l:x-b.left<edge, r:b.right-x<edge, t:y-b.top<edge, b:b.bottom-y<edge};
    // A frame thinner than two grips -- a new one always is -- would have both opposite edges
    // grabbed at once, and dragging both just moves it. Take the nearer one, so it can be stretched.
    if(z.t && z.b){ z.t=y<b.top+b.height/2; z.b=!z.t; }
    if(z.l && z.r){ z.l=x<b.left+b.width/2; z.r=!z.l; }
    return z;
  }

  function zoneCursor(z){
    if((z.t&&z.l)||(z.b&&z.r)) return 'nwse-resize';
    if((z.t&&z.r)||(z.b&&z.l)) return 'nesw-resize';
    if(z.l||z.r) return 'ew-resize';
    if(z.t||z.b) return 'ns-resize';
    return 'move';
  }

  // Shift+arrows move the bottom and right edges, Ctrl+Shift+arrows the top and left: the two
  // corners a frame is held by, on one key each, so a frame can be shaped without a mouse.
  function nudgeFrame(e, box, key, farCorner){
    var f=frameOf(e), s=FRAME_STEP;
    if(farCorner){
      if(key==='ArrowDown'){ f.height+=s; }
      if(key==='ArrowUp'){ f.height-=s; }
      if(key==='ArrowRight'){ f.width+=s; }
      if(key==='ArrowLeft'){ f.width-=s; }
    } else {
      if(key==='ArrowUp'){ f.top-=s; f.height+=s; }
      if(key==='ArrowDown'){ f.top+=s; f.height-=s; }
      if(key==='ArrowLeft'){ f.left-=s; f.width+=s; }
      if(key==='ArrowRight'){ f.left+=s; f.width-=s; }
    }
    commitFrame(e, f, box);
  }

  function startFrameDrag(box, e, ev){
    if(ev.button!==0) return;
    var sheet=document.getElementById('sheet');
    if(!sheet) return;
    ev.preventDefault();
    box.focus();
    var r=sheet.getBoundingClientRect();
    var z=frameZone(box, ev.clientX, ev.clientY);
    var whole=!(z.l||z.r||z.t||z.b);
    var start=frameOf(e), sx=ev.clientX, sy=ev.clientY, moved=false, now=null;
    box.setPointerCapture(ev.pointerId);
    ed.dragging=true;
    function move(m){
      // A few pixels of slack, so a click that wobbles is still a click and not a reshape.
      if(!moved && Math.abs(m.clientX-sx)+Math.abs(m.clientY-sy)<4) return;
      moved=true;
      var dx=(m.clientX-sx)/r.width*100, dy=(m.clientY-sy)/r.height*100;
      var f={left:start.left,top:start.top,width:start.width,height:start.height};
      if(whole){ f.left+=dx; f.top+=dy; }
      else {
        if(z.l){ f.left+=dx; f.width-=dx; }
        if(z.r){ f.width+=dx; }
        if(z.t){ f.top+=dy; f.height-=dy; }
        if(z.b){ f.height+=dy; }
      }
      now=tidyFrame(f);
      placeBox(box, now);
    }
    function up(){
      box.removeEventListener('pointermove', move);
      box.removeEventListener('pointerup', up);
      box.removeEventListener('pointercancel', up);
      ed.dragging=false;
      if(moved && now){ commitFrame(e, now, box); say('Frame changed. Saving…'); }
      if(ed.redrawAfterDrag){ ed.redrawAfterDrag=false; drawStage(); }
    }
    box.addEventListener('pointermove', move);
    box.addEventListener('pointerup', up);
    box.addEventListener('pointercancel', up);
  }

  // What the banner says while an element has focus: the type in big letters, what that type
  // means, and -- for a figure -- the description box, editable where it stands.
  function showType(e){
    // Only the body is replaced: the reading-order header above it is shared with the walk and
    // must survive every element change.
    var bar=document.getElementById('typebody');
    if(!bar) return;
    ed.shownSig=signature(e);
    var k=kindOf(e), key=keyFor(k);
    var alt=ed.alts[e.id]!==undefined? ed.alts[e.id] : (e.alt||'');
    // The key beside the name, so the way to change it is learned by meeting it rather than by
    // reading a legend: every element you land on tells you which press would have set it.
    var h='<p class="what">'+esc(key? key.label : k)+
      (key&&key.key? '<kbd class="tag">'+esc(key.key)+'</kbd>' : '')+'</p>'+
      '<p class="why">'+esc(key&&key.what? key.what : 'A structure element.')+'</p>';
    // Adding and removing are the two edits that are not "what is this?", so they get their own
    // pair of controls rather than hiding among the types. Whichever one does nothing here is
    // disabled instead of absent, so the pair stays in the same place on every element.
    var out=(k==='Artifact');
    {
      h+='<div class="addrem">'+
        '<button type="button" class="btn ghost small" id="addel"'+
        ' title="'+(out? 'Put this back into the reading order' : 'Add a new element below this')+
        '"><b>Ins</b> '+(out? 'Put back' : (e.row? 'New row' : 'New element'))+'</button>'+
        '<button type="button" class="btn ghost small" id="delel"'+(out?' disabled':'')+
        ' title="Take this out of the reading order"><b>Del</b> Delete</button>'+
        '<button type="button" class="btn ghost small" id="keysel"'+
        ' title="Show every key, and what each one makes this"><b>?</b> All keys</button>'+
        '<span class="hint">'+(out? 'Not read. Ins puts it back.'
                                  : e.row? 'In the reading order. Del takes this row out.'
                                  : 'In the reading order. Del takes it out.')+'</span></div>';
    }
    if(k==='Figure'){
      // A figure is the one thing a machine cannot finish. The box is here the moment you land on
      // one, pre-filled with the best guess Rebind has -- the document's own caption where there
      // is one, otherwise the figure's own text -- and yours to rewrite.
      h+='<label class="altlab" for="altnow">Description <span class="req">needed</span></label>'+
        '<div class="altbox"><textarea id="altnow" rows="3" data-id="'+esc(e.id)+'" '+
        'placeholder="What does this picture show?">'+esc(alt||altGuess(e))+'</textarea></div>'+
        '<p class="hint">Edit it here, or press Space on the page to be asked again</p>';
    }
    bar.innerHTML=h;
    drawKeys(e);
    var add=document.getElementById('addel');
    if(add) add.addEventListener('click', function(){ addElement(e.id); });
    var del=document.getElementById('delel');
    if(del) del.addEventListener('click', function(){ deleteElement(e, false); });
    var all=document.getElementById('keysel');
    if(all) all.addEventListener('click', function(){ openPalette(e.id); });
    var box=document.getElementById('altnow');
    // On 'change', not on 'input'. Every keystroke used to start a save, and a save re-runs the
    // whole conversion -- so typing a sentence queued a rebuild per letter and the page stuttered
    // under its own autosave. A description is saved when you leave the box, or accept it.
    if(box) box.addEventListener('change',function(){
      ed.alts[box.getAttribute('data-id')]=box.value;
      applyEdits();
    });
    if(box) box.addEventListener('keydown',function(ev){
      if(ev.key==='Escape'){ ev.preventDefault(); focusBox(e.id); }
    });
  }

  // The best opening line Rebind has for a figure nobody has described yet: the caption it found
  // beside the picture, or -- for a figure made out of text -- that text. Never invented, and
  // never written into the document unless it is still there when the edit is saved.
  // Adding is giving a region Rebind left out a type, and a paragraph is the safe one to give it:
  // it puts the words into the reading order without claiming they are a heading or a table. The
  // type can then be changed with a keystroke like any other element's.
  function addElement(elementId){
    var known=null;
    ed.elements.forEach(function(e){ if(e.id===elementId) known=e; });
    if(!known) return;
    if(kindOf(known)==='Artifact'){ setKind(elementId, known.row? 'TD' : 'P'); return; }
    insertAfter(known);
  }

  // ---- Inserted elements ----------------------------------------------------------------------
  // Insert puts a new, empty frame just under the element you are on: it holds nothing until it is
  // dragged (or Shift+arrowed) over lines, and then it is an element made of them, a paragraph
  // until it is given another type. On a table row the new frame is a new row of that table. Its
  // id is its own (`p{page}a{n}`, or the table's next row number), so it is found again on every
  // rebuild; one that holds nothing yet is not in the server's list and is kept here instead.
  var INSERTED=/^p(\d+)a\d+$/;

  function nextNumber(pattern){
    var n=-1;
    ed.elements.map(function(x){ return x.id; }).concat(Object.keys(ed.frames)).forEach(function(id){
      var m=pattern.exec(id); if(m) n=Math.max(n, parseInt(m[1],10));
    });
    return n+1;
  }

  function insertAfter(e){
    var table=e.row? tableOfRow(e.id) : null;
    var id=table? table+'r'+nextNumber(new RegExp('^'+table+'r(\\d+)$'))
                : 'p'+e.page+'a'+nextNumber(new RegExp('^p'+e.page+'a(\\d+)'));
    var f=tidyFrame({left:e.left, top:e.top+e.height+0.2, width:e.width, height:FRAME_STEP});
    ed.frames[id]=[f.left,f.top,f.width,f.height];
    ed.after[id]=e.id;
    ed.elements=withInserted(ed.elements);
    ed.focused=id;
    drawStage();
    applyEdits();
    say((table? 'New row' : 'New element')+' added below. Drag its frame, or use Shift + arrows, '+
        'over the lines it should hold.');
  }

  // A new row of a table on this page, or an inserted element, that the server did not list
  // because its frame holds nothing yet.
  function insertedPlaceholder(id, list){
    var f=ed.frames[id], m=/^p(\d+)/.exec(id);
    if(!f || !m || list.some(function(x){ return x.id===id; })) return null;
    var row=false;
    if(!INSERTED.test(id)){
      var t=/^(.*)r\d+$/.exec(id);
      if(!t || !list.some(function(x){ return x.id===t[1] && kindOf(x)==='Table'; })) return null;
      row=true;
    }
    return {id:id, page:parseInt(m[1],10), kind:row? 'TD' : 'P', text:'', inserted:true,
            left:f[0], top:f[1], width:f[2], height:f[3], editable:true, row:row};
  }

  function withInserted(list){
    var out=list.slice();
    Object.keys(ed.frames).forEach(function(id){
      var e=insertedPlaceholder(id, out);
      if(!e) return;
      // Straight after the element it was inserted after -- past that element's own table rows,
      // when it is a table -- and only by position when that element is gone.
      var at=-1, anchor=ed.after[id];
      out.forEach(function(x, i){ if(x.id===anchor) at=i; });
      if(at>=0){
        while(at+1<out.length && out[at+1].row && out[at+1].id.indexOf(anchor+'r')===0) at++;
      } else {
        out.forEach(function(x, i){ if(x.page===e.page && x.top<=e.top) at=i; });
        if(at<0) out.forEach(function(x, i){ if(at<0 && x.page>=e.page) at=i-1; });
      }
      out.splice(at<0? out.length : at+1, 0, e);
    });
    return out;
  }

  // Delete: an element Rebind found stops being read; one a person inserted is simply taken away,
  // giving its lines back to whatever held them before.
  function deleteElement(e, back){
    if(!INSERTED.test(e.id) && !e.inserted){ setKind(e.id, 'Artifact', back); return; }
    var items=elementsOnPage(), at=-1;
    items.forEach(function(x,i){ if(x.id===e.id) at=i; });
    delete ed.frames[e.id]; delete ed.tags_edit[e.id]; delete ed.removed[e.id];
    delete ed.after[e.id];
    ed.elements=ed.elements.filter(function(x){ return x.id!==e.id; });
    var rest=elementsOnPage();
    var to=rest[back? Math.max(at-1,0) : Math.min(at, rest.length-1)];
    ed.focused=to? to.id : null;
    drawStage();
    applyEdits();
    say('Inserted element deleted.');
  }

  function altGuess(e){
    if(e.alt_guess) return e.alt_guess;
    var guess='';
    ed.figures.forEach(function(f){ if(f.id===e.id && f.alt_guess) guess=f.alt_guess; });
    return guess || e.text || '';
  }

  function focusBox(elementId){
    var box=document.querySelector('[data-box="'+elementId+'"]');
    if(box) box.focus();
  }

  function goToPage(page, landOnLast){
    if(ed.pageList.indexOf(page)<0) return;
    ed.page=page; ed.focused=null; drawStage();
    var boxes=document.querySelectorAll('.ob');
    var target=landOnLast? boxes[boxes.length-1] : boxes[0];
    if(target) target.focus();
    else{
      noteWalked(page);   // a page with nothing on it is still a page you have been to
      var blank=document.getElementById('blankstop');
      if(blank) blank.focus();
    }
  }

  // The stop on a page with nothing to read answers to the keys that leave a page.
  function blankKey(ev){
    var key=ev.key||'';
    if(ev.ctrlKey||ev.metaKey||ev.altKey) return;
    if(key==='Tab'){
      if(turnPage(ev.shiftKey? -1 : 1, ev.shiftKey)) ev.preventDefault();
    }else if(pageKey(key)){
      ev.preventDefault(); turnPage(pageKey(key));
    }
  }

  // Page Up and Page Down turn the page; [ and ] do too, for a keyboard without them.
  function pageKey(key){
    return key==='PageDown'||key===']'? 1 : key==='PageUp'||key==='['? -1 : 0;
  }

  function turnPage(step, landOnLast){
    var at=ed.pageList.indexOf(ed.page);
    var next=ed.pageList[Math.min(Math.max(at+step,0),ed.pageList.length-1)];
    if(next===ed.page) return false;
    goToPage(next, landOnLast);
    return true;
  }

  // Wired once, on the column, rather than on every box after every redraw: the boxes come and
  // go with each save, and each one carrying its own listeners is what had to be rebuilt every time.
  function wirePager(){
    document.getElementById('edprev').onclick=function(){ turnPage(-1); };
    document.getElementById('ednext').onclick=function(){ turnPage(1); };
  }

  function wireStage(host){
    wirePager();
    host.addEventListener('focusin', function(ev){
      var box=boxOf(ev.target), e=box && elementById(box.getAttribute('data-box'));
      if(e) landOn(e);
    });
    host.addEventListener('click', function(ev){
      var box=boxOf(ev.target);
      if(box) box.focus();
    });
    host.addEventListener('pointermove', function(ev){
      var box=boxOf(ev.target);
      if(box && !ed.dragging && box.classList.contains('frame'))
        box.style.cursor=zoneCursor(frameZone(box, ev.clientX, ev.clientY));
    });
    host.addEventListener('pointerdown', function(ev){
      var box=boxOf(ev.target), e=box && elementById(box.getAttribute('data-box'));
      if(e && frameable(e)) startFrameDrag(box, e, ev);
    });
    host.addEventListener('keydown', function(ev){
      if(ev.target && ev.target.id==='blankstop'){ blankKey(ev); return; }
      var box=boxOf(ev.target), e=box && elementById(box.getAttribute('data-box'));
      if(!e) return;
      var boxes=Array.prototype.slice.call(document.querySelectorAll('.ob'));
      var index=boxes.indexOf(box);
      var key=(ev.key||'');
      if(ev.shiftKey && !ev.altKey && !ev.metaKey && key.indexOf('Arrow')===0){
        ev.preventDefault();
        if(frameable(e)) nudgeFrame(e, box, key, !ev.ctrlKey);
        else say('This one has no frame to move.');
        return;
      }
      if(ev.ctrlKey||ev.metaKey||ev.altKey) return;
      // Taking out what should not be read, on the keys that mean "delete": Delete carries on
      // forward like every other edit, Backspace steps back -- for clearing a run of junk
      // walking up the page as naturally as walking down it.
      if(key==='Delete'||key==='Backspace'){
        ev.preventDefault();
        deleteElement(e, key==='Backspace');
        return;
      }
      if(key==='Insert'){ ev.preventDefault(); addElement(e.id); return; }
      // Tabbing off the end of a page carries on to the next one, so checking a whole document
      // is one unbroken run of Tab rather than a page turn every dozen presses.
      if(key==='Tab' && !ev.shiftKey && index===boxes.length-1){
        if(turnPage(1)){ ev.preventDefault(); }
        return;
      }
      if(key==='Tab' && ev.shiftKey && index===0){
        if(turnPage(-1, true)){ ev.preventDefault(); }
        return;
      }
      // ? opens the list of keys on anything, a picture included: Enter only opens it where Enter
      // has nothing better to do, so on a page of figures and equations it was never seen at all.
      if(key==='?'){ ev.preventDefault(); openPalette(e.id); return; }
      // On a picture, Enter goes into the description -- that is the work on a picture, and the
      // list of types is not. Everywhere else Enter still opens the list.
      if(key==='Enter'){
        ev.preventDefault();
        if(describable(e)) openAltPrompt(e.id, true); else openPalette(e.id);
        return;
      }
      if(key===' '&&describable(e)){
        ev.preventDefault();
        openAltPrompt(e.id, true);
        return;
      }
      if(pageKey(key)){ ev.preventDefault(); turnPage(pageKey(key)); return; }
      // The two edits that are not "what is this?", on the obvious pair of keys. On a table row,
      // removing is the table's (setKind).
      if(key==='+'||key==='='){ ev.preventDefault(); addElement(e.id); return; }
      if(key==='-'||key==='_'){ ev.preventDefault(); deleteElement(e, false); return; }
      if(key==='ArrowDown'||key==='ArrowUp'){
        var to=boxes[index+(key==='ArrowDown'?1:-1)];
        if(to){ ev.preventDefault(); to.focus(); }
        return;
      }
      // "This is not a picture" has to stay one keystroke, and it is the same keystroke
      // everywhere else in the app. Checked before typing, so x means x on a figure too.
      if(kindOf(e)==='Figure' && key.toLowerCase()===(ed.artifact&&ed.artifact.key||'x')){
        ev.preventDefault(); setKind(e.id, 'Artifact'); return;
      }
      // Otherwise, on a picture, typing writes the description -- you should not have to press
      // Enter first to start saying what the picture is. This does mean the other type keys do
      // not retag a figure; "x" takes it out, and "+" then adds it back as a paragraph.
      if(kindOf(e)==='Figure' && key.length===1){
        ev.preventDefault();
        openAltPrompt(e.id, true);
        var typing=document.getElementById('altinput');
        if(typing){
          typing.value=key;
          typing.setSelectionRange(1, 1);
        }
        return;
      }
      // The key sets the type straight away. Enter is only for when you cannot remember which
      // key you want; knowing it should never cost you a menu.
      var hit=null;
      keysFor(e).forEach(function(k){ if(k.key===key.toLowerCase()) hit=k.tag; });
      if(hit){ ev.preventDefault(); setKind(e.id, hit); }
    });
  }

  // Landing on an element shows what it is beside the page. On a picture the description is shown
  // too, with the guess ready -- but focus stays on the page: Tab still means "next element", and
  // Enter is what goes in and edits.
  function landOn(e){
    ed.focused=e.id; showType(e); noteWalked(ed.page);
    if(describable(e)) openAltPrompt(e.id, false);
  }

  // After a rebuild, the element you are standing on may have been changed by it (merged, retyped).
  // The panel is redrawn only then, and never while you are typing in it.
  function refreshFocused(){
    var box=boxOf(document.activeElement);
    if(!box) return;
    var e=elementById(box.getAttribute('data-box'));
    if(e && signature(e)!==ed.shownSig) landOn(e);
  }

  function signature(e){
    return [e.id, kindOf(e), ed.alts[e.id]!==undefined? ed.alts[e.id] : (e.alt||''),
            e.text||'', e.alt_guess||''].join('|');
  }

  // ---- The floating hotkey palette ------------------------------------------------------------
  function openPalette(elementId){
    closePalette();
    var e=null;
    ed.elements.forEach(function(x){ if(x.id===elementId) e=x; });
    if(!e) return;
    var current=kindOf(e);
    // A picture is described, not retagged: the one key that answers on it is "not read".
    var keys=current==='Figure'? keysFor(e).filter(function(k){ return k.tag==='Artifact'; })
                               : keysFor(e);
    var host=document.createElement('div');
    host.className='palette';
    host.id='palette';
    host.setAttribute('role','dialog');
    host.setAttribute('aria-modal','true');
    host.setAttribute('aria-label','Change what this element is');
    host.innerHTML='<div class="card"><h2>What is this?</h2>'+
      '<p class="sub">'+(current==='Figure'? 'A picture is described, not given a type: '+
        'type on it, or press Enter, to write its description. ' : '')+
      'Press a key. Esc leaves it as it is.</p><ul class="keys">'+
      keys.map(function(k){
        return '<li'+(k.tag===current?' class="current"':'')+
          (k.tag==='Artifact'?' class="action"':'')+'><kbd>'+esc(k.key)+'</kbd>'+
          '<span><span class="lab">'+esc(k.label)+'</span><br>'+
          '<span class="what">'+esc(k.what||'')+'</span></span></li>';
      }).join('')+'</ul></div>';
    document.body.appendChild(host);
    ed.palette=true;
    host.tabIndex=-1;
    host.focus();
    host.addEventListener('keydown',function(ev){
      if(ev.ctrlKey||ev.metaKey||ev.altKey) return;
      if(ev.key==='Escape'){ ev.preventDefault(); closePalette(); focusBox(elementId); return; }
      var pressed=(ev.key||'').toLowerCase();
      var hit=null;
      keys.forEach(function(k){ if(k.key===pressed) hit=k.tag; });
      if(hit){ ev.preventDefault(); closePalette(); setKind(elementId, hit); }
    });
    host.addEventListener('click',function(ev){
      if(ev.target===host){ closePalette(); focusBox(elementId); }
    });
  }

  function closePalette(){
    var host=document.getElementById('palette');
    if(host && host.parentNode) host.parentNode.removeChild(host);
    ed.palette=false;
  }

  // ---- The description prompt ------------------------------------------------------------------
  // A picture is the one thing in the document a machine cannot finish, so it is the one thing the
  // walk stops for. Landing on a figure that has no description yet opens this with Rebind's own
  // guess already in the box: the work is to read one line and press Enter, not to compose from
  // nothing. Nothing here is ever written into the document unless the person leaves it there.
  // A formula is described the same way: its text is all Rebind knows of it, and "y = ax2 + bx + c"
  // read out character by character is not the equation. Unlike a picture, typing on a formula
  // still retags it -- the layout model can be wrong about what is an equation -- so its
  // description opens on Enter or Space, and shows beside it on landing.
  function describable(e){
    var k=kindOf(e);
    return k==='Figure' || k==='Formula';
  }

  function figThumb(elementId){
    var src='';
    ed.figures.forEach(function(f){ if(f.id===elementId && f.thumb) src=f.thumb; });
    return src;
  }

  // `enter` is true when the person asked to go into the box (Enter, or the first character of a
  // description). False just shows it beside the picture, leaving focus on the page -- landing on a
  // figure must never capture the walk, or Tab stops meaning "next element" the moment you meet one.
  function openAltPrompt(elementId, enter){
    closeAltPrompt();
    closePalette();
    var e=null;
    ed.elements.forEach(function(x){ if(x.id===elementId) e=x; });
    if(!e) return;
    var formula=kindOf(e)==='Formula';
    var guess=(ed.alts[e.id]!==undefined? ed.alts[e.id] : (e.alt||'')) || altGuess(e);
    var thumb=formula? '' : figThumb(elementId);
    // In the right column, where the element you are standing on is already described -- not in a
    // sheet over the page. The picture being described is in the middle column, and a dialog on
    // top of it covers the one thing you need to look at to answer the question.
    var host=document.getElementById('typebody');
    if(!host) return;
    // Named like every other element, with its key beside it. The panel used to say "Describe
    // this", which told you what to do but not what Rebind had decided this was -- and the type is
    // exactly what you are being asked to confirm by describing it.
    var fkey=keyFor(formula? 'Formula' : 'Figure');
    var sub=formula
      ? (e.alt_guess
          ? 'A formula. Rebind read it from the page as below — check it against the equation'+
            ' before you use it.'
          : 'A formula. Say it in words — left as it is, a screen reader reads its text as written.')
      : e.music
        ? 'Music. Rebind read how its staves are laid out, below — add what the music is'+
          ' (the piece, the passage, what it shows), and check the rest against the page.'
      : guess? 'A picture. Describe it — Rebind guessed from the page.'
             : 'A picture. Describe it — Rebind found no caption to guess from.';
    host.innerHTML='<div class="altprompt" id="altprompt" role="group" '+
      'aria-label="'+(formula? 'Describe this formula' : e.music? 'Describe this music' : 'Describe this picture')+'">'+
      '<p class="what">'+esc(fkey? fkey.label : (formula? 'Formula' : 'Figure'))+
      (fkey&&fkey.key? '<kbd class="tag">'+esc(fkey.key)+'</kbd>' : '')+'</p>'+
      '<p class="sub">'+sub+'</p>'+
      (thumb? '<img class="altshot" src="'+esc(thumb)+'" alt="The picture being described">':'')+
      '<textarea id="altinput" rows="7" placeholder="'+
      (formula? 'The formula in words, e.g. y equals a x squared plus b x plus c'
               : 'A short description of the picture')+'">'+
      esc(guess)+'</textarea>'+
      '<div class="altact"><button type="button" class="btn small" id="altok">Use this</button>'+
      '<button type="button" class="btn ghost small" id="altskip">Skip</button></div>'+
      '<p class="hint">'+(enter? 'Enter or Tab accepts and moves on · Shift+Enter for a new line'+
        ' · Esc goes back to the page'
        : formula? 'Enter to check and edit this · Tab moves on without it · ? every key'
        : 'Enter to edit this · Tab accepts it and moves on · ? every key')+'</p></div>';
    // The keys are of no use while the question on screen is a sentence, and the column is only so
    // tall: folding them away is what makes room for the picture and a description box worth
    // writing in.
    setKeysCollapsed(true);

    var input=document.getElementById('altinput');

    function accept(){
      var text=input.value.trim();
      var before=ed.alts[elementId]!==undefined? ed.alts[elementId] : (e.alt||'');
      // A formula's box starts with its own text. Accepting that unchanged is not a description:
      // the text is what a screen reader reads anyway.
      if(formula && !before && text===(e.text||'').trim()) text='';
      closeAltPrompt();
      // Only a real change starts a save. Accepting Rebind's own guess unchanged -- which is most
      // of them, and the whole point of pre-filling it -- costs nothing and does not rebuild the
      // document, so tabbing through a page of pictures stays as quick as tabbing through prose.
      if(text!==before){
        ed.alts[elementId]=text;
        applyEdits();
        say('Description saved.');
      }
      focusNext(elementId);
    }
    function back(){ closeAltPrompt(); focusBox(elementId); }

    document.getElementById('altok').addEventListener('click', accept);
    document.getElementById('altskip').addEventListener('click', back);
    input.addEventListener('keydown',function(ev){
      if(ev.key==='Escape'){ ev.preventDefault(); back(); return; }
      // Tab out of the box is Tab through the document: it takes what is written and carries on,
      // so the walk is one unbroken run of Tab from the first element to the last whether or not
      // there are pictures in the way.
      if(ev.key==='Tab' && !ev.shiftKey){ ev.preventDefault(); accept(); return; }
      if(ev.key==='Enter' && !ev.shiftKey){ ev.preventDefault(); accept(); }
    });
    if(enter){
      input.focus();
      // Cursor at the end, not a selection: the guess is a starting point to edit, and selecting
      // it all would mean the first key typed silently destroys it.
      input.setSelectionRange(input.value.length, input.value.length);
    }
  }

  function closeAltPrompt(){
    var host=document.getElementById('altprompt');
    if(host && host.parentNode) host.parentNode.removeChild(host);
    setKeysCollapsed(false);
  }

  function setKeysCollapsed(collapsed){
    var keys=document.getElementById('keys');
    if(keys) keys.classList.toggle('folded', !!collapsed);
  }

  // The next element in the walk, carrying on to the next page at the end of this one -- what Tab
  // would have done, so accepting a description never costs a keystroke to get moving again.
  function focusNext(elementId){
    var items=elementsOnPage();
    var at=-1;
    items.forEach(function(e,i){ if(e.id===elementId) at=i; });
    var boxes=document.querySelectorAll('.ob');
    if(at>=0 && at+1<boxes.length){ boxes[at+1].focus(); return; }
    if(!turnPage(1) && boxes[at]) boxes[at].focus();
  }

  // Setting a type moves on to the next element by itself. Correcting a page is then a single
  // stream of keystrokes with no Tab between them -- and where the type was already right, Tab
  // steps past it. Running off the end of the page carries on to the next one, as Tab does.
  function setKind(elementId, tag, back){
    // A row is only ever a header row or a data row; any other type is the table's.
    var table=tableOfRow(elementId);
    if(table && tag!=='TH' && tag!=='TD' && tag!=='Artifact'){
      setKind(table, tag, back);
      say('Whole table: '+tagLabel(tag)+'.');
      return;
    }
    var items=elementsOnPage();
    var at=-1;
    items.forEach(function(e,i){ if(e.id===elementId) at=i; });
    // "Not read" is a type like any other as far as the editor is concerned -- it has to show as
    // the element's type, or pressing x looks like it did nothing. It reaches the server as a
    // removal rather than as a tag (there is no /Artifact structure element; content that should
    // not be read is drawn as an artifact instead), which stripArtifacts() below takes care of.
    ed.tags_edit[elementId]=tag;
    if(tag==='Artifact') ed.removed[elementId]=true; else delete ed.removed[elementId];
    ed.focused=null;
    drawStage();
    applyEdits();
    say(tagLabel(tag)+' set.');
    var boxes=document.querySelectorAll('.ob');
    if(back){
      if(at>0){ boxes[at-1].focus(); return; }
      if(!turnPage(-1, true) && boxes[at]) boxes[at].focus();
      return;
    }
    if(at>=0 && at+1<boxes.length){ boxes[at+1].focus(); return; }
    // A figure just made needs its description before anything else, so stay on it rather than
    // walking past the one thing that still needs a person.
    if(tag==='Figure' && boxes[at]){ boxes[at].focus(); return; }
    if(!turnPage(1) && boxes[at]) boxes[at].focus();
  }

  function showError(msg){
    if(elapsedTimer) clearInterval(elapsedTimer);
    if(poll) clearInterval(poll);
    document.body.classList.remove('wide');
    document.getElementById('intake').hidden=true;
    work.hidden=false;
    work.innerHTML='<h2 class="visually-hidden">Problem</h2>'+
      '<div class="panel error">'+
      '<div class="title" style="font-weight:600">That didn\'t work</div>'+
      '<p class="detail">'+esc(msg)+'</p>'+
      '<a class="reset" href="/">Try another document</a></div>';
    say('Error: '+msg);
  }
})();
</script>
</body>
</html>"""
