# Seletor de idioma com bandeiras, comum à página inicial e às páginas de jogo.
# Para uma língua nova: acrescente o símbolo da bandeira em FLAGS e o nome em NAMES;
# a língua aparece no menu quando a página dela existir (dicionário L em gen.py).

# Bandeiras redondas: PT = Brasil|Portugal, EN = Reino Unido|EUA, ES = Espanha, FR = França, DE = Alemanha. Desenho simplificado, em SVG.
FLAGS = '''<svg class="g-sprite" width="0" height="0" aria-hidden="true" focusable="false"><defs>
<clipPath id="fc"><circle cx="20" cy="20" r="20"/></clipPath>
<clipPath id="fa"><polygon points="0,0 40,0 0,40"/></clipPath>
<clipPath id="fb"><polygon points="40,0 40,40 0,40"/></clipPath>
<symbol id="flag-pt" viewBox="0 0 40 40"><g clip-path="url(#fc)">
 <g clip-path="url(#fa)"><rect width="40" height="40" fill="#009739"/><polygon points="14,2 27,14 14,26 1,14" fill="#FEDD00"/><circle cx="14" cy="14" r="6.2" fill="#012169"/><path d="M8.2 12.6 q6 -1.6 11.6 1.4" stroke="#fff" stroke-width="1.1" fill="none"/></g>
 <g clip-path="url(#fb)"><rect width="40" height="40" fill="#DA291C"/><rect x="0" width="23" height="40" fill="#046A38"/><circle cx="23" cy="28" r="5.4" fill="none" stroke="#FFE900" stroke-width="1.6"/><rect x="21" y="25.6" width="4" height="5" rx="1" fill="#fff" stroke="#DA291C" stroke-width=".8"/></g>
 <line x1="40" y1="0" x2="0" y2="40" stroke="#fff" stroke-width="1.2" opacity=".85"/></g></symbol>
<symbol id="flag-en" viewBox="0 0 40 40"><g clip-path="url(#fc)">
 <g clip-path="url(#fa)"><rect width="40" height="40" fill="#012169"/><path d="M-8 -8 L36 36 M36 -8 L-8 36" stroke="#fff" stroke-width="7"/><path d="M-8 -8 L36 36 M36 -8 L-8 36" stroke="#C8102E" stroke-width="2.4"/><path d="M14 -8 V36 M-8 14 H36" stroke="#fff" stroke-width="9"/><path d="M14 -8 V36 M-8 14 H36" stroke="#C8102E" stroke-width="5"/></g>
 <g clip-path="url(#fb)"><rect width="40" height="40" fill="#fff"/><path d="M0 1.5 H40 M0 7.7 H40 M0 13.8 H40 M0 20 H40 M0 26.2 H40 M0 32.3 H40 M0 38.5 H40" stroke="#B22234" stroke-width="3.08"/><rect x="21" y="12" width="19" height="14" fill="#3C3B6E"/><g fill="#fff"><circle cx="30" cy="17" r=".9"/><circle cx="34" cy="17" r=".9"/><circle cx="38" cy="17" r=".9"/><circle cx="28" cy="20.5" r=".9"/><circle cx="32" cy="20.5" r=".9"/><circle cx="36" cy="20.5" r=".9"/><circle cx="26" cy="24" r=".9"/><circle cx="30" cy="24" r=".9"/><circle cx="34" cy="24" r=".9"/><circle cx="38" cy="24" r=".9"/></g></g>
 <line x1="40" y1="0" x2="0" y2="40" stroke="#fff" stroke-width="1.2" opacity=".85"/></g></symbol>
<symbol id="flag-es" viewBox="0 0 40 40"><g clip-path="url(#fc)"><rect width="40" height="40" fill="#AA151B"/><rect y="10" width="40" height="20" fill="#F1BF00"/><rect x="9" y="15.5" width="5" height="9" rx="1.2" fill="#AA151B" opacity=".75"/></g></symbol>
<symbol id="flag-fr" viewBox="0 0 40 40"><g clip-path="url(#fc)"><rect width="40" height="40" fill="#fff"/><rect width="13.4" height="40" fill="#002654"/><rect x="26.6" width="13.4" height="40" fill="#CE1126"/></g></symbol>
<symbol id="flag-de" viewBox="0 0 40 40"><g clip-path="url(#fc)"><rect width="40" height="40" fill="#FFCE00"/><rect width="40" height="13.4" fill="#000"/><rect y="13.4" width="40" height="13.3" fill="#DD0000"/></g></symbol>
</defs></svg>'''

NAMES = {"pt": "Português", "en": "English", "es": "Español", "fr": "Français", "de": "Deutsch"}

CARET = '<svg class="g-caret" viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1.5l5 5 5-5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'


def flag(code, cls="g-flag"):
    return f'<svg class="{cls}" viewBox="0 0 40 40" aria-hidden="true" focusable="false"><use href="#flag-{code}"/></svg>'


def menu(code, hrefs, html_lang, label, cls="g-lang"):
    """Menu <details> com bandeiras. hrefs: {língua: href}; html_lang: {língua: atributo lang}; cls: classe de estilo."""
    items = "".join(
        f'<li><a href="{hrefs[c]}" lang="{html_lang[c]}" hreflang="{html_lang[c]}"{" aria-current=\"page\"" if c == code else ""}>{flag(c)}<span>{NAMES[c]}</span></a></li>'
        for c in hrefs)
    return f'''<details class="{cls}">
    <summary aria-label="{label}: {NAMES[code]}">{flag(code)}<span>{code.upper()}</span>{CARET}</summary>
    <ul>{items}</ul>
  </details>'''
