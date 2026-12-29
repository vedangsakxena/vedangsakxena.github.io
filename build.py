"""Builds the site's HTML pages from src/*.html.

Each source file starts with two lines:
  <!-- title: Page title -->
  <!-- desc: Meta description -->
followed by the page body. The shared head, navigation and footer are added here.
Run: python3 build.py
"""
import pathlib, re

SITE = "https://vedangsakxena.com"
ROOT = pathlib.Path(__file__).parent

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="A multi-page personal portfolio website for an embedded software engineer, with home, experience timeline, filterable projects, a case study, about and contact pages. Dark navy design with color-coded tags for firmware, drivers, on-device AI, IoT and research, plus a light theme toggle.">
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{site}/assets/img/vedang.jpg">
<meta property="og:url" content="{site}/{page}">
<link rel="canonical" href="{site}/{page}">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='8' fill='%2334d399'/><text x='16' y='21' font-family='monospace' font-size='14' font-weight='700' fill='%2304241a' text-anchor='middle'>VS</text></svg>">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
<script>document.documentElement.classList.add('js');(function(){{var t=null;try{{t=localStorage.getItem('theme')}}catch(e){{}}if(!t&&window.matchMedia&&matchMedia('(prefers-color-scheme: light)').matches)t='light';if(t)document.documentElement.dataset.theme=t}})()</script>
</head>
<body>
<nav class="nav"><div class="wrap">
<a class="brand" href="index.html">Embedded Software Engineer</a>
<div style="display:flex;gap:8px;align-items:center">
<div class="links" id="links">
<a href="index.html">Home</a><a href="experience.html">Journey</a><a href="projects.html">Projects</a><a href="about.html">About</a><a href="contact.html">Contact</a>
</div>
<button class="icon-btn" id="theme" aria-label="Switch light or dark theme">☀</button>
<button class="icon-btn menu" id="menu" aria-label="Open menu">☰</button>
</div></div></nav>
"""

FOOT = """
<footer><div class="wrap">
<span>© <span id="y"></span> · Designed and built by Vedang Sakxena</span>
<span><a href="mailto:vedang.sakxena.work@gmail.com">Email</a> · <a href="https://linkedin.com/in/vedangsakxena05" target="_blank" rel="noopener">LinkedIn</a> · <a href="https://github.com/vedangsakxena" target="_blank" rel="noopener">GitHub</a> · <a href="Vedang_Sakxena_Resume.pdf" target="_blank" rel="noopener">Resume</a></span>
</div></footer>
<script src="assets/main.js"></script>
</body>
</html>
"""

for src in sorted((ROOT / "src").glob("*.html")):
    text = src.read_text()
    title = re.search(r"<!-- title: (.*?) -->", text).group(1)
    desc = re.search(r"<!-- desc: (.*?) -->", text).group(1)
    body = re.sub(r"<!-- (title|desc): .*? -->\n?", "", text)
    page = "" if src.name == "index.html" else src.name
    head = HEAD.format(title=title, desc=desc, site=SITE, page=page)
    if src.name == "404.html":
        head = head.replace("<head>\n", "<head>\n<base href=\"/\">\n", 1)
    out = head + body + FOOT
    (ROOT / src.name).write_text(out)
    print("built", src.name)

pages = [p.name for p in sorted((ROOT / "src").glob("*.html")) if p.name != "404.html"]
urls = "".join(f"<url><loc>{SITE}/{'' if n == 'index.html' else n}</loc></url>" for n in pages)
(ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
print("built sitemap.xml, robots.txt")
