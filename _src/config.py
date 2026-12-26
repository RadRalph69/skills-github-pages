"""
ZENTRALE EINSTELLUNGEN – hier zuerst anpassen, dann `python3 _src/build.py` ausführen.

Alles in eckigen Klammern [ ... ] ist ein Platzhalter und erscheint auf der Website
gelb markiert, bis er ersetzt ist.
"""

# Öffentliche Adresse der Website OHNE abschließenden Schrägstrich.
# Solange keine eigene Domain verbunden ist, ist das die GitHub-Pages-Adresse.
# Mit eigener Domain z. B.:  SITE_URL = "https://www.villabelvedere.xyz"
SITE_URL = "https://belvedere-oliveoil.com"

# Kontaktformular: statische Seiten (GitHub Pages) können keine E-Mails versenden.
# Das Formular wird an einen Formular-Dienst geschickt, z. B. Formspree
# (https://formspree.io → neues Formular anlegen → Endpoint hier eintragen).
FORM_ENDPOINT = "https://formspree.io/f/xbgoqpaj"
FORM_PROVIDER = {
    "name": "Formspree, Inc.",
    "privacy_url": "https://formspree.io/legal/privacy-policy",
    "country": "USA",
}

# Angaben für Impressum / Note legali / Datenschutz
LEGAL = {
    "company": "Azienda Agricola Villa Belvedere di Corliano",
    "owner": "Ralph Martin Striewski",
    "legal_form": "Impresa individuale",
    "street": "Via Statale Abetone 56A",
    "zip_city": "56017 San Giuliano Terme (PI)",
    "country": "Italia",
    "phone": "+39 331 125 9946",
    "email": "aziendavillabelvedere@pm.me",
    "pec": "aziendavillabelvedere@pec.it",
    "vat": "02528890508",
    "tax_code": "STRRPH58M25Z401Y",
    "rea": "REA PI-265308",
    "register": "Registro delle Imprese – CCIAA Toscana Nord-Ovest / Pisa",
    "content_responsible": "Ralph Martin Striewski",
    "bio_body": "Q Certificazioni S.r.l.",
    "bio_code": "IT-BIO-014",
    "bio_origin": "Agricoltura Italia",
    "authority_privacy": "Garante per la protezione dei dati personali, Piazza Venezia 11, 00187 Roma – www.garanteprivacy.it",
}

# Datum, an dem Impressum/Datenschutz zuletzt geprüft wurden
LEGAL_DATE = {"it": "dicembre 2026", "de": "Dezember 2026", "en": "December 2026"}

BRAND = "Villa Belvedere"

# Social-Media-Profile (Footer und strukturierte Daten)
SOCIAL = [
    ("Instagram", "https://www.instagram.com/vanilla.pearl/"),
    ("Nostr", "https://njump.me/npub1fqxlx89g2t3n9z0utsscf4ens2kat8fexqqfjf8n480cdk96r2usd5a2qg"),
]

# Reichweitenmessung ohne Cookies (GoatCounter). Code = Subdomain des GoatCounter-Kontos; leer = aus.
GOATCOUNTER = "belvedere-oliveoil"
