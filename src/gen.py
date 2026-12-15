# Gera a página "em breve" do Manual do Pânico em PT (/), EN (/en/) e ES (/es/) dentro de public/.
# Uso: python3 src/gen.py
# Textos em T; canais em CANAIS. Mudou CSS ou JS? Aumente V.
import os, html
from langmenu import FLAGS, menu

V = "3"
SITE = "https://manualdopanico.com"
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")
LANGS = {"pt": {"path": "", "html": "pt-BR"}, "en": {"path": "en/", "html": "en"}, "es": {"path": "es/", "html": "es"}}

CANAIS = [
    {"lang": "pt", "nome": "Manual do Pânico", "url": "https://www.youtube.com/@ManualdoP%C3%A2nico"},
    {"lang": "en", "nome": "The Panic Manual", "url": "https://www.youtube.com/@ThePanicManual"},
    {"lang": "es", "nome": "Manual del Pánico", "url": "https://www.youtube.com/@ManualdelP%C3%A1nico"},
]

T = {
    "pt": {"title": "Manual do Pânico · Em breve", "badge": "Em breve",
           "lead": "Explicamos o fim do mundo com a calma de quem lê o manual do micro-ondas.",
           "sub": "Preparação para emergências e catástrofes, sem gritaria. O site está a caminho. Enquanto isso, o canal já está no YouTube.",
           "cta": "Ver o canal no YouTube", "outros": "Também em", "fecho": "...e é isso. Prepara aí.",
           "aviso": "Conteúdo informativo. Numa emergência real, siga as orientações das autoridades locais.",
           "lang": "Idioma", "langname": {"pt": "Português", "en": "Inglês", "es": "Espanhol"}},
    "en": {"title": "The Panic Manual · Coming soon", "badge": "Coming soon",
           "lead": "We explain the end of the world with the calm of someone reading a microwave manual.",
           "sub": "Emergency and disaster preparedness, without the shouting. The website is on its way. In the meantime, the channel is already on YouTube.",
           "cta": "Watch on YouTube", "outros": "Also in", "fecho": "...and that's it. Get ready.",
           "aviso": "Informational content. In a real emergency, follow the guidance of your local authorities.",
           "lang": "Language", "langname": {"pt": "Portuguese", "en": "English", "es": "Spanish"}},
    "es": {"title": "Manual del Pánico · Próximamente", "badge": "Próximamente",
           "lead": "Explicamos el fin del mundo con la calma de quien lee el manual del microondas.",
           "sub": "Preparación para emergencias y catástrofes, sin gritos. El sitio está en camino. Mientras tanto, el canal ya está en YouTube.",
           "cta": "Ver el canal en YouTube", "outros": "También en", "fecho": "...y eso es todo. Prepárate.",
           "aviso": "Contenido informativo. En una emergencia real, sigue las indicaciones de las autoridades locales.",
           "lang": "Idioma", "langname": {"pt": "Portugués", "en": "Inglés", "es": "Español"}},
}

e = html.escape

# Logo do cabeçalho por idioma (mesmo bonequinho, nome traduzido).
LOGO = {"pt": ("mdp-logo-branco.webp", 454), "en": ("mdp-logo-branco-en.webp", 439), "es": ("mdp-logo-branco-es.webp", 518)}
YT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12 31 31 0 0 0 1 16.8a3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.7 15.1V8.9l5.8 3.1z" fill="currentColor"/></svg>'


def page(c):
    t = T[c]
    hrefs = {k: "/" + LANGS[k]["path"] for k in LANGS}
    meu = next(x for x in CANAIS if x["lang"] == c)
    outros = "".join(f'<li><a href="{x["url"]}" rel="noopener" target="_blank" lang="{LANGS[x["lang"]]["html"]}">{e(x["nome"])} <span>· {e(t["langname"][x["lang"]])}</span></a></li>'
                     for x in CANAIS if x["lang"] != c)
    alts = "\n".join(f'  <link rel="alternate" hreflang="{LANGS[k]["html"]}" href="{SITE}/{LANGS[k]["path"]}">' for k in LANGS)
    return f'''<!doctype html>
<html lang="{LANGS[c]["html"]}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(t["title"])}</title>
  <meta name="description" content="{e(t["lead"])}">
  <link rel="canonical" href="{SITE}/{LANGS[c]["path"]}">
{alts}
  <link rel="alternate" hreflang="x-default" href="{SITE}/">
  <link rel="icon" href="/favicon.png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <meta name="theme-color" content="#0F1114">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{e(t["title"])}">
  <meta property="og:description" content="{e(t["lead"])}">
  <meta property="og:image" content="{SITE}/assets/og-mdp.jpg">
  <link rel="stylesheet" href="/assets/style.css?v={V}">
</head>
<body>
  {FLAGS}
  <header class="top">
    <a href="{hrefs[c]}" class="logo"><img src="/assets/{LOGO[c][0]}" alt="{e(meu["nome"])}" width="{LOGO[c][1]}" height="160"></a>
    {menu(c, hrefs, {k: LANGS[k]["html"] for k in LANGS}, t["lang"], cls="lsel")}
  </header>
  <main class="hero">
    <div class="copy">
      <p class="badge"><span class="dot"></span>{e(t["badge"])}</p>
      <h1>{e(t["lead"])}</h1>
      <p class="sub">{e(t["sub"])}</p>
      <a class="btn" href="{meu["url"]}" rel="noopener" target="_blank">{YT}<span>{e(t["cta"])}</span></a>
      <div class="others"><p>{e(t["outros"])}</p><ul>{outros}</ul></div>
    </div>
    <img class="fig" src="/assets/mdp-figura.webp" alt="" width="248" height="640">
  </main>
  <footer class="foot">
    <p class="fecho">{e(t["fecho"])}</p>
    <p>{e(t["aviso"])}</p>
    <p>© 2026 {e(meu["nome"])}</p>
  </footer>
  <script src="/assets/site.js?v={V}"></script>
</body>
</html>
'''


for c in LANGS:
    d = os.path.join(ROOT, LANGS[c]["path"])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(c))

open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(page("pt").replace(T["pt"]["badge"], "404 · Página não encontrada", 1))
urls = "".join(f"<url><loc>{SITE}/{LANGS[c]['path']}</loc></url>" for c in LANGS)
open(os.path.join(ROOT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
print("ok:", ", ".join("/" + LANGS[c]["path"] for c in LANGS))
