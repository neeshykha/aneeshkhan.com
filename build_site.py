#!/usr/bin/env python3
"""Build the standalone personal site (home + three story pages) into this folder.

Public copy rules: no firm iApartments figures (volumes, headcount, internal tool counts), no coworker,
customer, or vendor names. Contact is LinkedIn, plus an email link on the home page only. Push only on his yes.
"""
import os, html, re, subprocess, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
LINKEDIN = "https://www.linkedin.com/in/aneesh-khan-1820b6b5/"
EMAIL = "aneesh@aneeshkhan.com"  # shown on the home page only
HUB = "https://aneeshkhan.com/portfolio/"  # the portfolio repo, served under this domain once this repo is the user site
SITE_TITLE = "Aneesh Khan"

CSS = """
@font-face{font-family:'Inter Tight';font-style:normal;font-weight:400 800;font-display:swap;src:url(fonts/inter-tight-latin.woff2) format('woff2');
unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:'Inter Tight Fallback';font-weight:400 600;src:local('Arial');size-adjust:__SIZE_ADJUST__%;ascent-override:__ASCENT__%;descent-override:__DESCENT__%;line-gap-override:0%}
@font-face{font-family:'Inter Tight Fallback';font-weight:700 800;src:local('Arial Bold'),local('Arial-BoldMT');size-adjust:__BOLD_SIZE__%;ascent-override:__BOLD_ASCENT__%;descent-override:__BOLD_DESCENT__%;line-gap-override:0%}
:root{--bg:#fff6ec;--card:#fff;--ink:#2b211b;--ink-2:#5c4a3f;--ink-3:#7c685c;--line:#f1dcc8;--rule:#2b211b;
--accent:#c65d3b;--accent-strong:#a14a2d;--link:#b35334;--tint:rgba(198,93,59,.10);--dark:#2b211b;--dark-ink:#fff6ec;--dark-ink-2:#e6d3c4;
--btn:#2b211b;--btn-ink:#fff6ec;--mono:#c65d3b;--mono-ink:#fff;--good:#2f6b3a;
--sans:'Inter Tight','Inter Tight Fallback',ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
@media (prefers-color-scheme:dark){:root{--bg:#1c1511;--card:#2a201a;--ink:#f6ebdf;--ink-2:#c8b6a5;--ink-3:#a08d7c;--line:#3a2d25;--rule:#f6ebdf;
--accent:#e07a52;--accent-strong:#f09a75;--link:#e07a52;--tint:rgba(224,122,82,.14);--dark:#e07a52;--dark-ink:#1c1511;--dark-ink-2:#3a241a;
--btn:#e07a52;--btn-ink:#1c1511;--mono:#e07a52;--mono-ink:#1c1511;--good:#8fd19e;color-scheme:dark}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 var(--sans)}
.wrap{max-width:1180px;margin:0 auto;padding:0 40px 72px}
a{color:var(--link)}
:focus-visible{outline:2px solid var(--accent);outline-offset:3px;border-radius:4px}
.skip{position:absolute;left:-10000px;top:12px;background:var(--btn);color:var(--btn-ink);padding:10px 16px;border-radius:999px;font-weight:700;z-index:10}
.skip:focus{left:16px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);clip-path:inset(50%);white-space:nowrap}
nav.site{display:flex;gap:20px;flex-wrap:wrap;align-items:center;padding:24px 0 14px;border-bottom:1px solid var(--rule);font-size:15px}
nav.site .me{display:flex;align-items:center;gap:12px;font-weight:700;color:var(--ink);text-decoration:none;margin-right:auto}
.mono{width:38px;height:38px;border-radius:50%;background:var(--mono);color:var(--mono-ink);display:grid;place-items:center;font-weight:800;font-size:14px}
nav.site a{text-decoration:none;font-weight:600}
nav.site a[aria-current]{color:var(--ink)}
h1,h2,h3{margin:0;text-wrap:balance}
h1{font-size:74px;line-height:.98;letter-spacing:-.045em;font-weight:800;margin-top:56px;max-width:14ch}
h1 em{font-style:normal;color:var(--accent)}
h1.story{font-size:58px;max-width:16ch}
.kicker{font-size:15px;color:var(--ink-3);margin-top:44px;font-weight:600}
.kicker+h1{margin-top:12px}
.lede{font-size:20px;line-height:1.5;color:var(--ink-2);max-width:58ch;margin:26px 0 0 33%}
.btn{display:inline-block;margin:18px 0 0 33%;background:var(--btn);color:var(--btn-ink);border-radius:999px;padding:12px 22px;text-decoration:none;font-weight:700}
.g{display:grid;grid-template-columns:3fr 9fr;gap:20px;margin-top:56px;border-top:4px solid var(--rule);padding-top:16px}
.g>h2{font-size:15px;font-weight:700;letter-spacing:0}
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.story-tiles{align-items:start}
.tile{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:20px;color:var(--ink-2);font-size:15px}
.tile b{display:block;color:var(--ink);font-size:21px;line-height:1.2;letter-spacing:-.01em;margin-bottom:6px}
.tile .safe{display:block;color:var(--ink-3);font-size:14px;margin-top:8px}
.tile.dark{background:var(--dark);border-color:transparent;color:var(--dark-ink-2)}
.tile.dark b{color:var(--dark-ink)}.tile.dark .safe{color:var(--dark-ink-2)}
a.tile{text-decoration:none;display:block}
a.tile .go{display:block;margin-top:10px;font-weight:700;color:var(--link)}
a.tile.dark .go{color:var(--dark-ink)}
.cols4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.cols3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.topline b{display:block;border-top:3px solid var(--accent);padding-top:8px;font-size:17px}
.topline p{margin:6px 0 0;font-size:15px;color:var(--ink-2)}
.job small{color:var(--accent-strong);font-weight:700}.job b{display:block;font-size:20px}.job .what{font-size:14px;color:var(--ink-3)}
.job p{font-size:15px;color:var(--ink-2);margin:6px 0 0}
.hist{list-style:none;margin:0;padding:0}
.hist li{display:grid;grid-template-columns:200px 1fr;gap:20px;padding:14px 0;border-bottom:1px solid var(--line)}
.hist li:first-child{padding-top:0}
.hist .when{font-size:14px;color:var(--ink-3);font-weight:600;padding-top:3px}
.hist b{display:block;font-size:18px}.hist .co{color:var(--accent-strong);font-weight:600}
.hist p{margin:4px 0 0;font-size:15px;color:var(--ink-2)}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips span{border:1px solid var(--line);background:var(--card);border-radius:999px;padding:6px 14px;font-size:15px;font-weight:600}
.notes{list-style:none;margin:0;padding:0}
.notes li{padding:12px 0;border-bottom:1px solid var(--line)}
.notes a{font-size:19px;font-weight:700;text-decoration:none;color:var(--ink)}.notes a:hover{color:var(--accent)}
.notes small{display:block;color:var(--ink-3);font-size:14px}
.lately-when{font-size:14px;color:var(--ink-3);font-weight:600;margin:0 0 4px}
.lately{list-style:none;margin:0;padding:0;max-width:72ch}
.lately li{padding:12px 0;border-bottom:1px solid var(--line);font-size:17px;line-height:1.5;color:var(--ink-2)}
.lately b{color:var(--ink)}
article.note{max-width:66ch}
article.note p{font-size:19px;line-height:1.6;color:var(--ink-2);margin:0 0 18px}
.draft{display:inline-block;background:var(--tint);border:1px solid var(--accent);color:var(--accent-strong);border-radius:999px;padding:2px 10px;font-size:13px;font-weight:700;margin-left:8px;vertical-align:3px}
.flow{display:flex;flex-wrap:wrap;align-items:stretch;gap:8px;list-style:none;margin:0;padding:0}
.flow .box{flex:1 1 130px;border:1px solid var(--line);border-radius:14px;background:var(--card);padding:12px 14px}
.flow .box.me{border:2px solid var(--accent);background:var(--tint)}
.flow .box b{display:block;font-size:16px}
.flow .box span{font-size:14px;color:var(--ink-2)}
.flow .arr{align-self:center;color:var(--ink-3);font-size:20px}
.legend{font-size:14px;color:var(--ink-2);margin:10px 0 0}
.legend i{display:inline-block;width:18px;height:10px;border-radius:3px;background:var(--tint);border:2px solid var(--accent);vertical-align:-1px;margin-right:6px}
.flow-note{font-size:15px;color:var(--ink-2);margin:8px 0 0}
.tile ul{margin:0;padding-left:20px}.tile li{margin:4px 0;font-size:16px;color:var(--ink-2)}
.tile h3{font-size:17px;color:var(--ink);margin-bottom:8px}
.tile.changed{border:2px solid var(--accent)}
.next{font-size:18px;color:var(--ink-2);margin:0}.next b{color:var(--ink)}
.more{display:flex;gap:20px;flex-wrap:wrap;margin-top:48px;padding-top:14px;border-top:1px solid var(--rule);font-weight:600}
footer{margin-top:64px;padding-top:14px;border-top:1px solid var(--rule);font-size:14px;color:var(--ink-3)}
@media (max-width:820px){.wrap{padding:0 20px 56px}h1{font-size:44px}h1.story{font-size:38px}.lede,.btn{margin-left:0}
.g{grid-template-columns:1fr;gap:12px;margin-top:44px}.hist li{grid-template-columns:1fr;gap:4px}.tiles,.cols4,.cols3{grid-template-columns:1fr}
.flow{flex-direction:column}.flow .box{flex:0 0 auto}.flow .arr{transform:rotate(90deg);align-self:flex-start;margin-left:16px}}
p{text-wrap:pretty}
.copy{font:600 14px var(--sans);background:none;color:var(--link);border:1px solid var(--line);border-radius:999px;padding:6px 12px;margin-left:8px;cursor:pointer;vertical-align:1px;min-height:32px}
.copy[data-done]{color:var(--good)}
@media (max-width:820px){.copy{min-height:44px;padding:0 16px}}
/* Story accents: routing keeps terracotta; help center is ochre, case review is berry. Each pair passes 4.5:1 for links. */
.accent-help-center{--accent:#b7791f;--accent-strong:#946016;--link:#946016;--tint:rgba(183,121,31,.12)}
.accent-case-review{--accent:#b0466f;--accent-strong:#9c3a60;--link:#9c3a60;--tint:rgba(176,70,111,.10)}
@media (prefers-color-scheme:dark){.accent-help-center{--accent:#e0a84f;--accent-strong:#e0a84f;--link:#e0a84f;--tint:rgba(224,168,79,.14);--dark:#e0a84f}
.accent-case-review{--accent:#e889ad;--accent-strong:#e889ad;--link:#e889ad;--tint:rgba(232,137,173,.14);--dark:#e889ad}}
/* Try-it demos (demos/*.js). Each section stays hidden until its script runs, so a reader without JavaScript sees the story only. */
.demo{--good-bg:rgba(47,107,58,.12);--bad:#9b2c2c;--bad-bg:rgba(155,44,44,.10);--off:#e6d6c6;
background:var(--bg);border:1px solid var(--line);border-radius:16px;padding:20px;font-size:16px;line-height:1.5}
@media (prefers-color-scheme:dark){.demo{--good-bg:rgba(143,209,158,.14);--bad:#f19a9a;--bad-bg:rgba(241,154,154,.12);--off:#4a3a30}}
.demo *{box-sizing:border-box}
.demo h3{font-size:22px;line-height:1.15;letter-spacing:-.02em;font-weight:800;margin:0 0 6px}
.demo h4{margin:0;font-size:16px}
.demo .d-lede{color:var(--ink-2);margin:0 0 14px;max-width:62ch}
.demo .d-label{display:block;font-size:14px;color:var(--ink-2);font-weight:600;margin:12px 0 6px}
.demo button{font:700 15px var(--sans);border-radius:999px;padding:10px 18px;min-height:44px;cursor:pointer;background:var(--card);color:var(--ink);border:1px solid var(--line)}
.demo button.primary{background:var(--btn);color:var(--btn-ink);border-color:transparent}
.demo button[disabled]{opacity:.5;cursor:default}
.demo .d-controls{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;margin:0 0 14px}
.demo .d-controls label{display:flex;flex-direction:column;font-size:14px;font-weight:600;color:var(--ink-2);min-width:200px}
.demo input[type=range]{accent-color:var(--accent);width:100%;min-height:32px}
.demo .d-note{font-size:14px;color:var(--ink-3);margin:12px 0 0}
.demo .d-takeaway{font-size:17px;font-weight:700;margin:14px 0 0;color:var(--ink)}
.demo .d-next{margin:10px 0 0}
.demo .lanes{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.demo .lane{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px}
.demo .lane.push{border:2px solid var(--accent)}
.demo .lane .how{font-size:14px;color:var(--ink-3);margin:2px 0 10px}
.demo .q{display:flex;flex-wrap:wrap;gap:4px;min-height:34px;align-items:center;padding:6px 8px;border-radius:10px;background:var(--tint);margin-bottom:10px}
.demo .q .lbl{font-size:13px;font-weight:700;color:var(--ink-2);margin-right:6px}
.demo .dot{width:12px;height:12px;border-radius:50%;background:var(--accent);display:inline-block}
.demo .dot.old{background:var(--bad)}
.demo .qmore{font-size:13px;font-weight:700;color:var(--ink-2)}
.demo .agents{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px}
.demo .agent{border:1px solid var(--line);border-radius:10px;padding:6px;text-align:center;font-size:13px;font-weight:700;color:var(--ink-2)}
.demo .agent .slots{display:flex;gap:4px;justify-content:center;margin-top:4px;min-height:14px}
.demo .agent .slot{width:12px;height:12px;border-radius:50%;border:2px solid var(--line)}
.demo .agent .slot.busy{background:var(--ink-2);border-color:var(--ink-2)}
.demo .agent.off{background:var(--off);border-style:dashed}
.demo .agent.off .slot.busy{background:var(--bad);border-color:var(--bad)}
.demo .stats{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:12px}
.demo .stat b{display:block;font-size:30px;line-height:1;font-weight:800;letter-spacing:-.02em;white-space:nowrap}
.demo .stat span{font-size:14px;color:var(--ink-3)}
.demo .clock{font-size:14px;font-weight:700;color:var(--ink-2)}
.demo .ap{display:grid;grid-template-columns:3fr 2fr;gap:14px}
.demo .card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px}
.demo .cid{font-size:14px;color:var(--ink-3);font-weight:700}
.demo .ttl{font-size:19px;font-weight:800;line-height:1.2;margin:2px 0 6px}
.demo .ttl:focus{outline:none}.demo .ttl:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
.demo .ctx{font-size:15px;color:var(--ink-2);margin:0 0 10px}
.demo .drafted{border-left:4px solid var(--accent);background:var(--tint);border-radius:8px;padding:10px 12px;margin:0 0 12px}
.demo .drafted .kind{font-size:14px;font-weight:700;color:var(--ink-2)}
.demo .drafted p{margin:4px 0 0}
.demo .acts{display:flex;flex-wrap:wrap;gap:8px}
.demo textarea,.demo select{font:16px var(--sans);width:100%;border:1px solid var(--line);border-radius:10px;padding:8px 10px;background:var(--card);color:var(--ink);min-height:44px}
.demo .result{margin-top:12px;border-radius:10px;padding:10px 12px;font-weight:600;font-size:15px}
.demo .result.good{background:var(--good-bg);color:var(--good)}
.demo .result.bad{background:var(--bad-bg);color:var(--bad)}
.demo .sys dl{margin:8px 0 0;display:grid;grid-template-columns:auto 1fr;gap:4px 10px;font-size:14px}
.demo .sys dt{color:var(--ink-3)}
.demo .sys dd{margin:0;font-weight:700}
.demo .log{list-style:none;margin:10px 0 0;padding:0;font-size:14px;color:var(--ink-2)}
.demo .log li{padding:5px 0;border-top:1px solid var(--line)}
.demo .pill{display:inline-block;border-radius:999px;padding:2px 10px;font-size:13px;font-weight:700}
.demo .pill.same{background:var(--tint);color:var(--ink-2)}
.demo .pill.changed{background:var(--good-bg);color:var(--good)}
.demo .pill.stop{background:var(--bad-bg);color:var(--bad)}
.demo .gsteps{list-style:none;counter-reset:g;display:flex;flex-wrap:wrap;gap:6px 16px;margin:0 0 14px;padding:0;font-size:14px;font-weight:600;color:var(--ink-3)}
.demo .gsteps li{counter-increment:g}.demo .gsteps li::before{content:counter(g) ". "}
.demo .gsteps li.done{color:var(--good)}.demo .gsteps li.now{color:var(--ink);text-decoration:underline;text-underline-offset:4px}
.demo .trows{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.demo .trows:focus{outline:none}
.demo .trow{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--good);border-radius:12px;padding:12px 14px}
.demo .trow.fail{border-left-color:var(--bad)}
.demo .thead{font-weight:700;margin-bottom:6px}
.demo .trow dl{margin:0;display:grid;grid-template-columns:auto 1fr;gap:2px 12px;font-size:15px}
.demo .trow dt{color:var(--ink-3);font-weight:600}.demo .trow dd{margin:0;color:var(--ink-2)}
.demo .tfoot{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;margin-top:8px}
.demo .tfoot .why{font-size:14px;color:var(--bad);font-weight:600;flex:1 1 200px}
.demo .tfoot button{margin-left:auto}
.demo .sent{margin-top:12px;background:var(--card);border:1px dashed var(--line);border-radius:12px;padding:12px 14px}
.demo .sent ul{margin:6px 0 0;padding-left:20px}
.demo .gate{display:flex;flex-wrap:wrap;align-items:center;gap:10px 14px;margin-top:16px}
.demo .gate-why{font-weight:700}.demo .gate-why.bad{color:var(--bad)}.demo .gate-why.good{color:var(--good)}
@media (max-width:720px){.demo{padding:16px}.demo .lanes,.demo .ap{grid-template-columns:1fr}.demo .stat b{font-size:26px}.demo .trow dl{grid-template-columns:1fr}.demo .trow dt{margin-top:4px}}
.accent-launch-hold{--accent:#2a6f62;--accent-strong:#276b5d;--link:#276b5d;--tint:rgba(42,111,98,.10)}
@media (prefers-color-scheme:dark){.accent-launch-hold{--accent:#6cc4b0;--accent-strong:#6cc4b0;--link:#6cc4b0;--tint:rgba(108,196,176,.14);--dark:#6cc4b0}}
/* Page changes: the tile you click grows into the story's headline; the nav holds still. Off under reduced motion. */
@view-transition{navigation:auto}
nav.site{view-transition-name:site-nav}
@media (prefers-reduced-motion:no-preference){::view-transition-group(*){animation-duration:.4s;animation-timing-function:cubic-bezier(.2,.7,.2,1)}}
@media (prefers-reduced-motion:reduce){@view-transition{navigation:none}}
/* Flow steps rise in one after another as the diagram scrolls into view, where supported and wanted. */
@keyframes rise{from{opacity:0;translate:0 14px}to{opacity:1;translate:0 0}}
@supports (animation-timeline:view()){@media (prefers-reduced-motion:no-preference){
.flow .box,.flow .arr{animation:rise linear both;animation-timeline:view()}
.flow li:nth-child(1){animation-range:entry 0% entry 50%}.flow li:nth-child(2),.flow li:nth-child(3){animation-range:entry 10% entry 60%}
.flow li:nth-child(4),.flow li:nth-child(5){animation-range:entry 20% entry 70%}.flow li:nth-child(6),.flow li:nth-child(7){animation-range:entry 30% entry 80%}
.flow li:nth-child(n+8){animation-range:entry 40% entry 90%}}}
/* Printing the home page gives a plain resume: no nav or buttons, black on white, outside links spelled out. */
@media print{
@page{margin:14mm}
:root{--bg:#fff;--card:#fff;--ink:#000;--ink-2:#222;--ink-3:#444;--line:#bbb;--rule:#000;--accent:#000;--accent-strong:#000;--link:#000;--tint:transparent;--dark:#fff;--dark-ink:#000;--dark-ink-2:#222}
body{font-size:11pt}.wrap{padding:0;max-width:none}
nav.site,.skip,.copy,.more,.go,.legend,[data-try]{display:none!important}
.btn{display:inline;background:none;color:#000;padding:0;border:0;margin:0!important;font-weight:600}
h1{font-size:26pt;margin-top:0;max-width:none}h1.story{font-size:22pt}h1 em{color:#000}
.lede{margin-left:0;font-size:12pt}.g{margin-top:14pt;grid-template-columns:1fr 4fr}.g h2{break-after:avoid}
.tile,.tile.dark{background:#fff;border:1px solid #999;color:#222;break-inside:avoid}.tile.dark b{color:#000}
.hist li,.notes li,.lately li{break-inside:avoid}
.flow .box,.flow .arr{animation:none!important;opacity:1!important}
main a[href^="http"]::after{content:" (" attr(href) ")";font-weight:400;font-size:9pt;color:#444;word-break:break-all}
a{color:#000;text-decoration:none}}
"""

# Icons are files at the root (favicon.svg, favicon.ico, apple-touch-icon.png), made by make_icons.py.

# GoatCounter site code: neeshykha.goatcounter.com, created by Aneesh Dec 15, 2026. Empty means no counter tag.
# The script is the pinned v5 with GoatCounter's published SRI hash (rechecked against the live file Dec 15, 2026).
GOATCOUNTER = "neeshykha"
GC_TAG = ('<script data-goatcounter="https://{code}.goatcounter.com/count" async src="https://gc.zgo.at/count.v5.js" '
          'crossorigin="anonymous" integrity="sha384-atnOLvQb9t+jTSipvd75X2yginT4PjVbqDdlJAmxMm+wYElFmeR6EmLP5bYeoRVQ"></script>')


# Arial sized to match Inter Tight while the font loads, so the swap doesn't shift the layout.
# Measured in the browser Dec 15, 2026 (canvas widths over the home page text, font-box ascent and descent).
FALLBACK = dict(size=96.2, ascent=100.71, descent=25.07,  # widths 0.962 of Arial at 400; ascent .9688, descent .2412 of the em
                bold_size=97.8, bold_ascent=99.06, bold_descent=24.66)  # widths 0.978 of Arial Bold at 800


def css():
    return (CSS.strip().replace("__SIZE_ADJUST__", f"{FALLBACK['size']:.2f}")
            .replace("__ASCENT__", f"{FALLBACK['ascent']:.2f}").replace("__DESCENT__", f"{FALLBACK['descent']:.2f}")
            .replace("__BOLD_SIZE__", f"{FALLBACK['bold_size']:.2f}").replace("__BOLD_ASCENT__", f"{FALLBACK['bold_ascent']:.2f}")
            .replace("__BOLD_DESCENT__", f"{FALLBACK['bold_descent']:.2f}") + "\n"
            # a home tile's title and its story's headline share a transition name; kept here because the HTML
            # validator doesn't know view-transition-name yet and checks inline styles
            + "".join(f".vt-{slug}{{view-transition-name:story-{slug}}}" for slug in STORIES) + "\n")


def e(s):
    return html.escape(s, quote=False)


PAGES = [("index.html", "Home"), ("routing/", "Routing"), ("help-center/", "Help center"), ("case-review/", "Case review"), ("notes/", "Notes")]


SITE = "https://aneeshkhan.com/"


def updated():
    """The date of the last content change: today while build_site.py has uncommitted edits, otherwise the date
    of the last commit that touched it. A rebuild with no changes doesn't move it."""
    def git(*a):
        return subprocess.run(["git", *a], cwd=HERE, capture_output=True, text=True).stdout.strip()
    day = datetime.date.today() if git("status", "--porcelain", "--", "build_site.py") else None
    if day is None:
        stamp = git("log", "-1", "--format=%cs", "--", "build_site.py")
        day = datetime.date.fromisoformat(stamp) if stamp else datetime.date.today()
    return f"{day:%B} {day.day}, {day.year}"


UPDATED = updated()

# A page change that gets cut short (a second click mid-animation) rejects the transition's promises; this keeps
# that out of the console. It has to run before the page first renders, so it sits in <head>.
VT_QUIET = ("<script>for(const n of['pageswap','pagereveal'])addEventListener(n,(e)=>{const v=e.viewTransition;"
            "if(v)for(const k of['ready','finished','updateCallbackDone'])v[k].catch(()=>{})});"
            # Chrome sometimes skips a transition before the handler above can attach ("Page already revealed");
            # only that skipped-transition error is silenced
            "addEventListener('unhandledrejection',(e)=>{const r=e.reason;"
            "if(r&&r.name==='InvalidStateError'&&/Transition was aborted/.test(r.message))e.preventDefault()})</script>")

# Chrome and Edge fetch a same-site page when the pointer rests on its link. Prefetch only, so nothing renders
# or counts a visit until someone actually opens the page.
PREFETCH = ('<script type="speculationrules">{"prefetch":[{"where":{"and":[{"href_matches":"/*"},'
            '{"not":{"href_matches":"/samples/*"}}]},"eagerness":"moderate"}]}</script>')


def page(title, desc, body, current, depth, path="", base=None, accent="", md=True):
    """base overrides the relative prefix; 404.html uses "/" because GitHub serves it at any depth.
    path=None leaves out the canonical and og:url (the 404 page has no address of its own)."""
    up = base if base is not None else "../" * depth
    links = []
    for href, label in PAGES[1:]:
        cur = ' aria-current="page"' if label == current else ""
        links.append(f'<a href="{up}{href}"{cur}>{label}</a>')
    nav = (f'<nav class="site"><a class="me" href="{up or "./"}"><span class="mono" aria-hidden="true">AK</span>Aneesh Khan</a>' + "".join(links)
           + f'<a href="{LINKEDIN}">LinkedIn ↗</a></nav>')
    where = (f'<meta property="og:url" content="{SITE}{path}"><link rel="canonical" href="{SITE}{path}">') if path is not None else ""
    counter = GC_TAG.format(code=GOATCOUNTER) if GOATCOUNTER else ""
    twin = '<link rel="alternate" type="text/markdown" href="index.md">' if md else ""
    extra = (f' · <a href="{up}ai/">How I use AI</a>' if AI_PAGE_LIVE else "") + (f' · <a href="{up}now/">Now</a>' if LATELY["lines"] else "")
    body_cls = f' class="accent-{accent}"' if accent else ""
    return external_new_tab(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{VT_QUIET}<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Aneesh Khan">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}og-card.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="627">
<meta property="og:image:alt" content="Aneesh Khan: support operations, built with AI and Salesforce"><meta name="twitter:card" content="summary_large_image">
{where}
<meta name="color-scheme" content="light dark">
<link rel="preload" href="{up}fonts/inter-tight-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="{up}favicon.ico" sizes="32x32"><link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<link rel="stylesheet" href="{up}style.css">{twin}{PREFETCH}{counter}</head>
<body{body_cls}><a class="skip" href="#main">Skip to content</a><div class="wrap">{nav}
<main id="main">
{body}
</main>
<footer>Aneesh Khan · Atlanta · <a href="{LINKEDIN}">Message me on LinkedIn ↗</a> · <a href="{HUB}">Open-source tools I've built ↗</a>{extra} · Updated {UPDATED}</footer>
</div></body></html>
""")


EXTERNAL = re.compile(r'<a ((?:class="[^"]*" )?)href="(https?://[^"]+)"')


def external_new_tab(doc):
    """Links that leave aneeshkhan.com open in a new tab; links between its own pages stay in the same tab."""
    return EXTERNAL.sub(lambda m: f'<a {m.group(1)}href="{m.group(2)}" target="_blank" rel="noopener"', doc)


def flow(boxes, note="", label="How it works"):
    """An ordered list, so screen readers read every step; the arrows are hidden from them."""
    out = [f'<ol class="flow" aria-label="{e(label)}, in {len(boxes)} steps">']
    for i, (t, s, me) in enumerate(boxes):
        if i:
            out.append('<li class="arr" aria-hidden="true">→</li>')
        mark = '<span class="sr"> (I approve this step or can undo it)</span>' if me else ""
        out.append(f'<li class="box{" me" if me else ""}"><b>{e(t)}</b><span>{e(s)}</span>{mark}</li>')
    out.append("</ol>")
    out.append('<p class="legend"><i></i>Where I approve the step or can undo it</p>')
    if note:
        out.append(f'<p class="flow-note">{e(note)}</p>')
    return "".join(out)


def story(s, slug):
    def ul(items):
        return "<ul>" + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>"
    demo = (f'<section class="g" data-try hidden><h2>Try it</h2><div class="demo" data-demo="{s["demo"]}"></div></section>'
            f'<script src="../demos/{s["demo"]}.js" defer></script>\n') if s.get("demo") else ""
    nlink = f' <a href="{s["next_link"][0]}">{e(s["next_link"][1])}</a>' if s.get("next_link") else ""
    live = ('<section class="g"><h2>How it went live</h2><div>' + flow(s['flow2'], label='How it went live') + '</div></section>') if s.get('flow2') else ''
    body = f"""<p class="kicker">{e(s['kicker'])}</p>
<h1 class="story vt-{slug}">{e(s['title'])}</h1>
<p class="lede">{e(s['lede'])}</p>
<section class="g"><h2>How it works</h2><div>{flow(s['flow'], s.get('flow_note', ''))}</div></section>
{demo}{live}
<section class="g"><h2>The work</h2><div class="tiles story-tiles">
<div class="tile dark"><h3 style="color:var(--dark-ink)">Before</h3><p style="margin:0">{e(s['before'])}</p></div>
<div class="tile"><h3>What I built</h3>{ul(s['built'])}</div>
<div class="tile changed"><h3>What changed</h3>{ul(s['changed'])}</div>
<div class="tile"><h3>How I kept it safe</h3>{ul(s['safe'])}</div>
</div></section>
<section class="g"><h2>Next</h2><p class="next">{e(s['next'])}{nlink}</p></section>
<div class="more">{''.join(f'<a href="../{h}">{e(l)}</a>' for h, l in s['more'])}</div>"""
    return page(f"{s['title']} · Aneesh Khan", s["lede"], body, s["nav"], 1, f"{slug}/", accent=slug if slug != "routing" else "")  # routing keeps the site's terracotta


STORIES = {
    "routing": dict(
        nav="Routing", kicker="Salesforce Omni-Channel · Tier 1 support · 2026", demo="routing",
        title="Routing that doesn't wait on a person",
        lede="How I moved our Tier 1 team from picking cases out of a shared queue to Salesforce pushing each new case to whoever's free.",
        flow=[("New case", "email, phone, or text", False),
              ("Routed queue", "anything that needs an agent", False),
              ("Push to the freest agent", "by open capacity", False),
              ("Agent accepts", "the case has an owner", False)],
        flow_note="When an agent signs off, a handback flow returns their open cases to the routed queue. Cases that shouldn't be pushed wait in a separate parked queue.",
        flow2=[("Build in the sandbox", "weeks of live testing", False),
               ("Scripted tests and a pilot", "13 of 13 tests, two agents", False),
               ("My go-live call", "after a read-only production check", True),
               ("Live, rollback ready", "one deploy undoes it", True)],
        before="New cases landed in one shared queue. Agents took them by hand or a teammate handed them out, and a lot of cases sat with no owner until someone noticed.",
        built=["Omni-Channel push routing that sends each new case to the agent with the most open capacity.",
               "A parked queue, kept apart from the routed one, for cases that shouldn't be pushed.",
               "A handback flow that returns an agent's open cases to the queue when they sign off.",
               "A guard so nobody can claim a case around the router, and in-progress cases counted toward each agent's capacity."],
        changed=["New cases reach an agent in seconds instead of minutes.",
                 "Nobody on the team spends time handing out work.",
                 "After go-live I gave text and case pushes different alert sounds, after tracing a rise in missed text pushes to the two sounding alike."],
        safe=["Weeks of build and live testing in the sandbox, including 13 of 13 scripted tests and a two-agent pilot.",
              "A read-only production check before deploy, which caught a bug in the deploy package.",
              "A rollback that takes one deploy, and a same-day decision point to keep it or roll back.",
              "The team heard about every change before it went live."],
        next="A status form that asks Tier 1 for what each case status needs, already built and tested in the sandbox.",
        more=[("help-center/", "Next: a help center the AI agent can answer from"), ("case-review/", "A daily review of every stuck case")]),
    "help-center": dict(
        nav="Help center", kicker="Salesforce Knowledge · AI support agent · 2026",
        title="A help center our AI agent can answer from",
        lede="How I rebuilt the knowledge base behind our AI support agent and our public help site over a few days of releases.",
        flow=[("Real cases, Jira, Slack, calls", "what residents actually ask", False),
              ("Evidence pack per topic", "keep, merge, rewrite, or retire", False),
              ("Draft with Claude", "checked against test logins", False),
              ("My approval", "every article, by hand", True),
              ("Release and resync", "one-command rollback ready", True)],
        before="The AI agent could only answer from articles it could read. Some were in a format it skipped, many still carried years-old text, and some questions residents asked every day had no article at all.",
        built=["An evidence pack for each topic from real cases, Jira tickets, Slack threads, and call transcripts, with a keep, merge, rewrite, or retire call on every article.",
               "New and rewritten articles drafted with Claude, with every how-to checked screen by screen against test logins in the app and admin portal.",
               "Articles converted to the format the AI agent reads, and retired links redirected.",
               "A restyled public site where the agent's answer shows above the search results.",
               "Internal guides for the Tier 1 team on what to check before escalating."],
        changed=["The AI agent can read every public article, and most of the outdated ones are rewritten or retired.",
                 "When I replayed questions the agent had missed before the rebuild, most now get a better answer.",
                 "A contact form that hadn't created a single case in a year, because guests couldn't create cases, is gone."],
        safe=["A one-command rollback on every production release, and the AI agent resynced after each one.",
              "Every draft approved by hand, and no known-bug text in public articles.",
              "Coworker and resident details scrubbed from every screenshot.",
              "A sandbox test of Salesforce's newer site framework on a phone before deciding whether to move."],
        next="Let phone readership numbers decide whether to move the site to the newer framework, which loaded articles about three times faster in my test.",
        more=[("routing/", "Routing that doesn't wait on a person"), ("case-review/", "Next: a daily review of every stuck case")]),
    "case-review": dict(
        nav="Case review", kicker="Claude Code · Salesforce, Jira, Slack · 2026", demo="approval",
        title="A daily review of every stuck case",
        lede="How I replaced a weekly sweep of escalated cases with an AI-drafted review three times a weekday, where I approve every change.",
        flow=[("Salesforce, Jira, Slack", "every escalated, waiting, or pending case", False),
              ("One line per case", "and a drafted next step", False),
              ("My approval card", "approve, edit, redirect, or overrule", True),
              ("Write and log", "Salesforce, Jira, or Slack", False)],
        flow_note="Every time I correct a draft, the case can become a test. A regression suite replays those corrections against new versions of the workflow.",
        before="Escalated, waiting-on-engineering, and pending cases were checked by hand against a weekly checklist, and the context for each one lived in three places: the case, the Jira ticket, and the Slack thread.",
        built=["Three runs a weekday that pull every escalated, waiting-on-engineering, and pending case with its Jira ticket and Slack thread.",
               "A one-line summary per case and a drafted next step: a note to Tier 1, an email to the customer, a Jira filing, or a Slack reply.",
               "An approval card for each decision. On my yes it makes the Salesforce change, files the ticket, or sends the reply, and logs it.",
               "A full pass each morning and lighter passes later that cover only what moved.",
               "A regression suite built from the workflow's own past mistakes."],
        changed=["Every escalated case gets looked at three times a weekday instead of once a week.",
                 "Most drafts go out as written, so my time goes to the cases that need judgment.",
                 "The regression suite caught a bug that would have sent Tier 1 a placeholder where a ticket number belonged."],
        safe=["Nothing changes in Salesforce until I approve the exact text on the card.",
              "Each case is rechecked right before a write runs, and every write is logged.",
              "A scope check keeps findings about a whole property from going to a single customer.",
              "Reads go through a read-only Salesforce connector; writes run only through approved scripts."],
        next="Feed it the nightly call transcripts, so a claim about what was said on a call can be checked before a reply goes out.",
        more=[("routing/", "Routing that doesn't wait on a person"), ("launch-hold/", "Next: a launch that waited for my tests")]),
    # Every line here comes from the home tile and the "Test the AI agent the way a resident would" note. No vendor name.
    "launch-hold": dict(
        nav="", kicker="AI email agent · Vendor launch · 2026", demo="gate",
        title="A launch that waited for my tests",
        lede="How I tested an AI vendor's email agent with emails written the way residents write, and why I recommended holding its launch.",
        flow=[("Test emails", "written the way residents and property staff write", False),
              ("Agent replies", "test traffic only", False),
              ("Graded twice", "in Salesforce and in the vendor's log", False),
              ("My go or hold call", "against our escalation policy", True)],
        flow_note="Each test checks what the agent said against what it did. A reply that says a person has the case, with no handoff behind it, fails.",
        before="The vendor's demo checked each reply on its own. It couldn't show whether the agent did what its reply said, like passing a case to a person.",
        built=["Test emails written the way residents and property staff actually write, including replies to old threads.",
               "A grade for each one in two places, the case in Salesforce and the vendor's own log, against our escalation policy.",
               "A check of what the agent did against what it told the person."],
        changed=["The replies read well, but the tests showed the agent telling people it had passed them to a person when no handoff had happened.",
                 "I recommended holding the launch, and the vendor took on every fix I asked for before we went further.",
                 "I now grade every reply against what the agent actually did."],
        safe=["Test traffic only, with each result checked in Salesforce and in the vendor's own log.",
              "Grading compared each reply with the agent's actions, so a well-written reply couldn't pass on its own."],
        next="I've published an open-source version of these checks, with a made-up company and a synthetic agent.",
        next_link=("https://github.com/neeshykha/vendor-agent-uat-kit", "See vendor-agent-uat-kit ↗"),
        more=[("case-review/", "A daily review of every stuck case"), ("routing/", "Routing that doesn't wait on a person")]),
}

HOME_RESULTS = [
    ("routing/", "New cases reach an agent in seconds instead of minutes",
     "I moved our Tier 1 team to push routing in Salesforce, so nobody hands out cases by hand anymore.",
     "Tested in the sandbox with a two-agent pilot first, with a one-deploy rollback ready."),
    ("help-center/", "Every public help article can now be read by our AI agent",
     "I rebuilt the knowledge base it answers from, so residents get answers the agent couldn't give before.",
     "Every article approved by hand, with a one-command rollback on each release."),
    ("case-review/", "Every stuck case gets reviewed three times a weekday",
     "A Claude workflow drafts the next step for each escalated case, so my time goes to the ones that need judgment.",
     "Nothing changes in Salesforce until I approve it, and every write is logged."),
    ("launch-hold/", "An AI vendor's email launch waited until it passed my tests",
     "Scripted test emails showed the agent missing handoffs, so I recommended holding the launch, and the vendor took on every fix I asked for.",
     "Test traffic only, each result checked in Salesforce and in the vendor's own log."),
]
TEAM = [
    ("Hiring and scheduling", "I hire for the Tier 1 team through our outsourcing partner, and when we lost a late-shift seat I rebuilt the schedule as lines the team bid on, and every agent accepted one."),
    ("Training", "New hires train on a sandbox queue of real cases, recorded calls, and quizzes before they take live work, with an internal hub they can come back to on live work."),
    ("Coaching", "I coach from a weekly AI-graded review of calls and cases, and I turned eight weeks of email audits into writing rules for the team's Slack writing coach."),
    ("Escalation", "I own the line between Tier 1, field technicians, and engineering: what each team handles, and what a good handoff looks like."),
]
JOBS = [
    ("Luma", "2016 to 2018", "Mesh Wi-Fi startup, later acquired by First Alert",
     "First support hire, before launch. Grew support to 6 in-house and 12 outsourced agents, wrote the knowledge base, and moved chat from Zendesk to Intercom."),
    ("First Alert", "2018 to 2022", "Smoke and CO alarms and smart home",
     "Led teams of 12 to 20 agents, moved support from Zendesk to Salesforce, QA-tested 40+ firmware releases, and trained the team that took support over after the sale."),
    ("iApartments", "2023 to now", "Smart-apartment technology",
     "Inherited the support team and rebuilt it around AI: a Tier 1 team in the Philippines, the Dominican Republic, and Brazil, an AI agent I helped pick and roll out, and Salesforce automation I build myself."),
]
HISTORY = [
    ("Feb 2023 to now", "Tech Support and AI Ops Lead", "iApartments", "Inherited the support team and rebuilt it around AI and Salesforce automation."),
    ("Apr 2022 to Dec 2022", "Tier 3 Support Lead", "First Alert (Resideo)", "Led escalations, moved support from Zendesk to Salesforce, and trained the team that took it over."),
    ("Jan 2018 to Apr 2022", "Tier 2 Support Lead", "First Alert (Newell Brands)", "Led teams of 12 to 20 agents and QA-tested 40+ firmware releases."),
    ("Apr 2016 to Jan 2018", "Tier 2 Support Lead", "Luma, acquired by First Alert", "First support hire, before launch; grew support to 6 in-house and 12 outsourced agents."),
    ("May 2015 to Apr 2016", "Junior Systems Engineer", "Georgia Tech Institute for Information Security & Privacy", "Ran 25+ Linux and Windows servers for security research."),
]
TOOLS = ["Salesforce Service Cloud", "Flows", "Omni-Channel", "Knowledge", "SOQL", "Jira", "Slack", "RingCentral",
         "Claude Code", "MCP servers", "Python"]
NOTES = [
    dict(slug="test-like-a-resident", date="Dec 2026", title="Test the AI agent the way a resident would",
         body=["Before our AI agent took over inbound email, I wrote test emails the way residents and property staff actually write, including replies to old threads. Then I graded each one twice, once in Salesforce and once in the vendor's own log, against our escalation policy.",
               "The replies read well, but the agent told people it had passed them to a person when no handoff had happened. A demo never shows that failure, because a demo only checks the reply.",
               "I recommended holding the launch, and the vendor took on every fix I asked for before we went further. Now I grade what the agent actually did and check it against what it told the person."]),
    dict(slug="measure-your-own-tools", date="Dec 2026", title="I measured my own dashboard and cut it to a dot",
         body=["I built myself an operations board: a menu bar app that read Salesforce every two minutes and showed escalations, open cases, and each agent's status.",
               "Two weeks in, I checked how I actually used it. The full board had gone unopened for days at a time, and the summary was red almost constantly, so red meant nothing.",
               "I cut it down to a single dot that turns red only when something needs action within the hour, and tuned the rules until red was rare enough to matter. If you build a tool for yourself, measure whether you use it, the same way you would for a team."]),
    dict(slug="every-write-waits", date="Dec 2026", title="Every write waits for my yes",
         body=["Three times a weekday, a Claude workflow reads every escalated case with its Jira ticket and Slack thread and drafts what should happen next. It never acts on its own.",
               "Each draft becomes a card, and I approve, edit, redirect, or overrule it before anything changes in Salesforce. Most cards go through as written, so my attention goes to the few that need judgment.",
               "When I correct one, the correction can become a test, so the same mistake gets caught before the next version ships. That suite has already caught a bug that would have sent the team a placeholder instead of a ticket number. The approval step is why I trust it with real cases."]),
]

COPY_JS = ("<script>function copyText(t){const a=document.createElement('textarea');a.value=t;a.setAttribute('readonly','');"
           "a.style.cssText='position:fixed;opacity:0';document.body.appendChild(a);a.select();let ok=false;"
           "try{ok=document.execCommand('copy')}catch(x){}a.remove();return ok}"
           "document.querySelectorAll('[data-copy]').forEach((b)=>{b.hidden=false;b.onclick=async()=>{let ok=true;"
           "try{await navigator.clipboard.writeText(b.dataset.copy)}catch(x){ok=copyText(b.dataset.copy)}"
           "const s=b.nextElementSibling;b.textContent=ok?'Copied':'Press Cmd+C';if(ok)b.dataset.done='';"
           "if(s)s.textContent=ok?'Email address copied':'';"
           "if(!ok){const r=document.createRange();r.selectNodeContents(b.previousElementSibling);getSelection().removeAllRanges();getSelection().addRange(r)}"
           "setTimeout(()=>{b.textContent='Copy';delete b.dataset.done;if(s)s.textContent=''},2500)}})</script>")

# Recently shipped work, refreshed monthly after the Tuesday 1:1 (his picks, Dec 4, 2026).
# Shipped work only; no firm company figures; no coworker, customer, or vendor names;
# nothing that describes an internal gap that's still open.
LATELY = dict(month="December 2026", lines=[
    ("Two colleagues outside support now use Claude with Salesforce on their own.",
     "I set up their access through one permission set, and the one who writes to cases can only add internal notes, each after his own yes."),
    ("Gave the team three quick checks to run before sending a technician:",
     "the portal, a power cycle, and the batteries. I posted them to the team and coach on them through our weekly audit."),
    ("Signed order forms now route themselves.",
     "A flow labels each one the way our Tier 1 team did by hand, and the teammate who handles hardware orders merges it onto the waiting case in one tap. I tested it in a sandbox signed in as him before it went live."),
])

STEPS = [
    ("Before the first support hire", "An AI agent answers from the help center on day one, and someone reads what it closed every week."),
    ("The first support hire", "One person owns support and the AI agent together, with a knowledge base and escalation rules written from real tickets."),
    ("A Tier 1 team", "Agents in other time zones take what the AI can't, and every week someone checks what the AI actually solved."),
]


HOME_KICKER = "Tech Support and AI Ops Lead at iApartments · Atlanta · Ten years in support"
HOME_HEAD = "I run a support team across three countries and build the AI and Salesforce tools it works with."
HOME_LEDE = ("iApartments makes smart-apartment technology: locks, thermostats, leak sensors, and the resident app. "
             "My team supports the residents and property staff who use it. I hire, train, and coach the agents and run the team day to day.")
HOME_TOOLS_LINE = ("I also publish the tools that come out of this work, from an AI-readiness grader for help articles "
                   "to a read-only Salesforce connector for AI agents.")


def home():
    res = []
    for i, (href, b, rest, safe) in enumerate(HOME_RESULTS):
        cls = "tile dark" if i == 0 else "tile"
        vt = f' class="vt-{href.strip("/")}"' if href else ""
        inner = f"<b{vt}>{e(b)}</b>{e(rest)}<span class=\"safe\">How I kept it safe: {e(safe)}</span>"
        if href:
            res.append(f'<a class="{cls}" href="{href}">{inner}<span class="go">Read how →</span></a>')
        else:
            res.append(f'<div class="{cls}">{inner}</div>')
    jobs = "".join(f'<div class="job"><small>{e(w)}</small><b>{e(n)}</b><div class="what">{e(k)}</div><p>{e(p)}</p></div>'
                   for n, w, k, p in JOBS)
    team = "".join(f'<div class="topline"><b>{e(h)}</b><p>{e(p)}</p></div>' for h, p in TEAM)
    hist = "".join(f'<li><span class="when">{e(w)}</span><div><b>{e(t)}</b><span class="co">{e(c)}</span><p>{e(d)}</p></div></li>' for w, t, c, d in HISTORY)
    tools = "".join(f"<span>{e(t)}</span>" for t in TOOLS)
    lately_items = "".join(f"<li><b>{e(b)}</b> {e(r)}</li>" for b, r in LATELY["lines"])
    lately = (f'<section class="g"><h2>Lately{DRAFT}</h2><div><p class="lately-when">Updated {e(LATELY["month"])}</p>'
              f'<ul class="lately">{lately_items}</ul></div></section>') if LATELY["lines"] else ""
    notes = "".join(f'<li><a href="notes/{n["slug"]}/">{e(n["title"])}</a>{DRAFT}<small>{e(n["date"])}</small></li>' for n in NOTES)
    head = HOME_HEAD.replace("AI and Salesforce tools", "<em>AI and Salesforce tools</em>")
    body = f"""<p class="kicker">{e(HOME_KICKER)}</p>
<h1>{head}</h1>
<p class="lede">{e(HOME_LEDE)}</p>
<a class="btn" href="{LINKEDIN}" style="margin-right:14px">Message me on LinkedIn ↗</a> <a href="mailto:{EMAIL}" style="display:inline-block;margin-top:14px;font-weight:600">or email {EMAIL}</a><button class="copy" type="button" data-copy="{EMAIL}" aria-label="Copy email address" hidden>Copy</button><span class="sr" aria-live="polite" data-copied></span>{COPY_JS}
<section class="g"><h2>What I've built this year</h2><div class="tiles">{''.join(res)}</div></section>
{lately}
<section class="g"><h2>How I run the team</h2><div class="cols4">{team}</div></section>
<section class="g"><h2>Work history</h2><ol class="hist">{hist}</ol></section>
<section class="g"><h2>Tools I use</h2><div class="chips">{tools}</div></section>
<section class="g"><h2>Notes</h2><ul class="notes">{notes}</ul></section>
<section class="g"><h2>Open-source tools</h2><p class="next">{e(HOME_TOOLS_LINE)} <a href="{HUB}">See all of them ↗</a>.</p></section>"""
    return page("Aneesh Khan · Support operations and AI",
                "Tech Support and AI Ops Lead at iApartments. What I've built for a support team with AI and Salesforce.",
                body, "Home", 0)


DRAFT = '<span class="draft">Draft</span>' if os.environ.get("SITE_DRAFT") == "1" else ""


def note_page(n):
    body = f"""<p class="kicker">{e(n['date'])} · Notes{DRAFT}</p>
<h1 class="story">{e(n['title'])}</h1>
<article class="note" style="margin-top:28px">{''.join(f'<p>{e(x)}</p>' for x in n['body'])}</article>
<div class="more"><a href="../">All notes</a>{'<a href="../../ai/">How I use AI at work</a>' if AI_PAGE_LIVE and n['slug'] == 'every-write-waits' else ''}<a href="../../">Home</a></div>"""
    return page(f"{n['title']} · Aneesh Khan", n["body"][0], body, "Notes", 2, f"notes/{n['slug']}/")


def notes_index():
    items = "".join(f'<li><a href="{n["slug"]}/">{e(n["title"])}</a>{DRAFT}<small>{e(n["date"])}</small></li>' for n in NOTES)
    body = f"""<p class="kicker">Notes</p>
<h1 class="story">Short notes on running support with AI</h1>
<section class="g"><h2>All notes</h2><ul class="notes">{items}</ul></section>"""
    return page("Notes · Aneesh Khan", "Short notes on running support with AI.", body, "Notes", 1, "notes/")


# Plain-text twins: an index.md beside each page, listed in /llms.txt, for AI agents and anyone who wants text.
def md_contact():
    return f"Contact: [LinkedIn]({LINKEDIN}) or {EMAIL}. Updated {UPDATED}."


def md_home():
    out = [f"# {SITE_TITLE}", "", HOME_KICKER, "", HOME_HEAD, "", HOME_LEDE, "", md_contact(), "", "## What I've built this year", ""]
    for href, b, rest, safe in HOME_RESULTS:
        link = f" [Read how]({SITE}{href}index.md)" if href else ""
        out.append(f"- **{b}.** {rest} How I kept it safe: {safe}{link}")
    if LATELY["lines"]:
        out += ["", f"## Lately (updated {LATELY['month']})", ""] + [f"- **{b}** {r}" for b, r in LATELY["lines"]]
    out += ["", "## How I run the team", ""] + [f"- **{h}.** {p}" for h, p in TEAM]
    out += ["", "## Work history", ""] + [f"- {w}: **{t}**, {c}. {d}" for w, t, c, d in HISTORY]
    out += ["", "## Tools I use", "", ", ".join(TOOLS) + "."]
    out += ["", "## Notes", ""] + [f"- [{n['title']}]({SITE}notes/{n['slug']}/index.md) ({n['date']})" for n in NOTES]
    out += ["", "## Open-source tools", "", f"{HOME_TOOLS_LINE} [See all of them]({HUB})."]
    return "\n".join(out) + "\n"


def md_steps(title, boxes):
    return [f"## {title}", ""] + [f"{i}. **{t}**: {s}{' (I approve this step or can undo it.)' if me else ''}" for i, (t, s, me) in enumerate(boxes, 1)]


def md_story(s):
    out = [f"# {s['title']}", "", s["kicker"], "", s["lede"], ""] + md_steps("How it works", s["flow"])
    if s.get("flow_note"):
        out += ["", s["flow_note"]]
    if s.get("flow2"):
        out += [""] + md_steps("How it went live", s["flow2"])
    out += ["", "## Before", "", s["before"]]
    for key, h in (("built", "What I built"), ("changed", "What changed"), ("safe", "How I kept it safe")):
        out += ["", f"## {h}", ""] + [f"- {x}" for x in s[key]]
    nl = f" [{s['next_link'][1].rstrip(' ↗')}]({s['next_link'][0]})" if s.get("next_link") else ""
    out += ["", "## Next", "", s["next"] + nl, "", md_contact()]
    return "\n".join(out) + "\n"


def md_note(n):
    return "\n".join([f"# {n['title']}", "", f"{n['date']} · Notes", ""] + [x + "\n" for x in n["body"]] + [md_contact()]) + "\n"


def md_notes_index():
    return "\n".join(["# Short notes on running support with AI", ""]
                     + [f"- [{n['title']}]({SITE}notes/{n['slug']}/index.md) ({n['date']})" for n in NOTES]) + "\n"


def llms_txt():
    out = [f"# {SITE_TITLE}", "", f"> {HOME_HEAD} Tech Support and AI Ops Lead in Atlanta.", "",
           "Every page on this site has a plain-text copy at index.md beside it.", "", "## Pages", "",
           f"- [Home]({SITE}index.md): role, results, how I run the team, work history, and contact"]
    out += [f"- [{s['title']}]({SITE}{slug}/index.md): {s['lede']}" for slug, s in STORIES.items()]
    if AI_PAGE_LIVE:
        out.append(f"- [{AI_PAGE['title']}]({SITE}ai/index.md): {AI_PAGE['lede']}")
    if LATELY["lines"]:
        out.append(f"- [Now]({SITE}now/index.md): what I've worked on lately, updated {LATELY['month']}")
    out += ["", "## Notes", ""] + [f"- [{n['title']}]({SITE}notes/{n['slug']}/index.md)" for n in NOTES]
    return "\n".join(out) + "\n"


# /ai/: how I use AI at work. Every line comes from facts already on this site. It goes live only after
# Aneesh reads it; set AI_PAGE_LIVE = False to leave it out of the build, the footer, and the sitemap.
AI_PAGE_LIVE = True
AI_PAGE = {
    "title": "How I use AI at work",
    "kicker": "Claude, Claude Code, and Salesforce · Updated December 2026",
    "lede": "I use Claude every day to read cases, draft the next step, and check our AI agent. Nothing it drafts changes a live system until I approve it.",
    "sections": [
        ("What I hand to AI", [
            ("Reading.", "Three times a weekday, a Claude workflow reads every escalated case with its Jira ticket and Slack thread and drafts the next step.", "case-review/"),
            ("Drafting.", "New and rewritten help articles start as Claude drafts built from real cases, and I check every how-to screen by screen against test logins.", "help-center/"),
            ("Grading.", "I coach the team from a weekly AI-graded review of calls and cases.", ""),
        ]),
        ("What waits for my yes", [
            ("Every change to a case.", "I approve the exact text on the card before anything is written to Salesforce, and every write is logged.", ""),
            ("Every help article.", "Each one is approved by hand before it's published, with a one-command rollback on every release.", ""),
            ("Every correction.", "When I fix a draft, the fix can become a test, so the same mistake gets caught before the next version ships.", ""),
        ]),
        ("What I don't hand off", [
            ("The go-live call.", "Push routing went live on my call, after a read-only check in production and with a one-deploy rollback ready.", "routing/"),
            ("Whether an AI agent is ready for residents.", "I write the test emails the way residents write and grade each result myself, in Salesforce and in the vendor's own log.", "notes/test-like-a-resident/"),
        ]),
        ("This site", [
            ("Built with Claude Code.", "Claude drafts and builds the pages, and nothing goes up until I've read every line.", ""),
        ]),
    ],
}


def ai_page():
    def item(b, t, href):
        more = f' <a href="../{href}">Read more</a>' if href else ""
        return f"<li><b>{e(b)}</b> {e(t)}{more}</li>"
    secs = "".join(f'<section class="g"><h2>{e(h)}</h2><ul class="lately">{"".join(item(*x) for x in items)}</ul></section>'
                   for h, items in AI_PAGE["sections"])
    body = f"""<p class="kicker">{e(AI_PAGE['kicker'])}</p>
<h1 class="story">{e(AI_PAGE['title'])}</h1>
<p class="lede">{e(AI_PAGE['lede'])}</p>
{secs}
<div class="more"><a href="../notes/every-write-waits/">Every write waits for my yes</a><a href="../">Home</a></div>"""
    return page(f"{AI_PAGE['title']} · Aneesh Khan", AI_PAGE["lede"], body, "", 1, "ai/")


def md_ai():
    out = [f"# {AI_PAGE['title']}", "", AI_PAGE["kicker"], "", AI_PAGE["lede"]]
    for h, items in AI_PAGE["sections"]:
        out += ["", f"## {h}", ""] + [f"- **{b}** {t}" + (f" [Read more]({SITE}{href}index.md)" if href else "") for b, t, href in items]
    return "\n".join(out + ["", md_contact()]) + "\n"


# /now/: the same list as the home page's Lately block, on a page of its own. It exists only while Lately does.
def now_page():
    items = "".join(f"<li><b>{e(b)}</b> {e(r)}</li>" for b, r in LATELY["lines"])
    body = f"""<p class="kicker">Updated {e(LATELY['month'])}</p>
<h1 class="story">What I've worked on lately</h1>
<section class="g"><h2>This month</h2><ul class="lately">{items}</ul></section>
<div class="more"><a href="../notes/">Notes</a><a href="../">Home</a></div>"""
    return page("Now · Aneesh Khan", f"What Aneesh Khan has worked on lately, updated {LATELY['month']}.", body, "", 1, "now/")


def md_now():
    return "\n".join([f"# What I've worked on lately", "", f"Updated {LATELY['month']}", ""]
                     + [f"- **{b}** {r}" for b, r in LATELY["lines"]] + ["", md_contact()]) + "\n"


# /tools/ is a short address for the open-source tools page.
TOOLS_REDIRECT = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Open-source tools · Aneesh Khan</title><meta name="robots" content="noindex">
<link rel="canonical" href="{HUB}"><meta http-equiv="refresh" content="0; url={HUB}"></head>
<body><p>The open-source tools are at <a href="{HUB}">aneeshkhan.com/portfolio</a>.</p></body></html>
"""


def not_found():
    """404.html at the root. GitHub serves it at any depth, so every link is root-relative."""
    links = "".join(f'<li><a href="/{slug}/">{e(s["title"])}</a></li>' for slug, s in STORIES.items())
    body = f"""<p class="kicker">Page not found</p>
<h1 class="story">That page isn't here.</h1>
<p class="lede">The link may be mistyped, or the page may have moved. Here's what is on the site.</p>
<section class="g"><h2>Stories</h2><ul class="notes">{links}<li><a href="/notes/">Notes</a></li><li><a href="/">Home</a></li></ul></section>
<section class="g"><h2>Get in touch</h2><p class="next"><a href="{LINKEDIN}">Message me on LinkedIn ↗</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></section>"""
    return page("Page not found · Aneesh Khan", "That page isn't on aneeshkhan.com.", body, "", 0, None, base="/", md=False)


def sitemap_paths():
    """Public pages for sitemap.xml. The work samples stay out (they carry noindex)."""
    return ([""] + [f"{slug}/" for slug in STORIES] + ["notes/"] + [f"notes/{n['slug']}/" for n in NOTES]
            + (["ai/"] if AI_PAGE_LIVE else []) + (["now/"] if LATELY["lines"] else []))


def sitemap():
    urls = "".join(f"<url><loc>{SITE}{p}</loc></url>" for p in sitemap_paths())
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n'


# Every crawler is welcome, AI search and training crawlers included (his card pick, Dec 15, 2026).
ROBOTS = f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n"


def main():
    open(os.path.join(HERE, "style.css"), "w").write(css())
    open(os.path.join(HERE, "index.html"), "w").write(home())
    open(os.path.join(HERE, "404.html"), "w").write(not_found())
    open(os.path.join(HERE, "sitemap.xml"), "w").write(sitemap())
    open(os.path.join(HERE, "robots.txt"), "w").write(ROBOTS)
    open(os.path.join(HERE, ".nojekyll"), "w").write("")  # serve files as they are; Jekyll would turn .md files into pages
    open(os.path.join(HERE, "index.md"), "w").write(md_home())
    open(os.path.join(HERE, "llms.txt"), "w").write(llms_txt())
    for slug, s in STORIES.items():
        os.makedirs(os.path.join(HERE, slug), exist_ok=True)
        open(os.path.join(HERE, slug, "index.html"), "w").write(story(s, slug))
        open(os.path.join(HERE, slug, "index.md"), "w").write(md_story(s))
    extra = [("tools", TOOLS_REDIRECT, None)]
    if AI_PAGE_LIVE:
        extra.append(("ai", ai_page(), md_ai()))
    if LATELY["lines"]:
        extra.append(("now", now_page(), md_now()))
    for folder, doc, md in extra:
        os.makedirs(os.path.join(HERE, folder), exist_ok=True)
        open(os.path.join(HERE, folder, "index.html"), "w").write(doc)
        if md:
            open(os.path.join(HERE, folder, "index.md"), "w").write(md)
    os.makedirs(os.path.join(HERE, "notes"), exist_ok=True)
    open(os.path.join(HERE, "notes", "index.html"), "w").write(notes_index())
    open(os.path.join(HERE, "notes", "index.md"), "w").write(md_notes_index())
    for n in NOTES:
        os.makedirs(os.path.join(HERE, "notes", n["slug"]), exist_ok=True)
        open(os.path.join(HERE, "notes", n["slug"], "index.html"), "w").write(note_page(n))
        open(os.path.join(HERE, "notes", n["slug"], "index.md"), "w").write(md_note(n))
    print("built", 1 + len(STORIES), "pages in", HERE)


if __name__ == "__main__":
    main()
