"""Hilfsfunktionen für die Inhaltsdateien (content_*.py)."""
import os
from functools import lru_cache
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "assets", "img")


@lru_cache(None)
def variants(name):
    """Liefert [(breite, höhe, datei)] der vorhandenen WebP-Varianten eines Bildes."""
    from PIL import Image
    out = []
    for f in sorted(os.listdir(IMG)):
        if f.startswith(name + "-") and f.endswith(".webp"):
            w = f[len(name) + 1:-5]
            if w.isdigit():
                with Image.open(os.path.join(IMG, f)) as im:
                    out.append((im.width, im.height, f))
    out.sort()
    if not out:
        raise FileNotFoundError(f"Bild {name} fehlt – erst images.py/rasterize.js/optimize.py ausführen")
    return out


def fallback_jpg(name):
    for f in os.listdir(IMG):
        if f.startswith(name + "-") and f.endswith(".jpg"):
            return f
    return variants(name)[-1][2]


def img(name, alt, sizes="100vw", eager=False, cls=""):
    v = variants(name)
    w, h, _ = v[-1]
    srcset = ", ".join(f"{{{{BASE}}}}assets/img/{f} {vw}w" for vw, _, f in v)
    attrs = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{{{{BASE}}}}assets/img/{fallback_jpg(name)}" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{escape(alt)}" {attrs}>')


def fig(name, alt, caption=None, cls="", sizes="(min-width: 960px) 50vw, 100vw"):
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    c = f' class="{cls}"' if cls else ""
    return f"<figure{c}>{img(name, alt, sizes)}{cap}</figure>"


def ph(text):
    """Markiert einen Platzhalter, der später ersetzt werden muss (gelb hinterlegt)."""
    return f'<span class="ph" title="Platzhalter">[{text}]</span>'


def link(key, text, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{{{{link:{key}}}}}">{text}</a>'


# --------------------------------------------------------------------------- #
# Layout-Bausteine (gemeinsam für alle Sprachen)
# --------------------------------------------------------------------------- #
def section(inner, cls="", sid=None, label=None):
    i = f' id="{sid}"' if sid else ""
    a = f' aria-labelledby="{label}"' if label else ""
    return f'<section class="section {cls}"{i}{a}><div class="wrap">{inner}</div></section>'


# Bilder, die neben Text nie beschnitten werden dürfen (historische Fotos, Gemälde)
NOCROP = ("corliano-frantoio-1901", "venilia-corliano", "venilia-nettuno")


def split(text, figure, rev=False):
    cls = "split" + (" split--rev" if rev else "") + (" split--whole" if any(n + "-" in figure for n in NOCROP) else "")
    return f'<div class="{cls}"><div class="prose">{text}</div>{figure}</div>'


def h2(text, hid=None, kicker=None):
    k = f'<p class="kicker">{kicker}</p>' if kicker else ""
    i = f' id="{hid}"' if hid else ""
    return f"{k}<h2{i}>{text}</h2>"


def cards(items, more):
    """items: [(page_key, image, alt, title, text[, hinweis_auf_dem_bild])]"""
    out = []
    for it in items:
        key, im, alt, title, text = it[:5]
        badge = f'<span class="card-badge">{it[5]}</span>' if len(it) > 5 and it[5] else ""
        out.append(
            f'<article class="card"><div class="card-img">{img(im, alt, "(min-width: 960px) 33vw, 100vw")}{badge}</div>'
            f'<div class="card-body"><h3><a class="card-link" href="{{{{link:{key}}}}}">{title}</a></h3>'
            f'<p>{text}</p><p class="more" aria-hidden="true">{more}</p></div></article>')
    return f'<div class="cards">{"".join(out)}</div>'


def portraits(items):
    """items: [(image, alt, name, role, quote)]"""
    out = []
    for im, alt, name, role, quote in items:
        out.append(
            f'<figure class="portrait">{img(im, alt, "(min-width: 960px) 25vw, 50vw")}'
            f'<figcaption><strong>{name}</strong><span>{role}</span>'
            f'<blockquote><p>{quote}</p></blockquote></figcaption></figure>')
    return f'<div class="portraits">{"".join(out)}</div>'


def facts(items):
    return '<dl class="facts">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in items) + "</dl>"


def timeline(items):
    """items: [(jahr, titel, text)]"""
    return '<ol class="timeline">' + "".join(
        f'<li><p class="tl-year">{y}</p><h3>{t}</h3><p>{x}</p></li>' for y, t, x in items) + "</ol>"


def band(image, alt, quote, cite):
    return (f'<section class="band">{img(image, alt, "100vw", cls="band-img")}<div class="band-shade" aria-hidden="true"></div>'
            f'<div class="wrap band-text"><blockquote><p>{quote}</p><footer>{cite}</footer></blockquote></div></section>')


def table(caption, head, rows, note=None):
    th = "".join(f'<th scope="col">{h}</th>' for h in head)
    tr = "".join("<tr>" + f'<th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
    n = f'<p class="table-note">{note}</p>' if note else ""
    return f'<div class="table-wrap"><table class="data"><caption>{caption}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>{n}'


def note(text, cls="note"):
    return f'<aside class="{cls}">{text}</aside>'


def calendar(items):
    """items: [(monat, titel, text)] oder [(monat, titel, text, bild, alt)] – mit Bild erscheint oben ein Foto."""
    out = []
    for it in items:
        m, t, x = it[:3]
        pic = ""
        if len(it) == 5 and it[3]:
            pic = f'<div class="cal-img">{img(it[3], it[4], "(min-width: 1000px) 33vw, (min-width: 700px) 50vw, 100vw")}</div>'
        cls = ' class="has-img"' if pic else ""
        out.append(f'<li{cls}>{pic}<p class="cal-m">{m}</p><h3>{t}</h3><p>{x}</p></li>')
    return '<ol class="calendar">' + "".join(out) + "</ol>"


def btn(key, text, cls="btn"):
    return f'<a class="{cls}" href="{{{{link:{key}}}}}">{text}</a>'


def cta(text, tema, track, cls="btn"):
    """Einladung zum Kontakt (kein Kaufaufruf): öffnet das Kontaktformular mit vorgewähltem Thema.
    tema: olio | nuovo | storia | visita | stampa | altro; track = anonymer Klickname für GoatCounter."""
    return (f'<a class="{cls}" href="{{{{link:contatti}}}}?tema={tema}#scrivici" '
            f'data-goatcounter-click="cta-{track}">{text}</a>')


def cta_hint(text, link_text, tema, track):
    return f'<p class="cta-hint">{text} {cta(link_text, tema, track, "cta-link")}</p>'


def cta_band(title, hid, text, button):
    return section('<div class="cta-box">' + h2(title, hid) + f"<p>{text}</p>" + button + "</div>",
                   "section--cream", label=hid)


def contact_form(F, lang):
    from config import FORM_ENDPOINT
    keys = ["olio", "nuovo", "storia", "visita", "stampa", "altro"]
    opts = "".join(f'<option data-k="{k}">{t}</option>' for k, t in zip(keys, F["topics"]))
    privacy = F["privacy"].replace("{link}", f'<a href="{{{{link:privacy}}}}">{F["privacy_link"]}</a>')
    return f"""<form class="form" action="{FORM_ENDPOINT}" method="POST" data-js-form
      data-ok="{F['ok']}" data-err="{F['err']}" data-sending="{F['sending']}">
  <p class="form-req"><span aria-hidden="true">*</span> {F['required']}</p>
  <div class="field"><label for="f-name">{F['name']} <span aria-hidden="true">*</span></label>
    <input id="f-name" name="name" type="text" autocomplete="name" required maxlength="120"></div>
  <div class="field"><label for="f-email">{F['email']} <span aria-hidden="true">*</span></label>
    <input id="f-email" name="email" type="email" autocomplete="email" required maxlength="200"></div>
  <div class="field"><label for="f-topic">{F['topic']}</label>
    <select id="f-topic" name="topic">{opts}</select></div>
  <div class="field"><label for="f-msg">{F['message']} <span aria-hidden="true" data-msg-star>*</span></label>
    <textarea id="f-msg" name="message" rows="7" required maxlength="5000"></textarea></div>
  <div class="hp" aria-hidden="true"><label for="f-hp">{F['hp']}</label>
    <input id="f-hp" name="_gotcha" type="text" tabindex="-1" autocomplete="off"></div>
  <input type="hidden" name="_language" value="{lang}">
  <div class="field field--check" data-news><input id="f-news" name="new_oil_consent" type="checkbox" value="yes">
    <label for="f-news">{F['news']} <span aria-hidden="true" data-news-star hidden>*</span></label></div>
  <div class="field field--check"><input id="f-privacy" name="privacy_consent" type="checkbox" value="yes" required>
    <label for="f-privacy">{privacy} <span aria-hidden="true">*</span></label></div>
  <button class="btn" type="submit">{F['send']}</button>
  <p class="form-status" role="status" aria-live="polite"></p>
</form>"""


# Bildnachweise für fremde Fotos (Lizenzpflicht: Urheber, Lizenz, Quelle)
CREDITS = {
    "corliano-frantoio-1901": ("Armani", "Public domain", None,
                               "https://commons.wikimedia.org/wiki/File:BorgoCorlianoFrantoio.jpg"),
    "corliano-facciata": ("Michela Simoncini", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0/",
                          "https://commons.wikimedia.org/wiki/File:Villa_di_Corliano_-_Facciata.jpg"),
    "corliano-mappa-tenuta": ("Agoseta (it.wikipedia)", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/",
                              "https://commons.wikimedia.org/wiki/File:Tenuta.Corliano.jpg"),
    "ulivo-olive-mature-2026": ("Gunnar Striewski", None, None, None),
    "raccolta-2026-reti": ("Gunnar Striewski", None, None, None),
    "raccolta-2026-albero": ("Gunnar Striewski", None, None, None),
    "tramonto-olive-silhouette": ("Gunnar Striewski", None, None, None),
    "raccolta-2026-pendio": ("Gunnar Striewski", None, None, None),
    "sera-cipressi-pianura": ("Gunnar Striewski", None, None, None),
    "notte-pisa-oliveto": ("Gunnar Striewski", None, None, None),
    "crepuscolo-cipressi": ("Gunnar Striewski", None, None, None),
    "lanterna-belvedere": ("Gunnar Striewski", None, None, None),
    "pisa-durante-raccolta": ("Gunnar Striewski", None, None, None),
    "olive-controluce-sera": ("Gunnar Striewski", None, None, None),
    "olive-mature-rami": ("Gunnar Striewski", None, None, None),
    "corliano-mappa-parco": ("Anonymous", "Public domain", None,
                             "https://commons.wikimedia.org/wiki/File:Parco.Corliano.jpg"),
}


def credit(name):
    who, lic, lic_url, src = CREDITS[name]
    if src is None:  # eigene Fotos / Fotos mit Erlaubnis des Fotografen
        return f'<small class="credit">© {who}</small>'
    l = f'<a href="{lic_url}" rel="noopener license">{lic}</a>' if lic_url else lic
    return (f'<small class="credit">{who} · {l} · '
            f'<a href="{src}" rel="noopener">Wikimedia Commons</a></small>')


def credits_list(lang="it"):
    titles = {
        "it": {"corliano-frantoio-1901": "Frantoio di Corliano, 1901", "corliano-facciata": "Villa di Corliano, facciata",
               "corliano-mappa-tenuta": "Mappa storica della tenuta di Corliano", "corliano-mappa-parco": "Pianta storica del parco di Corliano"},
        "de": {"corliano-frantoio-1901": "Ölmühle von Corliano, 1901", "corliano-facciata": "Villa di Corliano, Fassade",
               "corliano-mappa-tenuta": "Historische Karte des Guts Corliano", "corliano-mappa-parco": "Historischer Plan des Parks von Corliano"},
        "en": {"corliano-frantoio-1901": "Corliano olive mill, 1901", "corliano-facciata": "Villa di Corliano, façade",
               "corliano-mappa-tenuta": "Historic map of the Corliano estate", "corliano-mappa-parco": "Historic plan of the Corliano park"},
    }[lang]
    gunnar = {"it": "Fotografie della raccolta 2026 e immagini d’atmosfera", "de": "Fotos der Ernte 2026 und Stimmungsbilder",
              "en": "Photos of the 2026 harvest and atmospheric images"}[lang]
    rows = [f"<li>{titles.get(n, n)}: {credit(n)}</li>" for n, c in CREDITS.items() if c[3] is not None]
    rows.append(f'<li>{gunnar}: <small class="credit">© Gunnar Striewski</small></li>')
    vedute = {"it": "Vedute storiche della Villa di Corliano (1592 e 1755): per gentile concessione del Conte Agostino Agostini Venerosi della Seta di Corliano",
              "de": "Historische Ansichten der Villa di Corliano (1592 und 1755): mit freundlicher Genehmigung des Conte Agostino Agostini Venerosi della Seta di Corliano",
              "en": "Historic views of Villa di Corliano (1592 and 1755): by kind permission of Conte Agostino Agostini Venerosi della Seta di Corliano"}[lang]
    rows.append(f"<li>{vedute}</li>")
    ki = {"it": "Ricostruzioni dei mezzadri in stile fotografia d’epoca: immagini generate con intelligenza artificiale (CellCog), non fotografie storiche",
          "de": "Darstellungen der Mezzadri im Stil alter Fotografien: mit künstlicher Intelligenz erzeugt (CellCog), keine historischen Aufnahmen",
          "en": "Depictions of the mezzadri in the style of old photographs: generated with artificial intelligence (CellCog), not historical photographs"}[lang]
    rows.append(f"<li>{ki}</li>")
    return "<ul>" + "".join(rows) + "</ul>"


def photo(name, alt, caption):
    return fig(name, alt, f"{caption}<br>{credit(name)}")


def maps(items, open_label):
    """Kleine Bildreihe historischer Karten; Klick öffnet die große Version. items: [(name, alt, caption)]"""
    out = []
    for it in items:
        name, alt, caption = it[:3]
        cr = f'<small class="credit">{it[3]}</small>' if len(it) > 3 else credit(name)
        big = variants(name)[-1][2]
        out.append(f'<figure><a href="{{{{BASE}}}}assets/img/{big}" title="{open_label}">'
                   f'{img(name, alt, "(min-width: 760px) 33vw, 100vw")}</a>'
                   f'<figcaption>{caption}<br>{cr}</figcaption></figure>')
    return f'<div class="maps">{"".join(out)}</div>'


def gallery(items, open_label, credit_text, cls="", more=None):
    """Quadratische Bildergalerie (Stimmungsbilder); Klick öffnet die große Version. items: [(name, alt, caption)]
    more: Beschriftung eines Knopfs; dann sind zunächst nur 6 Bilder sichtbar (ohne JavaScript alle)."""
    out = []
    for name, alt, caption in items:
        big = variants(name)[-1][2]
        out.append(f'<figure><a href="{{{{BASE}}}}assets/img/{big}" title="{open_label}">'
                   f'{img(name, alt, "(min-width: 960px) 33vw, 50vw")}</a><figcaption>{caption}</figcaption></figure>')
    c = f" {cls}" if cls else ""
    fine = f'<p class="fineprint">{credit_text}</p>' if credit_text else ""
    m = f' data-more="{escape(more)}"' if more else ""
    return f'<div class="gallery{c}"{m}>{"".join(out)}</div>{fine}'


def testimonials(items):
    """Bewertungen als Karten: farbiger Streifen oben, Zitat, darunter die Unterschrift
    „Name, Funktion“ (optional mit kleinem rundem Foto).
    items: [(zitat_html, name, rolle_html, hinweis_oder_None, foto_oder_None[, foto_alt])]"""
    out = []
    for i, it in enumerate(items):
        quote, name, role, hint = it[:4]
        photo = it[4] if len(it) > 4 else None
        alt = it[5] if len(it) > 5 else name
        av = ""
        if photo:
            w, h, f = variants(photo)[0]
            av = (f'<img class="t-avatar" src="{{{{BASE}}}}assets/img/{f}" width="{w}" height="{h}" '
                  f'alt="{escape(alt)}" loading="lazy" decoding="async">')
        note = f'<span class="t-note">{hint}</span>' if hint else ""
        out.append(f'<figure class="testimonial t-{i % 4}"><blockquote>{quote}</blockquote>'
                   f' <figcaption class="t-foot">{av}<span class="t-sign">— <strong>{name}</strong>, '
                   f'<span class="t-role">{role}</span>{note}</span></figcaption></figure>')
    cls = "testimonials testimonials--single" if len(items) == 1 else "testimonials"
    return f'<div class="{cls}">{"".join(out)}</div>'


def ki_row(title, intro, items, label, open_label):
    """Reihe KI-erzeugter Bilder mit Transparenzhinweis (EU-KI-Verordnung Art. 50).
    items: [(name, alt, caption)]"""
    out = []
    for name, alt, caption in items:
        big = variants(name)[-1][2]
        out.append(f'<figure><a href="{{{{BASE}}}}assets/img/{big}" title="{open_label}">'
                   f'{img(name, alt, "(min-width: 760px) 33vw, 100vw")}</a>'
                   f'<figcaption>{caption}<br><small class="credit ki-label">{label}</small></figcaption></figure>')
    return (f'<div class="ki-block"><h3>{title}</h3><p class="section-intro">{intro}</p>'
            f'<div class="maps ki-row">{"".join(out)}</div></div>')
