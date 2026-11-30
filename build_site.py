"""Generates Md Ashraf Alam's portfolio site (one self-contained HTML file).
Usage: python build_site.py   (reads assets/, writes index.html)
   or: python build_site.py [photo.jpg] [output.html] [resume.pdf]
Needs: pip install pillow pymupdf   (or poppler's pdftoppm instead of pymupdf)"""
import base64, io, sys, glob, os, subprocess, tempfile, urllib.parse
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
PHOTO = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BASE, "assets", "AshrafDp2.jpeg")
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(BASE, "index.html")
RESUME = sys.argv[3] if len(sys.argv) > 3 else os.path.join(BASE, "assets", "Md_Ashraf_Alam_2026_CV_Updated.pdf")
EMAIL = "alamashraf70@gmail.com"
MAIL = "mailto:" + EMAIL + "?subject=" + urllib.parse.quote("Let’s work together") + "&body=" + urllib.parse.quote(
    "Hi Ashraf,\n\nI came across your portfolio and would like to talk about hiring you.\n\nName:\nCompany:\nRole or project:\n\nThanks,")

def photo_uri(path, size=360):
    im = Image.open(path).convert("RGB")
    w, h = im.size; s = min(w, h)
    im = im.crop(((w - s) // 2, 0, (w - s) // 2 + s, s)).resize((size, size), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=82, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

JOBS = [
    ("Application Support Specialist (IT)", "FMCO for International Maritime Industries", "Oct 2025 – Present",
     "L2/L3 support for SAP, IFS, PAAM, MRI Evo Go and Concept Evolution. Yes, all at once.",
     ["Manage user access, roles and permissions, so “I can’t log in” gets a real answer.",
      "Maintain system configuration and data accuracy across applications.",
      "Support security compliance and cross-department ERP integration.",
      "Write the documentation and support procedures nobody asks for until they need them."]),
    ("CAFM Administrator", "FMCO for International Maritime Industries", "Mar 2025 – Dec 2025",
     "Taught a facilities platform to keep its data honest.",
     ["Administered the Concept Evolution (MRI) CAFM platform.",
      "SQL scripting, database management, user access control and data integrity."]),
    ("Associate System Administrator", "FiveS Digital, Jamshedpur", "Jul 2023 – Nov 2024",
     "Where the sysadmin habits were formed.", []),
    ("Intern", "LetsGrowMore, Remote", "Mar 2022 – Aug 2022",
     "Everyone starts with a first commit.",
     ["Helped with data management and automation using GitHub and Microsoft Power BI."]),
]
CERTS = [
    ("LFCS Specialization", "Pearson on Coursera, 9 courses: storage, systemd, networking, security, containers and Bash."),
    ("Google IT Automation with Python", "Professional Certificate on Coursera: Python OS scripting, Git/GitHub, configuration management."),
    ("IBM DevOps and Software Engineering", "IBM on Coursera."),
    ("AWS Cloud Training", "Naresh i Technologies, Hyderabad, Sep 2022 – Apr 2023: EC2, S3, IAM, RDS, CloudWatch."),
]
SKILLS = ["AWS", "VPC", "EC2", "S3", "IAM", "RDS", "CloudWatch", "Linux", "SAP", "IFS", "PAAM", "MRI Concept Evolution",
          "MRI Evo Go", "FSI GO", "CAFM", "SQL", "Oracle PL/SQL", "MySQL", "SQLite", "Python", "Git", "GitHub", "Docker",
          "Power BI", "Security compliance", "ERP integration", "Documentation"]

def resume_assets(path):
    pdf = base64.b64encode(open(path, "rb").read()).decode()
    pages = []
    try:
        import fitz
        for p in fitz.open(path):
            pages.append(Image.open(io.BytesIO(p.get_pixmap(dpi=130).tobytes("png"))).convert("RGB"))
    except ImportError:
        with tempfile.TemporaryDirectory() as t:
            subprocess.run(["pdftoppm", "-r", "130", "-png", path, os.path.join(t, "p")], check=True)
            pages = [Image.open(f).convert("RGB") for f in sorted(glob.glob(os.path.join(t, "p*.png")))]
    imgs = ""
    for i, im in enumerate(pages, 1):
        b = io.BytesIO(); im.save(b, "JPEG", quality=82, optimize=True)
        imgs += f'<img alt="Resume page {i}" src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}">'
    return pdf, imgs

def shades_svg():
    """8-bit pixel sunglasses: stair-stepped black lenses with three white glint pixels each."""
    u, x0, y0, gap = 44 / 12, 106.0, 122.0, 9.0
    r = lambda x, y, w, h, f: f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{f}"/>'
    out, rx = [], x0 + 44 + gap
    for i in range(5):
        y = y0 + i * u
        out.append(r(x0 + i * u, y, (12 - i) * u + .2, u + .2, "#0a0a0a"))
        out.append(r(rx, y, (12 - i) * u + .2, u + .2, "#0a0a0a"))
    for i in (1, 2, 3):
        out.append(r(x0 + (i + 1) * u, y0 + i * u, u, u, "#ececec"))
        out.append(r(rx + i * u, y0 + i * u, u, u, "#ececec"))
    out.append(r(x0 + 44 - .2, y0, gap + .4, u, "#0a0a0a"))
    out.append(r(x0 - 8, y0 - 2.2, 8.4, 2.6, "#0a0a0a"))
    out.append(r(rx + 44 - .4, y0 - 2.2, 8.4, 2.6, "#0a0a0a"))
    return '<g class="shades" aria-hidden="true" shape-rendering="crispEdges">' + "".join(out) + "</g>"

def jobs_html():
    out = []
    for t, c, d, q, bl in JOBS:
        li = "".join(f"<li>{b}</li>" for b in bl)
        ul = f"<ul>{li}</ul>" if li else ""
        out.append(f'<article class="job rv"><span class="dot"></span><h3>{t}</h3>'
                   f'<p class="meta">{c} | {d}</p><p class="quip">{q}</p>{ul}</article>')
    return "".join(out)

def certs_html():
    return "".join(f'<div class="cert rv"><h3>{t}</h3><p>{d}</p></div>' for t, d in CERTS)

def skills_html():
    return "".join(f'<span style="--d:{i*40}ms">{s}</span>' for i, s in enumerate(SKILLS))

TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Md Ashraf Alam | IT Engineer</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=DM+Sans:wght@400;500;700&display=swap">
<style>
:root{--bg:#f1f6f7;--ink:#0d1b2a;--mute:#4d6075;--card:#fff;--line:#cfdbe2;--v:#5b3df5;--a:#0aa896;--g:#44712e;
box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px);color-scheme:light}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0a0f1e;--ink:#e9eefc;--mute:#9aa8c7;--card:#121a30;--line:#25304d;--v:#8b73ff;--a:#2de2c8;--g:#44712e;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#0a0f1e;--ink:#e9eefc;--mute:#9aa8c7;--card:#121a30;--line:#25304d;--v:#8b73ff;--a:#2de2c8;--g:#44712e;color-scheme:dark}
html{scroll-padding-top:env(safe-area-inset-top,0px);scroll-behavior:smooth}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:400 1.05rem/1.65 "DM Sans",system-ui,sans-serif;overflow-x:hidden}
h1,h2,h3{font-family:Syne,Georgia,sans-serif;margin:0;line-height:1.05}
:focus-visible{outline:3px solid var(--a);outline-offset:3px}
a{color:inherit}
#bar{position:fixed;top:env(safe-area-inset-top,0px);left:0;height:4px;width:100%;background:linear-gradient(90deg,var(--v),var(--a));transform:scaleX(0);transform-origin:0 50%;z-index:30}
#theme{position:fixed;right:16px;top:calc(16px + env(safe-area-inset-top,0px));z-index:30}
#dock{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(16px + env(safe-area-inset-bottom,0px));display:flex;gap:10px;align-items:center;padding:8px;border-radius:999px;background:color-mix(in srgb,var(--card) 82%,transparent);backdrop-filter:blur(12px);border:1.5px solid var(--line);z-index:40}
#dock .slot{display:inline-block;width:84px;height:46px}
.hire{background:linear-gradient(120deg,var(--v),#d6409f);box-shadow:0 0 0 0 color-mix(in srgb,var(--v) 60%,transparent);animation:pulse 2.4s infinite}
@keyframes pulse{70%{box-shadow:0 0 0 14px transparent}}
#exit{position:fixed;z-index:45;margin:0;transition:left .28s cubic-bezier(.3,1.4,.5,1),top .28s cubic-bezier(.3,1.4,.5,1)}
#toast{position:fixed;left:50%;top:calc(70px + env(safe-area-inset-top,0px));transform:translate(-50%,-20px);background:var(--ink);color:var(--bg);padding:.6rem 1.1rem;border-radius:999px;font-weight:700;opacity:0;pointer-events:none;transition:all .3s;z-index:60;max-width:90vw;text-align:center}
#toast.on{opacity:1;transform:translate(-50%,0)}
dialog{border:0;border-radius:22px;padding:0;width:min(780px,94vw);max-height:90svh;background:var(--card);color:var(--ink)}
dialog::backdrop{background:#0009;backdrop-filter:blur(5px)}
dialog[open]{animation:pop .4s cubic-bezier(.2,.9,.2,1)}
@keyframes pop{from{opacity:0;transform:translateY(40px) scale(.94)}}
.dh{display:flex;gap:8px;justify-content:space-between;align-items:center;padding:12px 16px;position:sticky;top:0;background:var(--card);border-bottom:1.5px solid var(--line)}
dialog img{width:100%;display:block}
@supports (animation-timeline:view()){
.rv{opacity:1;transform:none;transition:none;animation:rise linear both;animation-timeline:view();animation-range:entry 0% cover 30%}
@keyframes rise{from{opacity:0;transform:translateY(70px) scale(.95)}}
#bar{animation:prog linear both;animation-timeline:scroll(root)}
@keyframes prog{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.tl::after{height:0;animation:grow linear both;animation-timeline:view();animation-range:cover 12% cover 85%}
@keyframes grow{to{height:100%}}
.dpw{animation:drift linear both;animation-timeline:scroll(root);animation-range:0 90svh}
@keyframes drift{to{transform:translateY(110px) scale(.86);opacity:.25}}
h2{animation:slide linear both;animation-timeline:view();animation-range:entry 0% entry 90%}
@keyframes slide{from{letter-spacing:.12em;opacity:.2}}
}
.btn{font:700 1rem "DM Sans",sans-serif;border:0;border-radius:999px;padding:.75rem 1.4rem;cursor:pointer;text-decoration:none;display:inline-block;background:var(--v);color:#fff;transition:transform .2s,box-shadow .2s}
.btn:hover{transform:translateY(-2px);box-shadow:0 8px 22px color-mix(in srgb,var(--v) 45%,transparent)}
.btn.o{background:var(--card);color:var(--ink);border:1.5px solid var(--line)}
#boot{position:fixed;inset:0;background:#070b16;color:#7dffd8;font:500 1rem/1.9 ui-monospace,Menlo,Consolas,monospace;display:grid;align-content:center;padding:2rem;z-index:50;transition:transform .8s cubic-bezier(.7,0,.2,1);cursor:pointer}
#boot.out{transform:translateY(-100%)}
#boot p{margin:0;opacity:0;animation:ln .1s forwards}
@keyframes ln{to{opacity:1}}
section,header{max-width:1000px;margin:0 auto;padding:5rem 1.4rem 0}
header{min-height:100svh;display:grid;grid-template-columns:1.1fr .9fr;gap:2rem;align-items:center;padding-top:3rem}
h1{font-size:clamp(3rem,9vw,6rem);font-weight:800;letter-spacing:-.035em}
h1 .w{display:inline-block;white-space:nowrap}
h1 .l{display:inline-block;transform:translateY(110%);opacity:0;transition:transform .7s cubic-bezier(.2,.9,.2,1),opacity .7s}
.go h1 .l{transform:none;opacity:1}
.role{font:700 1.3rem Syne,sans-serif;color:var(--v);min-height:1.8em;margin:1rem 0 .4rem}
.role i{display:inline-block;width:3px;height:1.1em;background:var(--a);vertical-align:-.15em;animation:bl 1s steps(1) infinite}
@keyframes bl{50%{opacity:0}}
.lede{max-width:30em;color:var(--mute);font-size:1.15rem}
.row{display:flex;flex-wrap:wrap;gap:.8rem;margin-top:1.6rem}
.dpw{display:grid;place-items:center;perspective:700px;position:relative}
.dp{width:min(100%,360px);transition:transform .15s;animation:fl 6s ease-in-out infinite}
@keyframes fl{50%{translate:0 -10px}}
.dp{cursor:pointer}
.shades{opacity:0;transform:translateY(-40px);transition:transform .4s cubic-bezier(.3,1.6,.5,1),opacity .2s}
.dp:hover .shades,.dp:focus-visible .shades,.dp.on .shades{opacity:1;transform:none}
.pop{position:absolute;top:-4px;right:6%;z-index:5;background:var(--ink);color:var(--bg);padding:.45rem .95rem;border-radius:16px;font-weight:700;pointer-events:none;animation:bob 1.6s ease-in-out infinite;transition:opacity .3s}
.pop::after{content:"";position:absolute;bottom:-8px;left:22px;border:8px solid transparent;border-top-color:var(--ink);border-bottom:0}
.pop.off{opacity:0;animation:none}
@keyframes bob{50%{transform:translateY(-7px)}}
.dp svg{display:block;width:100%;height:auto;overflow:visible}
.ring{stroke-dasharray:810;stroke-dashoffset:810}
.go .ring{animation:dr 1.6s .4s forwards cubic-bezier(.5,0,.2,1)}
@keyframes dr{to{stroke-dashoffset:0}}
.band{opacity:0}.go .band{animation:ln .6s 1.5s forwards}
h2{font-size:clamp(2rem,6vw,3.2rem);font-weight:800;letter-spacing:-.02em;margin-bottom:1.4rem}
.rv{opacity:0;transform:translateY(34px) scale(.98);transition:opacity .7s,transform .7s}
.rv.in{opacity:1;transform:none}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:1rem;margin-top:1.8rem}
.stat{background:var(--card);border:1.5px solid var(--line);border-radius:20px;padding:1.2rem}
.stat b{font:800 2.8rem Syne,sans-serif;color:var(--v);display:block;line-height:1}
.stat span{color:var(--mute);font-size:.95rem}
.tl{position:relative;padding-left:2rem;--p:0%}
.tl::before{content:"";position:absolute;left:7px;top:0;bottom:0;width:3px;background:var(--line);border-radius:3px}
.tl::after{content:"";position:absolute;left:7px;top:0;width:3px;height:var(--p);background:linear-gradient(var(--v),var(--a));border-radius:3px}
.job{position:relative;background:var(--card);border:1.5px solid var(--line);border-radius:20px;padding:1.2rem 1.4rem;margin-bottom:1.1rem}
.job .dot{position:absolute;left:calc(-2rem + 1px);top:1.5rem;width:15px;height:15px;border-radius:50%;background:var(--a);box-shadow:0 0 0 5px var(--bg)}
.job h3{font-size:1.35rem}
.meta{color:var(--mute);margin:.3rem 0;font-size:.95rem}
.quip{font-weight:700;margin:.3rem 0}
.job ul{margin:.4rem 0 0;padding-left:1.2rem;color:var(--mute)}
.chips{display:flex;flex-wrap:wrap;gap:.55rem}
.chips span{border:1.5px solid var(--line);background:var(--card);border-radius:999px;padding:.3rem 1rem;font-weight:500;opacity:0;transform:scale(.7);transition:all .5s var(--d,0ms) cubic-bezier(.3,1.5,.5,1)}
.chips.in span{opacity:1;transform:none}
.chips span:hover{border-color:var(--v);color:var(--v)}
.cg{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:1rem}
.cert{background:var(--card);border:1.5px solid var(--line);border-radius:20px;padding:1.2rem;transition:transform .25s,opacity .7s}
.cert:hover{transform:translateY(-6px) rotate(-.6deg);border-color:var(--v)}
.cert h3{font-size:1.1rem;margin-bottom:.4rem}.cert p{margin:0;color:var(--mute);font-size:.95rem}
.game{background:var(--card);border:1.5px solid var(--line);border-radius:24px;padding:1.4rem}
.hud{display:flex;justify-content:space-between;flex-wrap:wrap;gap:.5rem;font-weight:700;margin-bottom:1rem}
.board{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;max-width:380px;margin:0 auto 1rem}
.cell{aspect-ratio:1;border-radius:20px;border:0;background:color-mix(in srgb,var(--v) 14%,var(--bg));font-size:2.6rem;cursor:pointer;display:grid;place-items:center;touch-action:manipulation}
.cell span{display:block;transform:scale(0);transition:transform .15s cubic-bezier(.3,1.8,.5,1)}
.cell.up span{transform:scale(1)}
.cell.hit{background:color-mix(in srgb,var(--a) 40%,var(--bg))}.cell.bad{background:#e5484d55}
#msg{text-align:center;min-height:1.7em;color:var(--mute);margin:0 0 1rem}
footer{max-width:1000px;margin:5rem auto 0;padding:2rem 1.4rem 5rem;color:var(--mute);border-top:1.5px solid var(--line)}
@media (max-width:760px){header{grid-template-columns:1fr;text-align:left}.dpw{order:-1;max-width:260px;margin:0 auto}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}.rv,.chips span,h1 .l,.band{opacity:1!important;transform:none!important}.ring{stroke-dashoffset:0}#boot{display:none}}
</style>
</head>
<body>
<div id="bar"></div>
<div id="boot" aria-hidden="true"></div>
<button class="btn o" id="theme" type="button">Switch theme</button>
<div id="dock"><a class="btn hire" href="__MAIL__">Hire me</a><span class="slot"></span></div>
<button class="btn o" id="exit" type="button" aria-label="Exit (it runs away)">Exit</button>
<div id="toast" role="status"></div>
<dialog id="rvw" aria-label="Resume preview"><div class="dh"><b>Resume preview</b><span><button class="btn" type="button" id="dl2">Download PDF</button> <button class="btn o" type="button" id="cl">Close</button></span></div>__PAGES__</dialog>

<header>
<div>
<h1 id="name" aria-label="Md Ashraf Alam">Md Ashraf Alam</h1>
<div class="role" aria-live="off"><span id="type"></span><i></i></div>
<p class="lede">I love technology. With 3+ years of hands-on experience, I enjoy working in IT support and cloud roles, where there’s always something new to fix, learn or automate.</p>
<div class="row"><a class="btn hire" href="__MAIL__">Hire me</a><button class="btn o" type="button" id="pv">Preview resume</button><button class="btn o" type="button" id="dl">Download resume</button><a class="btn o" href="#play">Squash a bug</a></div>
</div>
<div class="dpw"><div class="pop" id="pop">Click me!</div><div class="dp" id="dp" role="button" tabindex="0" aria-pressed="false" aria-label="Md Ashraf Alam, open to work. Click for sunglasses">
<svg viewBox="0 0 320 320" role="img" aria-label="Md Ashraf Alam, open to work">
<defs><clipPath id="c"><circle cx="160" cy="160" r="120"/></clipPath></defs>
<image href="__IMG__" x="40" y="40" width="240" height="240" clip-path="url(#c)" preserveAspectRatio="xMidYMid slice"/>
__SHADES__
<circle class="ring" cx="160" cy="160" r="127" fill="none" stroke="var(--g)" stroke-width="14" transform="rotate(-90 160 160)"/>
<g class="band"><path d="M59.5,218 A116,116 0 0 0 260.5,218" fill="none" stroke="var(--g)" stroke-width="46"/>
<path id="tp" d="M51.7,222.5 A125,125 0 0 0 268.3,222.5" fill="none"/>
<text fill="#fff" font-family="Helvetica Neue,Arial,sans-serif" font-weight="700" font-size="25" letter-spacing="1.5"><textPath href="#tp" startOffset="50%" text-anchor="middle">#OPENTOWORK</textPath></text></g>
</svg></div></div>
</header>

<section id="about"><h2 class="rv">Boring on paper, fun in production</h2>
<p class="rv" style="max-width:40em">Technology has always been what I love most. Over 3+ years I’ve supported business-critical systems like SAP, IFS, PAAM and MRI Concept Evolution, and I enjoy every part of IT support: helping people, solving problems and keeping systems running smoothly. Now I’m building my cloud skills with AWS, Linux, Python and Docker, and I’m looking for IT support or cloud roles where I can keep learning and keep things running.</p>
<div class="stats rv"><div class="stat"><b data-n="3" data-s="+">0</b><span>years in IT</span></div><div class="stat"><b data-n="5">0</b><span>platforms supported</span></div><div class="stat"><b data-n="3">0</b><span>Coursera programs finished</span></div><div class="stat"><b data-n="8.5" data-f="1">0</b><span>CGPA in BCA</span></div></div></section>

<section><h2 class="rv">Where I’ve been fixing things</h2><div class="tl" id="tl">__JOBS__</div></section>

<section><h2 class="rv">Tools I reach for</h2><div class="chips" id="chips">__SKILLS__</div></section>

<section><h2 class="rv">Homework I finished</h2><div class="cg">__CERTS__</div>
<p class="rv" style="color:var(--mute)">Also: MCA at Manipal University Jaipur (Online, 2025 – 2027, pursuing) and BCA at KMPM Vocational College (2019 – 2022). English (fluent), Hindi (native).</p></section>

<section id="play"><h2 class="rv">Squash the bugs</h2>
<div class="game rv"><div class="hud"><span>Score: <b id="sc">0</b></span><span>Time: <b id="tm">20</b>s</span><span>Best: <b id="bs">0</b></span></div>
<div class="board" id="board"></div><p id="msg">Squash 🐛 bugs. Don’t touch the 💾 production database, it costs 3 points.</p>
<div class="row" style="justify-content:center;margin:0"><button class="btn" id="start" type="button">Start shift</button></div></div></section>

<section><h2 class="rv">Something broken? Or hiring?</h2><p class="rv">Based in Jubail, Eastern Province, Saudi Arabia, and open to IT Engineer and Cloud Support roles.</p>
<a class="btn hire" href="__MAIL__">Hire me</a> <a class="btn o" href="mailto:alamashraf70@gmail.com">alamashraf70@gmail.com</a></section>
<footer>Generated with Python, styled with CSS, debugged with patience. No tickets were harmed.</footer>

<script>
(function(){
var d=document,R=d.documentElement,rm=matchMedia("(prefers-reduced-motion:reduce)").matches;
var boot=d.getElementById("boot"),L=["> connecting to ashraf.sys …","> checking roles and permissions … granted","> data integrity … looks fine","> status: open to work"];
L.forEach(function(t,i){var p=d.createElement("p");p.textContent=t;p.style.animationDelay=(i*380)+"ms";boot.appendChild(p)});
var nm=d.getElementById("name"),txt=nm.textContent;nm.textContent="";
txt.split(" ").forEach(function(w,wi){var s=d.createElement("span");s.className="w";w.split("").forEach(function(c,i){var l=d.createElement("span");l.className="l";l.textContent=c;l.style.transitionDelay=(wi*250+i*45)+"ms";s.appendChild(l)});nm.appendChild(s);nm.appendChild(d.createTextNode(" "))});
function go(){if(R.classList.contains("go"))return;boot.classList.add("out");R.classList.add("go");type()}
setTimeout(go,rm?0:2200);boot.addEventListener("click",go);
var roles=["Application Support (SAP, IFS, PAAM)","AWS and Linux tinkerer","SQL whisperer","Python automation fan"],ri=0,ci=0,del=false,te=d.getElementById("type"),started=false;
function type(){if(started)return;started=true;(function t(){var r=roles[ri];ci+=del?-1:1;te.textContent=r.slice(0,ci);var w=60;if(!del&&ci===r.length){del=true;w=1400}else if(del&&ci===0){del=false;ri=(ri+1)%roles.length;w=300}setTimeout(t,w)})()}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");if(e.target.classList.contains("stat")||e.target.classList.contains("stats"))cnt();io.unobserve(e.target)}})},{threshold:.15});
d.querySelectorAll(".rv,.chips").forEach(function(e){io.observe(e)});
var counted=false;function cnt(){if(counted)return;counted=true;d.querySelectorAll("[data-n]").forEach(function(b){var n=+b.dataset.n,f=+b.dataset.f||0,s=b.dataset.s||"",t0=performance.now();(function s2(t){var k=Math.min((t-t0)/1200,1);b.textContent=(n*(1-Math.pow(1-k,3))).toFixed(f)+(k===1?s:"");if(k<1)requestAnimationFrame(s2)})(t0)})}
var bar=d.getElementById("bar"),tl=d.getElementById("tl");
function sc(){var h=R.scrollHeight-innerHeight;bar.style.transform="scaleX("+(h>0?scrollY/h:0)+")";var r=tl.getBoundingClientRect(),p=Math.min(Math.max((innerHeight*.65-r.top)/r.height,0),1);tl.style.setProperty("--p",(p*100)+"%")}
addEventListener("scroll",sc,{passive:true});sc();
var dp=d.getElementById("dp");
if(!rm)d.addEventListener("pointermove",function(e){var x=e.clientX/innerWidth-.5,y=e.clientY/innerHeight-.5;dp.style.transform="rotateY("+(x*14)+"deg) rotateX("+(-y*14)+"deg)"});
d.getElementById("theme").addEventListener("click",function(){var t=R.getAttribute("data-theme"),dk=t?t==="dark":matchMedia("(prefers-color-scheme:dark)").matches;var f=function(){R.setAttribute("data-theme",dk?"light":"dark")};if(d.startViewTransition&&!rm)d.startViewTransition(f);else f()});
/* click-me bubble and sunglasses */
var dpEl=d.getElementById("dp"),pop=d.getElementById("pop"),pt;
function shades(){var on=dpEl.classList.toggle("on");dpEl.setAttribute("aria-pressed",on);pop.textContent=on?"Deal with it 😎":"Click me!";pop.classList.remove("off");clearTimeout(pt);if(on)pt=setTimeout(function(){pop.classList.add("off")},2200)}
dpEl.addEventListener("click",shades);dpEl.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();shades()}});
/* toast, hire, resume */
var ts=d.getElementById("toast"),tt;function toast(m){ts.textContent=m;ts.classList.add("on");clearTimeout(tt);tt=setTimeout(function(){ts.classList.remove("on")},2600)}
d.querySelectorAll(".hire").forEach(function(a){a.addEventListener("click",function(){try{navigator.clipboard.writeText("alamashraf70@gmail.com")}catch(e){}toast("Opening a draft to Ashraf. No mail app? alamashraf70@gmail.com (copied)")})});
var PDF="__PDF__";
function blob(){var b=atob(PDF),u=new Uint8Array(b.length);for(var i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return new Blob([u],{type:"application/pdf"})}
function local(bl){var a=d.createElement("a");a.href=URL.createObjectURL(bl);a.download="Md_Ashraf_Alam_CV.pdf";d.body.appendChild(a);a.click();a.remove()}
async function dl(){var bl=blob(),k=null;try{k=window.claude&&claude.use?await claude.use("downloads"):null}catch(e){}
if(k){try{await k.save({filename:"Md_Ashraf_Alam_CV.pdf",data:bl});toast("Resume saved")}catch(e){if(e&&e.code!=="declined")toast("Download unavailable here. Open the page in a browser.")}}else{local(bl);toast("Resume downloading")}}
var dg=d.getElementById("rvw");
d.getElementById("pv").addEventListener("click",function(){dg.showModal()});
d.getElementById("cl").addEventListener("click",function(){dg.close()});
dg.addEventListener("click",function(e){if(e.target===dg)dg.close()});
d.getElementById("dl").addEventListener("click",dl);d.getElementById("dl2").addEventListener("click",dl);
/* the exit button that can never be clicked */
var ex=d.getElementById("exit"),slot=d.querySelector("#dock .slot"),moved=false,px=-999,py=-999,last=0,n=0,
jokes=["Too slow.","Nope.","Exit is under maintenance.","Have you considered hiring me instead?","The exit is a myth.","Fun fact: Hire me is right there.","Nice reflexes, still no."];
function home(){var r=slot.getBoundingClientRect();ex.style.left=r.left+"px";ex.style.top=r.top+"px"}
function flee(q){var w=ex.offsetWidth,h=ex.offsetHeight,dk=d.getElementById("dock").getBoundingClientRect(),bx=null,bd=-1;
for(var i=0;i<60;i++){var x=14+Math.random()*(innerWidth-w-28),y=70+Math.random()*(innerHeight-h-90),cx=x+w/2,cy=y+h/2,dist=Math.hypot(cx-px,cy-py),ov=x<dk.right+10&&x+w>dk.left-10&&y<dk.bottom+10&&y+h>dk.top-10;
if(!ov&&dist>bd){bd=dist;bx=[x,y]}if(!ov&&dist>260)break}
if(bx){ex.style.left=bx[0]+"px";ex.style.top=bx[1]+"px"}moved=true;back();
if(!q&&Date.now()-last>1400){last=Date.now();n++;toast(jokes[n%jokes.length]+" (escape attempts: "+n+")")}}
home();addEventListener("resize",function(){if(!moved)home();else{var r=ex.getBoundingClientRect();if(r.right>innerWidth||r.bottom>innerHeight)flee()}});
d.addEventListener("pointermove",function(e){px=e.clientX;py=e.clientY;var r=ex.getBoundingClientRect(),dx=px-(r.left+r.width/2),dy=py-(r.top+r.height/2);if(Math.hypot(dx,dy)<120)flee()});
["pointerenter","pointerdown","mouseover","focus"].forEach(function(t){ex.addEventListener(t,function(e){px=e.clientX||px;py=e.clientY||py;flee()})});
ex.addEventListener("touchstart",function(e){e.preventDefault();var t=e.touches[0];px=t.clientX;py=t.clientY;flee()},{passive:false});
ex.addEventListener("click",function(e){e.preventDefault();flee()});
var rt;function tryHome(){var r=slot.getBoundingClientRect();if(Math.hypot(px-(r.left+r.width/2),py-(r.top+r.height/2))>150){home();moved=false;return true}return false}
function back(){clearTimeout(rt);rt=setTimeout(function(){if(!tryHome())back()},800)}
addEventListener("scroll",function(){if(moved)tryHome()},{passive:true});
d.addEventListener("touchend",function(){px=-999;py=-999;back()});d.addEventListener("pointerleave",function(){px=-999;py=-999;back()});
/* game */
var bd=d.getElementById("board"),cells=[],sc_=0,tm=20,run=false,best=0,tick,spawn;
try{best=+localStorage.getItem("bugbest")||0}catch(e){}
d.getElementById("bs").textContent=best;
for(var i=0;i<9;i++){(function(){var b=d.createElement("button");b.className="cell";b.type="button";b.setAttribute("aria-label","Hole");b.innerHTML="<span></span>";b.addEventListener("click",function(){if(!run||!b.dataset.k)return;var bug=b.dataset.k==="b";sc_+=bug?1:-3;d.getElementById("sc").textContent=sc_;b.classList.remove("up");b.classList.add(bug?"hit":"bad");delete b.dataset.k;setTimeout(function(){b.classList.remove("hit","bad")},250)});bd.appendChild(b);cells.push(b)})()}
function pop(){var b=cells[Math.floor(Math.random()*9)];if(b.dataset.k)return;var bug=Math.random()<.82;b.dataset.k=bug?"b":"d";b.firstChild.textContent=bug?"🐛":"💾";b.classList.add("up");setTimeout(function(){b.classList.remove("up");delete b.dataset.k},750)}
function end(){run=false;clearInterval(tick);clearInterval(spawn);cells.forEach(function(c){c.classList.remove("up");delete c.dataset.k});
var m=sc_>=14?"Senior engineer energy. The bugs filed a complaint.":sc_>=8?"Solid shift. Ticket queue under control.":sc_>=1?"Not bad. The bugs are still in production.":"Zero bugs squashed. That’s a feature now.";
if(sc_>best){best=sc_;d.getElementById("bs").textContent=best;try{localStorage.setItem("bugbest",best)}catch(e){}m+=" New best!"}
d.getElementById("msg").textContent="Final score "+sc_+". "+m;d.getElementById("start").textContent="Another shift"}
d.getElementById("start").addEventListener("click",function(){if(run)return;run=true;sc_=0;tm=20;d.getElementById("sc").textContent=0;d.getElementById("tm").textContent=tm;d.getElementById("msg").textContent="Go go go!";
tick=setInterval(function(){tm--;d.getElementById("tm").textContent=tm;if(tm<=0)end()},1000);spawn=setInterval(pop,560)});
})();
</script>
</body>
</html>
"""

def build():
    pdf, pages = resume_assets(RESUME)
    html = (TEMPLATE.replace("__IMG__", photo_uri(PHOTO)).replace("__JOBS__", jobs_html())
            .replace("__SKILLS__", skills_html()).replace("__CERTS__", certs_html())
            .replace("__SHADES__", shades_svg()).replace("__MAIL__", MAIL).replace("__PDF__", pdf).replace("__PAGES__", pages))
    open(OUT, "w", encoding="utf-8").write(html)
    print(f"Wrote {OUT} ({len(html)//1024} KB)")

if __name__ == "__main__":
    build()
