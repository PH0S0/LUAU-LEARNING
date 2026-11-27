#!/usr/bin/env python3
"""Gera as páginas de site/ a partir de content/ (textos) + modelos abaixo.
Uso: python3 tools/build.py   (nenhuma dependência além do Python 3)
Navbar e rodapé são definidos UMA vez aqui; para mudar um link, edite NAV."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
C, S = R / "content", R / "site"
M = json.loads((C / "meta.json").read_text(encoding="utf-8"))
rd = lambda n: (C / n).read_text(encoding="utf-8")
SITE = "LUA-LEARN"

NAV = [("historia.html", "História"), ("index.html#tutoriais", "Tutoriais"),
       ("calendario.html", "Calendário"), ("referencias.html", "Referências")]
ICON_MOON = '<svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>'
ICON_SUN = '<svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
ICON_MENU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'
ICON_DOWN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
FLAG = ('<svg class="flag" viewBox="0 0 600 400" aria-hidden="true"><polygon class="m" points="0,0 590,0 295,195"/>'
        '<polygon class="g" points="295,195 590,0 590,390"/><polygon class="m" points="295,195 590,390 20,390"/></svg>')
THEME_BOOT = ("(function(){try{var t=localStorage.getItem('theme');if(!t)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';"
              "document.documentElement.dataset.theme=t}catch(e){document.documentElement.dataset.theme='light'}})()")
FONTS = ("https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700"
         "&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap")

def bar(cur):
    links = "".join(f'<a href="{h}"' + (' aria-current="page"' if h == cur else "") + f">{t}</a>" for h, t in NAV)
    return f'''<header class="bar">
  <a class="logo" href="index.html" aria-label="{SITE} — início"><img src="img/logo.jpg" alt="Logo LUAU" width="162" height="46"></a>
  <nav id="nav" aria-label="Principal">{links}</nav>
  <div class="tools">
    <a class="btn-projetos" href="https://github.com/PH0S0/LUAU-LEARNING" target="_blank" rel="noopener noreferrer">Projetos</a>
    <button class="icon-btn theme" type="button" aria-label="Alternar tema claro e escuro" aria-pressed="false">{ICON_MOON}{ICON_SUN}</button>
    <button class="icon-btn menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav">{ICON_MENU}</button>
  </div>
</header>'''

def footer():
    nomes = "<br>\n      ".join(M["footer"])
    return f'''<footer class="site-footer"><div class="wrap">
  <p>{nomes}</p>
  <div class="culto"><img src="img/culto-logo.png" alt="Logo Culto à Ciência" width="64" height="64"><span>Culto à Ciência</span></div>
</div></footer>'''

def page(fname, title, cur, body, desc):
    html = f'''<!DOCTYPE html>
<html lang="pt-BR" data-theme="light">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" type="image/png" href="img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="css/style.css">
<script>{THEME_BOOT}</script>
</head>
<body>
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
{bar(cur)}
{body}
{footer()}
<script src="js/main.js" defer></script>
</body>
</html>
'''
    (S / fname).write_text(html, encoding="utf-8")

def inner(h1, content, cls=""):
    return f'''<main id="conteudo" class="page"><div class="wrap">
<div class="page-head"><h1>{h1}</h1></div>
{content}
</div></main>'''

TAG = M["tagline"]
D = "Material de estudo sobre Lua e Luau: história, tutoriais e referências."

# Home
(c1, t1), (c2, t2) = [(a, b) for a, b in M["home"]]
home = f'''<main id="conteudo">
<section class="hero" aria-label="Apresentação">
  <div class="bg light"></div><div class="bg dark"></div>
  <h1>{TAG}</h1>
  {FLAG}
  <a class="cue" href="#intro" aria-label="Rolar para o conteúdo">{ICON_DOWN}</a>
</section>
<div class="curtain">
  <section id="intro" class="wrap intro">
    <article><h2>{c1}</h2><p>{t1}</p></article>
    <article><h2>{c2}</h2><p>{t2}</p></article>
  </section>
  <section id="tutoriais" class="tutoriais"><div class="wrap">
    <h2>Tutoriais</h2>
    <div class="cards">
      <a class="card esq" href="tutorial-lua.html"><span class="tri" aria-hidden="true"></span><h3>Linguagem Lua</h3><p>{M["tutlua"]}</p></a>
      <a class="card dir" href="tutorial-mundos.html"><span class="tri" aria-hidden="true"></span><h3>Modelando mundos</h3><p>{M["tutrsz"]}</p></a>
    </div>
  </div></section>
</div>
</main>'''
page("index.html", SITE, "index.html", home, D)

page("historia.html", f"{SITE} — História", "historia.html",
     inner(M["historia"], f'<div class="historia-cols">\n{rd("historia.html")}</div>'), D)
page("tutorial-lua.html", f"{SITE} — Linguagem Lua", "index.html#tutoriais",
     inner(M["tutlua"], f'<div class="leitura">\n{rd("tutlua.html")}</div>'), D)
page("tutorial-mundos.html", f"{SITE} — Modelando mundos", "index.html#tutoriais",
     inner(M["tutrsz"], f'<div class="leitura">\n{rd("tutrsz.html")}</div>'), D)

cal = f'''<div class="trello-head"><h2>{M["cal_h2"]}</h2>
<a class="btn" href="https://trello.com/b/RNNc2057/tcc" target="_blank" rel="noopener noreferrer">{M["cal_btn"]}</a></div>
<div class="trello-frame"><iframe src="https://trello.com/b/RNNc2057.html" title="{M["cal_h2"]}" loading="lazy"></iframe></div>'''
page("calendario.html", f"{SITE} — Calendário", "calendario.html", inner("Calendário", cal), D)

page("referencias.html", f"{SITE} — Referências", "referencias.html",
     inner("Referências", f'<ul class="refs">\n{rd("referencias.html")}</ul>'), D)
print("ok:", ", ".join(sorted(p.name for p in S.glob("*.html"))))
