"""Testi in italiano (lingua principale). Tutti i testi sono bozze da rivedere."""
from config import LEGAL as L, LEGAL_DATE, FORM_ENDPOINT, FORM_PROVIDER as FP
from lib import (cta, cta_hint, cta_band, ki_row, testimonials, gallery, maps, photo, credits_list, fig, ph, link, section, split, h2, cards, portraits, facts, timeline, band,
                 table, note, calendar, btn, contact_form)

UI = {
    "float_cta": 'Scrivici',
    "skip": "Vai al contenuto",
    "menu": "Menu",
    "nav_label": "Navigazione principale",
    "lang_label": "Lingua",
    "breadcrumb": "Percorso",
    "nav": {"home": "Home", "conte": "L’Olio del Conte", "energia": "Olio, Energia della Vita",
            "olivicoltori": "Gli Olivicoltori", "contatti": "Contatti", "legal": "Note legali (Impressum)",
            "privacy": "Privacy", "sitemap": "Mappa del sito"},
    "footer_claim": "Olio extravergine d’oliva biologico dagli oliveti del Monte Pisano, dove i mezzadri cominciarono a piantare gli olivi intorno al 1735. Dalla raccolta alla bottiglia, tutto nel nostro podere.",
    "vat": "P. IVA",
    "footer_nav": "Pagine",
    "footer_legal": "Informazioni legali",
    "info_only": "Questo sito ha esclusivamente scopo informativo. Tramite questo sito non si vendono prodotti "
                 "e non si concludono contratti.",
    "og_alt": "Oliveto di Villa Belvedere sul Monte Pisano al tramonto",
    "nf_title": "Pagina non trovata",
    "nf_text": "La pagina che cerchi non esiste o è stata spostata.",
    "nf_link": "Torna alla home",
}

MORE = "Scopri di più"

# --------------------------------------------------------------------------- #
# Kasten „Warum die harte Arbeit?“: steht auf der Startseite (erster Abschnitt unter dem Titelbild) und auf „Die Ölbauern“
VALORI = split(
        h2('Perché tanta fatica?', "valori", "Il nostro perché")
        + '<div class="values"><div class="value"><h3>Gli olivi hanno bisogno di cure</h3><p>Un oliveto dà frutti solo se qualcuno lo cura anno dopo anno. Senza le persone, rovi ed edera ricoprono i tronchi nodosi. Noi li liberiamo, e gli alberi ci ringraziano: nel 2026 con il nostro primo raccolto. Una simbiosi che rende felici.</p></div><div class="value"><h3>Gli alberi lottano per ogni frutto</h3><p>Le loro radici sono scese per metri nel terreno sassoso della collina. Lo senti nel gusto: fruttato, con note di agrumi, erba appena tagliata e carciofo, e una piccantezza da leggera a media. Perché resti così, curiamo ogni dettaglio. Ascoltiamo la natura ed esperti di lunga esperienza.</p></div><div class="value"><h3>Accompagniamo gli alberi per un tratto di strada</h3><p>I nostri olivi hanno una lunga storia. Non conosciamo i contadini che li hanno piantati e raccolti con tanta fatica. Onoriamo il loro lavoro facendo dai loro alberi il miglior olio possibile.</p></div></div>',
        fig("ralph-christina-olivo", "Ralph e Christina Striewski in piedi sotto un vecchio olivo nella luce del pomeriggio", "Sotto uno dei nostri olivi secolari"), rev=True)

HOME = (
    section(VALORI + '<p class="cta-hint">' + '<a class="btn" href="#voci" data-goatcounter-click="cta-home-warum-stimmen">Cosa dicono del nostro olio</a>' + "</p>",
            "section--cream", label="valori")
    + section(split(
        h2("Perché così poco?", "perche", "Il recupero dei vecchi olivi")
        + "<p>Tra i vecchi tronchi crescono le sterpaglie. Liberiamo le terrazze inselvatichite, albero dopo albero.</p>"
          "<p>Nel 2026 abbiamo potuto raccogliere solo da circa 450 dei 2.320 olivi: 380 litri, più o meno una bottiglia per albero. "
          "Gli altri seguiranno, poco a poco.</p>"
          f"<p>{link('olivicoltori', 'Chi riporta in vita gli alberi')}</p>",
        fig("dicembre-2026-pulizia", "Una persona con berretto giallo libera l’oliveto da sterpaglie e arbusti", "Pulizia dell’oliveto, dicembre 2026")),
        label="perche")
    + section(split(
        h2("Un podere, cinque secoli, un olio", "intro", "Benvenuti a Villa Belvedere")
        + "<p>Sulle pendici del Monte Pisano, tra Pisa e Lucca, sorge Villa Belvedere di Corliano: un’antica casa colonica "
          "in pietra, circondata da terrazze di olivi che guardano verso la pianura e, nelle giornate "
          "limpide, fino al mare.</p>"
          "<p>Dal 1536 la casa faceva parte dei possedimenti dei conti Agostini Fantini Venerosi della Seta. Intorno al "
          "1735 i mezzadri cominciarono a dissodare la collina spoglia e a piantare olivi, ognuno protetto da un muretto in "
          "pietra a mezzaluna, la «lunetta». Alcuni di quegli alberi hanno oggi circa trecento anni.</p>"
          "<p>Oggi curiamo l’oliveto con metodi biologici e frangiamo le olive nel nostro frantoio: dalla raccolta alla bottiglia, tutto avviene qui, con lo stesso rispetto per la collina.</p>"
          f"<p>{link('conte', 'Leggi la storia della Villa')}</p>",
        fig("tramonto-giardino-belvedere", "Tramonto dal giardino di Villa Belvedere: pini, cipressi, un’amaca e il sole sopra la pianura di Pisa e il mare",
            "Il tramonto dal nostro giardino, sulla pianura di Pisa fino al mare")),
        "section--cream", label="intro")
    + '<section class="facts-band" aria-label="Villa Belvedere in cifre"><div class="wrap">'
    + facts([("1536", "origine del podere"), ("2.320", "olivi su terrazze in pietra a secco"),
             ("135 m", "di altitudine sul Monte Pisano"), ("Bio", "agricoltura biologica certificata")])
    + "</div></section>"
    + section(
        h2("Tre storie, un solo olio", "storie")
        + cards([
            ("conte", "corliano-frantoio-1901", "Fotografia storica del frantoio di Corliano, 1901", "L’Olio del Conte",
             "Quasi cinquecento anni di storia: i conti della Seta, i mezzadri, le lunette e la rinascita della Villa."),
            ("energia", "olio-versato-2026", "Olio extravergine verde-oro versato da una bottiglia di Villa Belvedere su un piatto bianco", "Olio, Energia della Vita",
             "Che cosa rende speciale un extravergine biologico con 378 mg/kg di polifenoli totali (raccolto 2026) – spiegato con semplicità."),
            ("olivicoltori", "ralph-christina-collina", "Ralph e Christina Striewski seduti su un muretto, sullo sfondo la collina con gli olivi", "Gli Olivicoltori",
             "Ralph e Christina Striewski: dal 2024 a Belvedere, con le mani nella terra e lo sguardo sugli olivi."),
        ], MORE), label="storie")
    + section(
        h2("Voci sul nostro olio", "voci", "Recensioni")
        + '<p class="section-intro">Cosa dicono del nostro olio chi lo ha assaggiato: esperti, amici e ospiti.</p>'
        + testimonials([('<p>Per me l’olio Belvedere di Ralph e Christina Striewski è una vera sorpresa. Sapendo con quanta ambizione si sono messi all’opera, le mie aspettative anche per il primo raccolto, quello del 2026, erano già alte. Eppure sono state superate.</p><p>Dal punto di vista stilistico l’olio è decisamente fruttato, con note aromatiche tipiche che ricordano gli agrumi e l’erba appena tagliata. In bocca è sorprendentemente denso, con una piacevole persistenza e una delicata piccantezza nel finale. Al primo colpo i due hanno realizzato un olio d’oliva di altissimo livello. Complimenti!</p>', 'Toni Wallner', 'Sommelier diplomato e commerciante di vini · <a href="https://falstaff-weinhandel.de/" rel="noopener">falstaff-weinhandel.de</a>', 'Tradotto dal tedesco', None), ('<p>Ho avuto il piacere di degustare questo olio extravergine di oliva e l’ho trovato davvero eccellente. Si presenta con un fruttato intenso e avvolgente, caratterizzato da piacevoli note di carciofo, accompagnate da una piccantezza di media intensità, ben equilibrata e armoniosa.</p><p>Al palato risulta morbido, rotondo ed equilibrato, con una piacevole persistenza che ne esalta le caratteristiche organolettiche. È un olio che esprime pienamente la tipicità e l’identità del territorio toscano, rispecchiando fedelmente i tratti distintivi degli oli del Monte Pisano.</p><p>Un prodotto di grande qualità, autentica espressione del suo territorio, che racconta attraverso i suoi profumi e sapori la tradizione olivicola toscana.</p>', 'Nico Baroni', 'Agronomo, Tecnico ed Esperto degli oli di oliva vergini ed extravergini', None, None), ('<p>Belvedere ha duemila anni di storia romana e toscana. Quando nel 1986 abbiamo rilevato la proprietà dal conte Agostini, era un castello della Bella Addormentata, con 2500 olivi secolari nascosti sotto siepi di rovi alte dieci metri. Dopo il recupero dell’oliveto e la registrazione come azienda biologica, Belvedere è diventato un paradiso naturale, con vista sul mare e sulle isole dell’Arcipelago toscano.</p><p>Negli ultimi 160 anni il meraviglioso olio di Belvedere ha vinto molte medaglie d’oro e d’argento, da Palermo e Londra fino all’Esposizione universale di Parigi del 1867. La nostra famiglia e i tanti amici hanno trascorso qui quarant’anni bellissimi. Siamo felici di aver trovato in Christina e Ralph Striewski i successori ideali per portare avanti questa azienda storica.</p>', 'Simone e Rolf Freitag', 'Precedenti proprietari di Belvedere · dicembre 2026', 'Tradotto dal tedesco · Le medaglie le ricevette nell’Ottocento l’olio della Tenuta, non il nostro olio di oggi.', 'rolf-freitag', 'Rolf Freitag')])
        + cta_hint('Vuoi conoscere il nostro olio?', 'Scrivici', 'olio', 'home-stimmen'),
        "section--dark", label="voci")
    + band("oliveto-sera-pianura", "L’oliveto di Villa Belvedere nella luce della sera, con vista sulla pianura di Pisa fino al mare",
           "Da quassù si vede la pianura che un tempo era palude, la torre di Pisa e, la sera, il mare che diventa d’oro.",
           "Villa Belvedere, Monte Pisano")
    + section(
        h2("Atmosfere di Belvedere – Inverno toscano", "atmosfere", "Galleria")
        + '<p class="section-intro">Sole d’inverno sul pendio, erba verde tra le pietre, fichi d’India tra gli olivi: qualche istante dell’inverno sulla nostra collina.</p>'
        + gallery([('inverno-olivo-secolare', 'Un vecchio olivo dal tronco nodoso sul pendio, sullo sfondo le colline del Monte Pisano', 'Olivo secolare sul pendio'), ('inverno-sole-oliveto', 'Il sole d’inverno come una stella sopra l’oliveto, sullo sfondo la pianura', 'Sole d’inverno sull’oliveto'), ('fico-india-1', 'Frutti rossi di fico d’India su una pala, sullo sfondo sfocato l’oliveto', 'Fico d’India in inverno'), ('inverno-roccia-muschio', 'Una roccia coperta di muschio nell’erba verde tra vecchi olivi', 'Muschio e roccia tra gli alberi'), ('inverno-sole-colline', 'Sole basso d’inverno in controluce sopra gli olivi e le colline', 'Sole basso sulle colline'), ('inverno-olivo-pietre', 'Un olivo sopra pietre ed erbe contro un cielo blu intenso', 'Olivo nel cielo blu'), ('inverno-controluce-olivi', 'Controluce nel tardo pomeriggio tra gli olivi, vista sulla pianura', 'Pomeriggio in controluce'), ('fico-india-3', 'Fichi d’India rossi sulle pale di un fico d’India tra gli olivi', 'Fichi d’India tra gli olivi'), ('inverno-cartello-caccia', 'Un vecchio cartello „Divieto di caccia“ su un tronco di olivo nella luce', 'Vecchio cartello sul tronco'), ('inverno-olivo-roccia', 'Un olivo dietro una roccia piatta nell’erba verde dell’inverno', 'Erba verde d’inverno'), ('inverno-olivo-pendio', 'Un olivo sopra una roccia sul pendio sotto il cielo blu', 'Olivo sopra la roccia'), ('fico-india-4', 'Primo piano di fichi d’India maturi e rossi al sole', 'Fichi d’India al sole d’inverno')], 'Apri l’immagine', "", more="Mostra altre immagini"),
        "section--cream", label="atmosfere")
    + section(
        '<div class="cta-box">' + h2("Vieni a conoscerci", "visita")
        + "<p>Hai domande sul nostro olio, sulla storia della Villa o sul lavoro nell’oliveto? Scrivici: "
          "rispondiamo volentieri.</p>" + cta("Scrivici", "olio", "home-ende") + "</div>",
        "section--cream", label="visita")
)

# --------------------------------------------------------------------------- #
CONTE = (
    section(split(
        h2("Una casa colonica sulle colline di Pisa", "origini", "Le origini")
        + '<p>Nel 1536 la pianura di Pisa era ancora in gran parte paludosa e, in certe stagioni, sommersa dalle acque. Le colline dei Monti Pisani erano completamente disboscate e abbandonate.</p><p>Per ripopolare la pianura e le colline, alcune famiglie del patriziato pisano si impegnarono a riscattare dalla schiavitù nei cosiddetti Stati Barbareschi del Nord Africa lavoratori e famiglie cristiane, catturati durante le incursioni e le razzie sulle coste toscane.</p><p>I proprietari dei terreni si occupavano di rendere le colline coltivabili: facevano costruire una casa e fornivano le attrezzature e il bestiame necessari per coltivare la terra – il cosiddetto podere – e per la sussistenza alimentare degli abitanti. In cambio i coloni lo coltivavano, dividendo a metà il raccolto. Alla tenuta di Corliano nacquero così 25 poderi tra pianura e collina, per un totale di circa 200 ettari.</p><p>Uno di questi è Villa Belvedere: una casa colonica in pietra, con stalla e aia, costruita dove lo sguardo si apre sulla valle – da qui il suo nome.</p>'
        + note('Queste informazioni storiche ci sono state gentilmente fornite dal Conte Agostino Agostini Venerosi della Seta di Corliano. Maggiori informazioni sulla Villa di Corliano: <a href="https://www.villadicorliano.it/" rel="noopener">villadicorliano.it</a>'),
        fig("oliveto-sera-pianura", "Olivi secolari sulle terrazze di Belvedere, sullo sfondo la pianura di Pisa nella luce della sera", "Il nostro oliveto al tramonto, con vista sulla pianura di Pisa")),
        label="origini")
    + section(
        h2("Cinque secoli in breve", "cronologia", "Cronologia")
        + timeline([
            ('1536', 'L’insediamento', 'Per ripopolare la pianura e le colline disboscate, famiglie del patriziato pisano riscattano dalla schiavitù negli Stati Barbareschi lavoratori e famiglie cristiane catturati sulle coste toscane. Alla tenuta di Corliano nascono 25 poderi, circa 200 ettari – tra cui Villa Belvedere.'),
            ('1592', 'La veduta più antica', 'L’immagine più antica della Villa di Corliano mostra le colline disboscate e, intorno alla villa, ancora le mura medievali del castello.'),
            ("ca. 1735", "Dalla collina spoglia all’oliveto", "La collina è ancora brulla: in una veduta della Villa di Corliano del 1755 gli oliveti non sono ancora visibili. I mezzadri iniziano a dissodarla e a piantare olivi, quasi tutti sorretti da piccoli muretti in pietra a mezzaluna: le «lunette». Alcuni di quegli alberi crescono ancora oggi."),
            ('XVIII–XX sec.', 'Il tempo della mezzadria', 'Il raccolto si divide a metà tra il proprietario e la famiglia colonica. In casa vivono fino a tre generazioni, che conoscono ogni podere e albero per nome.'),
            ('1865 – 1892', 'Un olio premiato', 'L’olio della Tenuta Agostini Venerosi della Seta di Corliano viene premiato a esposizioni in Europa e in America – tra le altre a Vienna, Filadelfia, Liverpool e Palermo.'),
            ("1964", "La fine di un’epoca", "I terreni del conte Agostini Fantini Venerosi della Seta passano a un imprenditore edile sardo – a eccezione della Villa di Corliano, ai piedi del Monte Pisano, proprio sotto Belvedere. I mezzadri lasciano Belvedere."),
            ("1964 – 1986", "Anni incerti", "Seguono anni di proprietà poco chiare, in cui l’oliveto non viene più curato come un tempo."),
            ("1986", "La rinascita", "L’imprenditore e visionario monacense Rolf Freitag acquista Villa Belvedere e la ristruttura. Rimette in sesto l’oliveto e punta fin dall’inizio sul biologico: dopo tre anni di conversione ottiene già nel 2003 la certificazione biologica. Nel 2013 acquista un moderno frantoio Mori per produrre olio di altissima qualità."),
            ("2024", "Una nuova stagione", "Ralph e Christina Striewski acquistano Villa Belvedere e il suo oliveto, insieme all’Azienda Agricola Villa Belvedere di Corliano, alla certificazione biologica e al frantoio aziendale."),
        ]),
        "section--cream", label="cronologia")
    + section(split(
        h2("Le lunette: olivi su una collina spoglia", "lunette")
        + "<p>Intorno al 1735 i mezzadri cominciarono a trasformare la collina. La collina era ancora spoglia: lo mostrano le vedute più antiche della Villa di Corliano, qui sotto. La dissodavano a mano, liberavano il "
          "terreno dalle pietre e con quelle stesse pietre costruivano, attorno a ogni giovane olivo, un piccolo muretto "
          "a mezzaluna: la <em>lunetta</em>. Trattiene la terra e l’acqua piovana sul pendio ripido e protegge le radici.</p>"
          "<p>La maggior parte dei nostri olivi cresce ancora oggi dentro la sua lunetta. Alcuni hanno circa trecento "
          "anni: li hanno piantati quei mezzadri, pensando ai propri nipoti.</p>"
          "<p>La giornata seguiva il sole. Si potava in primavera, si zappava d’estate, si raccoglieva in autunno "
          "battendo i rami con lunghe pertiche sopra teli stesi a terra. Le donne accudivano l’orto, gli animali e "
          "la casa; i bambini raccoglievano le olive cadute, una per una. Metà del raccolto spettava al conte.</p>",
        fig("olivo-lunetta", "Un vecchio olivo sulla sua lunetta, il muretto in pietra a mezzaluna, nella luce del pomeriggio", "Un olivo nella sua lunetta, il muretto a mezzaluna costruito dai mezzadri"))
        + maps([('corliano-veduta-1592', 'Antica veduta dipinta della Villa di Corliano entro una cornice ovale: la villa con le mura, alberi alti e le colline spoglie alle spalle', 'L’immagine più antica (1592): le colline sono disboscate, intorno alla villa ci sono ancora le mura medievali del castello. In evidenza tre bellissimi esemplari di pino larice (<em>Pinus nigra</em>), con cui si costruivano le navi.', 'Per gentile concessione del Conte Agostino Agostini Venerosi della Seta di Corliano'), ('corliano-veduta-1755', 'Incisione ovale della Villa di Corliano con gli edifici laterali, giovani alberi nel prato davanti e le colline alle spalle', 'Immagine del 1755: gli oliveti non sono ancora visibili.', 'Per gentile concessione del Conte Agostino Agostini Venerosi della Seta di Corliano')], 'Apri l’immagine grande')
        + ki_row('Così poteva apparire allora', 'Non esistono fotografie dei mezzadri di Belvedere. Queste immagini ricostruiscono, nello stile delle fotografie d’epoca, come poteva svolgersi il lavoro sulla collina.', [('ki-mezzadri-ernte', 'Ricostruzione in stile fotografia d’epoca seppiata: una famiglia di mezzadri raccoglie le olive su teli, uomini sulle scale con lunghe pertiche, un asino con le ceste', 'La raccolta delle olive'), ('ki-mezzadri-lunetta', 'Ricostruzione in stile fotografia d’epoca seppiata: due contadini costruiscono un muretto a secco a mezzaluna attorno a un giovane olivo', 'La costruzione di una lunetta'), ('ki-mezzadri-famiglia', 'Ricostruzione in stile fotografia d’epoca seppiata: ritratto di una famiglia di mezzadri di tre generazioni davanti a una casa colonica in pietra', 'Una famiglia di mezzadri'), ('ki-mezzadri-frantoio', 'Ricostruzione in stile fotografia d’epoca seppiata: mezzadri versano olive nella vasca delle macine e impilano i fiscoli sul torchio nell’antico frantoio di Corliano', 'Nel frantoio di Corliano')], 'Immagine generata con IA, non una fotografia storica', 'Apri l’immagine in grande'),
        "section--dark", label="lunette")
    + section(split(
        h2("Dal frantoio del conte al nostro frantoio", "frantoio")
        + "<p>Per secoli le olive di Belvedere scendevano a valle nelle ceste, fino al frantoio del conte a Corliano: un grande "
          "ambiente in pietra dove una macina di granito riduceva i frutti in pasta, che veniva pressata nei fiscoli. "
          "L’olio riposava negli orci di terracotta; una parte andava al conte, il resto restava alla famiglia del "
          "podere – per tutto l’anno era cibo, medicina e luce.</p>"
          "<p>Nel 1964 la mezzadria a Belvedere finì e i mezzadri lasciarono la casa. Dopo anni incerti, nel 1986 Rolf Freitag "
          "acquistò la proprietà, la restaurò con cura e riportò l’oliveto alla produzione. Da lui abbiamo rilevato nel 2024 non solo Villa Belvedere e l’oliveto, ma anche l’Azienda Agricola Villa Belvedere di Corliano, con la "
          "certificazione biologica e un <strong>frantoio proprio</strong>.</p>"
          "<p>Per questo oggi tutto il percorso – dalla raccolta alla bottiglia – si svolge qui, sul nostro podere.</p>"
          f"<p>{link('olivicoltori', 'Chi si prende cura degli olivi oggi')}</p>",
        photo("corliano-frantoio-1901", "Fotografia storica del frantoio di Corliano nel 1901", "Il frantoio di Corliano nel 1901 – oggi visitabile"),
        rev=True), label="frantoio")
    + section(
        h2('Premiato alle esposizioni dell’Ottocento', "premi", 'Premiato')
        + '<p>L’olio del Monte Pisano era già conosciuto nell’Ottocento. Tra il 1865 e il 1892 l’olio della Tenuta Agostini Venerosi della Seta di Corliano – di cui allora facevano parte anche gli oliveti di Belvedere – fu premiato a esposizioni in Europa e in America, tra cui le esposizioni universali di Vienna e Filadelfia.</p><p>Tabelle dipinte ricordano ancora oggi questi successi. Le mostriamo per gentile concessione del Conte Agostino Agostini Venerosi della Seta di Corliano.</p>'
        + gallery([('premio-1865-dublino', 'Tabella dipinta: «1865 Esposizione di Dublino – premiato con menzione onorevole»', '1865 · Dublino – Menzione onorevole'), ('premio-1868-pisa-livorno', 'Tabella dipinta: «1868 Esposizione di Pisa e Livorno – premiato con medaglia di bronzo»', '1868 · Pisa e Livorno – Medaglia di bronzo'), ('premio-1873-vienna', 'Tabella dipinta: «1873 Esposizione di Vienna – premiato con medaglia di bronzo»', '1873 · Vienna – Medaglia di bronzo'), ('premio-1876-filadelfia', 'Tabella dipinta: «1876 Esposizione di Filadelfia – premiato con medaglia di bronzo»', '1876 · Filadelfia – Medaglia di bronzo'), ('premio-1886-liverpool', 'Tabella dipinta: «1886 Esposizione di Liverpool – premiato con medaglia d’oro»', '1886 · Liverpool – Medaglia d’oro'), ('premio-1886-parigi', 'Tabella dipinta: «1886 Esposizione di Parigi – premiato con gran diploma»', '1886 · Parigi – Gran diploma'), ('premio-1892-palermo', 'Tabella dipinta: «1892 Esposizione di Palermo – premiato con medaglia d’oro»', '1892 · Palermo – Medaglia d’oro')], 'Apri l’immagine grande', 'Foto delle tabelle storiche per gentile concessione del Conte Agostino Agostini Venerosi della Seta di Corliano', "gallery--wide")
        + note('I premi furono assegnati all’olio della Tenuta Agostini Venerosi della Seta di Corliano nell’Ottocento, non al nostro olio di oggi. La Tenuta Agostini Venerosi della Seta di Corliano oggi, con il ristorante <a href="https://www.ussero.com/osteria/" rel="noopener">L’Osteria dell’Ussero «da Antonio»</a>.'),
        "section--dark", label="premi")
    + section(split(
        h2("La Villa di Corliano", "corliano", "Ai piedi del Monte Pisano")
        + "<p>Proprio sotto Belvedere, ai piedi del Monte Pisano, sorge la Villa di Corliano, residenza dei conti "
          "Agostini Fantini Venerosi della Seta. Nel 1964 fu l’unica parte dei loro possedimenti a non passare "
          "all’imprenditore edile sardo.</p>"
          "<p>Della villa fa parte anche l’antico frantoio del conte, dove per secoli sono state frante le olive "
          "della collina – comprese quelle di Belvedere. Ancora oggi lo si può visitare.</p>",
        photo("corliano-facciata", "Facciata della Villa di Corliano ai piedi del Monte Pisano", "La Villa di Corliano"))
        + maps([("corliano-mappa-tenuta", "Mappa storica acquerellata della tenuta di Corliano con poderi e confini", "La tenuta di Corliano in una mappa storica"), ("corliano-mappa-parco", "Pianta storica del parco della Villa Agostini Venerosi della Seta a Corliano", "Il parco della Villa Agostini Venerosi della Seta a Corliano")], "Apri la mappa in grande"),
        "section--cream", label="corliano")
    + section(split(
        h2('Il mito di Venilia, ninfa delle acque sorgive', "venilia", 'Miti e leggende di Corliano')
        + '<p>Virgilio e Ovidio ricordano che Venilia era la ninfa delle acque sorgive, sorella di Amata e moglie di Fauno, da cui ebbe tre figli: Turno, Giuturna e Canens.</p><p>Turno, re dei Rutuli, fu lo sfortunato eroe promesso sposo di Lavinia da parte di re Latino, ma ucciso da Enea prima delle nozze. <em>Rutulus</em> è un nome etrusco che vuol dire «rosso» o «vermiglio», e Turno era tradotto in greco con <em>Tyrrhenos</em>.</p><p>Altri mitografi immaginano Venilia come ninfa sposa di Nettuno, divinità delle acque marine, e la identificano con Diana, divinità dei boschi.</p><p>Karl-Ludwig Elvers (Università di Bochum) sostiene che <em>Venulei</em> sia una variante di <em>Venilii</em>, i discendenti della ninfa Venilia. Walter Friedrich Otto (1874–1958), storico delle religioni e filologo classico tedesco, la identifica quale divinità gentilizia della famiglia etrusca dei Venulei.</p><p>Le origini di Corliano risalgono all’epoca romana e alla <em>gens Venuleia</em>, che avrebbe fatto costruire un tempio dedicato alla ninfa Venilia lungo la via Aemilia Scauri, nei pressi delle sorgenti dell’acquedotto di Caldaccoli.</p>',
        fig('venilia-corliano', 'Composizione evocativa: la Villa di Corliano davanti alla collina boscosa, in primo piano la statua di Fauno che suona il flauto e la figura di una ninfa', 'Il mito di Venilia e Fauno a Corliano<br><small class="credit">Per gentile concessione del Conte Agostino Agostini Venerosi della Seta di Corliano</small>'))
        + split(
        '<h3>' + 'Le energie del luogo e San Torpè' + '</h3>' + '<p>Antiche energie sarebbero concentrate da sempre in questo luogo. Alcune ipotesi sono legate alla presenza di un’antichissima caldana vulcanica, ancora oggi visibile, che genererebbe un forte elettromagnetismo naturale: energie positive che sanno farsi rispettare e, dispettose, sanno anche punire chi non rispetta il luogo. A questo si lega un mito ancestrale sull’acqua, secondo il quale sarebbe dotata di una facoltà particolare: la memoria. In tempi più recenti questa teoria è stata sostenuta da Masaru Emoto, convinto che l’acqua potesse avere una memoria e che i pensieri e le emozioni umane si potessero conservare in essa.</p><p>Il mito di Venilia si collegherebbe anche alla leggenda di San Torpè – <em>Gaius Silvius Torpetius</em>, conosciuto anche come Torpete, Torpes o Tropez (? – Pisa, 29 aprile 68). Patrizio e comandante della guardia imperiale di Nerone, primo martire cristiano di Pisa, è il patrono dei marinai, di Saint-Tropez e di Pisa. Secondo la leggenda fu convertito dall’eremita Antonino da Lucca, che abitava la collina dietro Corliano, e battezzato alla <em>fons vulgo</em> presso il Romitorio di Corliano; nel 68 d.C. fu decapitato per ordine dell’imperatore Nerone.</p><p>Un’antica tradizione ecclesiastica identificò il luogo della sua conversione sui Monti Pisani dietro Corliano. Da allora, si tramanda, le sorgenti divenute miracolose facevano venire il latte alle puerpere: dovrebbero al battesimo di San Torpè il potere galattoforo per cui sono ancora note.</p>',
        fig('venilia-nettuno', 'Dipinto murale nel Salone della Villa di Corliano: Nettuno con il tridente e una ninfa su un carro marino, circondati da tritoni, sirene e delfini', 'Nettuno e la sua sposa sul carro marino – secondo alcuni mitografi, Venilia. Dipinto murale nel Salone della Villa di Corliano<br><small class="credit">Per gentile concessione del Conte Agostino Agostini Venerosi della Seta di Corliano</small>'), rev=True)
        + note('Testo: Conte Agostino Agostini Venerosi della Seta di Corliano, che ringraziamo. Si tratta di miti, leggende e tradizioni del luogo, non di fatti storicamente accertati. Maggiori informazioni sulla Villa di Corliano: <a href="https://www.villadicorliano.it/" rel="noopener">villadicorliano.it</a>'),
        "section--dark", label="venilia")
    + band("oliveto-sera-cielo", "Olivi di Belvedere sotto un cielo serale con nuvole, la valle verso Pisa sullo sfondo",
           "Un olivo non appartiene a chi lo pianta, ma a chi verrà dopo.", "Detto contadino toscano")
    + cta_band('Curiosi di saperne di più?', 'contatto-storia', 'Cinque secoli di storia in un olio: vuoi sapere di più su Belvedere, Corliano e il nostro olio? Te lo raccontiamo volentieri.', cta('Contattaci', 'storia', 'conte-ende'))
)

ENERGIA = (
    section(split(
        h2("Che cos’è un olio extravergine d’oliva?", "evo", "Le basi")
        + "<p>L’olio extravergine d’oliva è il succo dell’oliva, ottenuto <strong>solo con mezzi meccanici</strong>: "
          "le olive vengono lavate, frante, gramolate e separate, senza solventi e senza raffinazione. La normativa europea "
          "distingue più categorie di olio d’oliva; l’extravergine è la prima.</p>"
          "<p>Vale per ogni olio di questa categoria: per potersi chiamare «extravergine» deve rispettare parametri chimici precisi e superare "
          "l’esame di un panel di assaggiatori. Sono richiesti un fruttato percepibile e <strong>nessun difetto sensoriale</strong>.</p>",
        fig("olio-versato-2026", "Olio extravergine verde-oro versato da una bottiglia su un piatto bianco", "Il colore verde-oro del nostro olio nuovo 2026")),
        label="evo")
    + section(
        h2("I parametri di legge", "parametri")
        + table("Valori scelti dall’analisi del campione del raccolto 2026 e limiti per la categoria extravergine (Reg. delegato (UE) 2022/2104)",
                ["Parametro", "Limite extravergine", "Campione raccolto 2026"],
                [["Acidità libera (acido oleico)", "≤ 0,80 %", "0,35 %"],
                 ["Numero di perossidi", "≤ 20 mEq O₂/kg", "7,6 mEq O₂/kg"],
                 ["K232", "≤ 2,50", "<span class=\"pending\">in attesa</span>"],
                 ["K270", "≤ 0,22", "<span class=\"pending\">in attesa</span>"],
                 ["Mediana dei difetti", "= 0", "<span class=\"pending\">in attesa</span>"],
                 ["Mediana del fruttato", "> 0", "<span class=\"pending\">in attesa</span>"],
                 ["Polifenoli totali", "nessun limite di legge", "<strong>378 mg/kg</strong>"]],
                "Rapporto di prova n. 2026-7563 del 23/10/2026, Enolab Service S.r.l., Capannoli (PI); campione della raccolta del 3 ottobre 2026. Polifenoli totali espressi come acido gallico. Per la classificazione completa mancano ancora K232, K270 e l’assaggio del panel: questi valori sono in attesa. Sugli schermi stretti la tabella scorre di lato.")
        + cta_hint('Il rapporto di laboratorio completo te lo inviamo volentieri.', 'Richiedi il rapporto', 'olio', 'energia-labor'),
        "section--cream", label="parametri")
    + section(split(
        h2("Polifenoli: la forza dell’olio", "polifenoli", "Il cuore della qualità")
        + "<p>I polifenoli sono sostanze naturali che l’olivo produce per proteggere i propri frutti. Nell’olio "
          "extravergine se ne trovano decine; i più noti sono <strong>idrossitirosolo</strong>, <strong>tirosolo</strong>, "
          "<strong>oleuropeina</strong> (nelle sue forme derivate), <strong>oleocantale</strong> e <strong>oleaceina</strong>.</p>"
          "<p>Sono loro a dare all’olio le note <strong>amare</strong> e <strong>piccanti</strong>: quel pizzicore in gola "
          "dopo l’assaggio è dovuto soprattutto all’oleocantale. Un olio ricco di polifenoli è anche più stabile: "
          "si ossida più lentamente e conserva più a lungo i suoi profumi.</p>"
          "<p>La quantità dipende dalla varietà, dal grado di maturazione, dal clima e soprattutto dalla "
          "lavorazione. Per questo raccogliamo presto e frangiamo le olive nel nostro frantoio, a pochi passi dall’oliveto, nel giro di poche ore.</p>",
        photo("ulivo-olive-mature-2026", "Olive mature e scure sui rami di un olivo di Belvedere", "Olive mature sull’albero, raccolta 2026"),
        rev=True), label="polifenoli")
    + section(
        h2("Cosa dice la scienza – e cosa dice la legge", "claim")
        + note("<p class='claim-flag'><strong>Informazione generale.</strong> Per il raccolto 2026 non utilizziamo l’indicazione che segue.</p>"
               "<p><strong>Indicazione sulla salute autorizzata (Reg. (UE) n. 432/2012):</strong> «I polifenoli dell’olio "
               "d’oliva contribuiscono alla protezione dei lipidi ematici dallo stress ossidativo.» L’effetto benefico "
               "si ottiene con l’assunzione giornaliera di 20 g di olio d’oliva.</p>"
               "<p>L’indicazione può essere utilizzata solo per oli che contengono <strong>almeno 5 mg di idrossitirosolo "
               "e suoi derivati per 20 g</strong> di olio (pari a 250 mg/kg). "
               f"Il nostro olio contiene 378 mg/kg di polifenoli totali. Il valore rilevante per questa indicazione – idrossitirosolo e suoi derivati – richiede un’analisi specifica, che è in corso: finché il risultato non è disponibile, non attribuiamo questa indicazione al nostro olio.</p>",
               "note note--claim")
        + "<p>L’olio extravergine d’oliva è un elemento centrale della dieta mediterranea. È composto in gran parte da "
          "<strong>acido oleico</strong>, un acido grasso monoinsaturo, e contiene naturalmente <strong>vitamina E</strong> "
          "(tocoferoli), <strong>squalene</strong> e <strong>pigmenti</strong> come clorofille e carotenoidi.</p>"
          + '<p class="fineprint">Le informazioni di questa pagina hanno carattere generale e non sostituiscono il parere '
            "di un medico o di un nutrizionista. Una dieta varia ed equilibrata e uno stile di vita sano sono importanti.</p>",
        "section--cream", label="claim")
    + section(split(
        h2("Biologico, dalla pianta all’olio", "bio", "Il nostro metodo")
        + "<ul class='ticks'>"
          "<li><strong>Agricoltura biologica</strong> secondo il Reg. (UE) 2018/848: niente diserbanti chimici né "
          "fertilizzanti di sintesi; inerbimento, sovescio e potature equilibrate.</li>"
          f"<li><strong>Organismo di controllo:</strong> {L['bio_body']} – codice {L['bio_code']} – {L['bio_origin']}.</li>"
          "<li><strong>Raccolta precoce</strong> tra ottobre e inizio novembre, quando le olive iniziano a cambiare colore.</li>"
          "<li><strong>A mano o con agevolatori</strong>, su reti: nessuna oliva raccolta da terra.</li>"
          "<li><strong>Molitura entro poche ore nel nostro frantoio aziendale</strong>, con estrazione a freddo "
          "(temperatura inferiore a 27 °C): dalla raccolta alla bottiglia, tutto sul nostro podere.</li>"
          "<li><strong>Conservazione</strong> in contenitori di acciaio inox sotto gas inerte, al riparo da luce e calore.</li>"
          "</ul>"
          "<p>Varietà del nostro oliveto: soprattutto <strong>Frantoio</strong> e <strong>Leccino</strong>, con alcune piante di <strong>Moraiolo</strong> – le varietà classiche della Toscana.</p>",
        photo("raccolta-2026-reti", "Due persone con pettini raccoglitori sulle reti sotto gli olivi di Belvedere", "La raccolta 2026: reti, pettini e tante mani")),
        label="bio")
    + section(
        h2("Come riconoscere un grande olio", "assaggio", "L’assaggio")
        + '<div class="trio">'
          "<div><h3>Fruttato</h3><p>Profumo di oliva fresca, erba tagliata, carciofo, mandorla verde, pomodoro. "
          "Nel fruttato «verde» si riconosce la raccolta precoce.</p></div>"
          "<div><h3>Amaro</h3><p>Una nota amara sulla lingua è un pregio, non un difetto: indica olive sane e "
          "ricche di polifenoli.</p></div>"
          "<div><h3>Piccante</h3><p>Il pizzicore in gola, a volte con un piccolo colpo di tosse, è il segno "
          "dell’oleocantale. Più è intenso, più l’olio è giovane e vivo.</p></div>"
          "</div>"
          "<p><strong>Come conservarlo:</strong> lontano da luce e calore, tra 14 e 18 °C, ben chiuso. L’olio non "
          "migliora con il tempo: va gustato preferibilmente entro 12–18 mesi dalla molitura.</p>"
          "<p><strong>In cucina:</strong> a crudo su pane tostato, legumi, verdure e zuppe toscane; ma anche in "
          "cottura, perché grazie agli antiossidanti l’extravergine resiste bene al calore.</p>",
        "section--dark", label="assaggio")
    + cta_band('Domande sul nostro olio?', 'domande', 'Su raccolta, varietà, degustazione o valori di laboratorio: rispondiamo volentieri e ti raccontiamo di più sull’olio di Belvedere.', cta('Fai una domanda', 'olio', 'energia-ende'))
)

# --------------------------------------------------------------------------- #
OLIVICOLTORI = (
    section(split(
        h2("Ralph e Christina Striewski", "noi", "Chi siamo")
        + "<p>Diventare olivicoltori non è mai stato il nostro piano. Ralph ha volato per 41 anni, dal 1981 al 2022, "
          "come pilota Lufthansa, da ultimo come comandante di Airbus A350. Christina è stilista: dal 2013 al 2021 "
          "abbiamo guidato insieme la nostra azienda di moda, Arcanum Fashion, che produceva moda brillante e luminosa "
          "(<a href='https://www.instagram.com/vanilla.pearl/' rel='noopener'>Christina su Instagram</a>).</p>"
          "<p>Poi, a quanto pare, ci hanno chiamati gli olivi. Dopo il primo colloquio e la prima visita a Villa "
          "Belvedere ci è stato subito chiaro: questo sarebbe diventato il nostro posto. Tutto il resto è stato "
          "organizzazione – e dall’acquisto, nel 2024, tantissimo lavoro e una materia tutta nuova da imparare.</p>"
          "<p>Non siamo nati contadini: abbiamo imparato – e impariamo ogni giorno – dai vicini, da chi ha curato "
          "l’oliveto prima di noi e dagli alberi stessi. Con loro portiamo avanti un lavoro iniziato quasi trecento anni fa, "
          "quando i mezzadri piantarono i primi olivi.</p>",
        fig("ralph-christina-lunetta", "Ralph e Christina Striewski, sorridenti, seduti su una lunetta in pietra sotto un vecchio olivo", "Ralph e Christina nel loro oliveto")),
        label="noi")
    + section(VALORI, "section--cream", label="valori")
    + section(
        h2("Un anno nell’oliveto", "anno", "Il calendario")
        + calendar([
            ("Gennaio – Marzo", "Potatura", "Alleggeriamo le chiome perché luce e aria entrino nella pianta. Sugli alberi vecchi e trascurati facciamo la potatura di riforma, perché rinnovino la chioma e tornino a produrre."),
            ("Aprile – Maggio", "Fioritura", "Gli olivi si coprono di piccoli fiori bianchi: è il momento più delicato."),
            ("Giugno – Agosto", "Allegagione", "I frutti si formano e crescono; ci prendiamo cura del suolo e dei muri."),
            ("Settembre", "Attesa", "Controlliamo la maturazione e prepariamo reti, cassette e attrezzi."),
            ("Ottobre – Novembre", "Raccolta e molitura", "Raccogliamo all’invaiatura e frangiamo le olive in giornata nel nostro frantoio.", "raccolta-2026-pendio", "Raccolta 2026 sul pendio ripido: una persona con il pettine raccoglitore sulle reti stese sotto gli olivi"),
            ("Dicembre", "Pulizia e olio nuovo", "Liberiamo le terrazze inselvatichite da arbusti e cespugli e rendiamo di nuovo visibili le lunette. La sera assaggiamo l’olio nuovo.", "dicembre-2026-pulizia", "Dicembre 2026: una persona con berretto giallo libera l’oliveto da sterpaglie e arbusti"),
        ])
        + gallery([('dicembre-2026-oliveto', 'Tra due vecchi tronchi d’olivo: più in alto sul pendio una persona taglia le sterpaglie', 'Il pendio inselvatichito'), ('dicembre-2026-sega', 'Una persona con la sega sgombera rami e arbusti tra gli olivi', 'Sega e pazienza'), ('dicembre-2026-macchia', 'Una persona in abbigliamento ad alta visibilità quasi scompare nella fitta boscaglia', 'Nel cuore della macchia'), ('dicembre-2026-motosega', 'Una persona in abbigliamento ad alta visibilità inginocchiata con la motosega nel sottobosco', 'Con la motosega'), ('dicembre-2026-insieme', 'Due persone tirano insieme un cespuglio fuori dal pendio sotto gli olivi', 'Insieme'), ('dicembre-2026-ramaglie', 'Una persona in abbigliamento ad alta visibilità inginocchiata tra giovani fusti raccoglie i rami tagliati', 'Raccogliere le ramaglie')], 'Apri l’immagine grande', 'Pulizia dell’oliveto, dicembre 2026')
        + cta_hint('Vivi con noi la raccolta 2027: parlacene.', 'Partecipare alla raccolta', 'visita', 'olivicoltori-ernte'),
        "section--dark", label="anno")
    + section(split(
        h2("Gli olivi di Belvedere", "olivi")
        + f"<p>Il nostro oliveto conta 2.320 piante su circa 7,5 ettari di terrazze, tra 100 e "
          f"160 metri di altitudine. Alcuni alberi hanno circa 300 anni: li hanno piantati i mezzadri "
          "nelle loro lunette, e porteranno frutti per chi verrà dopo di noi.</p>"
          "<p>Quando nel 2024 abbiamo acquistato Villa Belvedere e il suo oliveto, c’era – e c’è ancora – parecchio lavoro da fare "
          "perché tutti gli alberi tornino a dare raccolto. Con l’Azienda Agricola Villa Belvedere di Corliano abbiamo rilevato anche la certificazione biologica e il frantoio aziendale: così l’intero processo, dalla raccolta "
          "alla bottiglia, si svolge qui da noi.</p>"
          f"<p>{link('energia', 'Scopri le caratteristiche del nostro olio')}</p>",
        photo("raccolta-2026-albero", "Una persona raccoglie le olive con un pettine sulle reti stese sotto un olivo", "Raccolta 2026 sotto un vecchio olivo"),
        rev=True), label="olivi")
    + cta_band('Vieni a trovarci nell’oliveto', 'visita-oliveto', 'Su appuntamento ti mostriamo le lunette, gli alberi secolari e il nostro frantoio.', cta('Concorda una visita', 'visita', 'olivicoltori-ende'))
)

# --------------------------------------------------------------------------- #
FORM = {
    "name": "Nome e cognome", "email": "E-mail", "topic": "Argomento",
    "topics": ["Informazioni sull’olio", "Notizie sull’olio nuovo", "Storia della Villa", "Visita all’oliveto", "Stampa e media", "Altro"],
    "message": "Messaggio",
    "news": "Sì, scrivetemi una sola e-mail quando l’olio del prossimo raccolto sarà imbottigliato. Posso revocare il consenso in qualsiasi momento.",
    "privacy": "Cosa succede ai tuoi dati lo trovi nella nostra {link}.", "newtab": "(si apre in una nuova scheda)",
    "privacy_link": "informativa sulla privacy", "send": "Invia messaggio", "required": "Campi obbligatori",
    "ok": "Grazie! Il tuo messaggio è stato inviato. Ti risponderemo al più presto.",
    "err": "Si è verificato un errore. Riprova oppure scrivici direttamente via e-mail.",
    "sending": "Invio in corso…", "hp": "Non compilare questo campo",
}

CONTATTI = section(
    '<div class="contact-grid"><div class="prose">'
    + h2("Scrivici", "scrivici")
    + "<p>Hai domande sul nostro olio, sulla storia di Villa Belvedere o sul lavoro nell’oliveto? Desideri "
      "conoscerci di persona? Usa il modulo oppure scrivici un’e-mail.</p>"
    + note("Il modulo serve esclusivamente per domande e informazioni. Tramite questo sito non si accettano "
           "ordini e non si concludono contratti.")
    + f"<h3>Contatto diretto</h3><address>{L['company']}<br>{L['street']}<br>{L['zip_city']}<br>{L['country']}<br>"
      f"Tel.: <a href=\"tel:{L['phone'].replace(' ', '')}\">{L['phone']}</a><br>E-mail: <a href=\"mailto:{L['email']}\">{L['email']}</a></address>"
    + "<h3>Come raggiungerci</h3><p>Villa Belvedere si trova sulle pendici del Monte Pisano, a San Giuliano Terme, "
      "a pochi chilometri da Pisa. Le indicazioni stradali sono disponibili su richiesta. Per una visita ti preghiamo "
      "di contattarci prima: l’oliveto è un luogo di lavoro.</p>"
    + "</div>"
    + contact_form(FORM, "it")
    + "</div>", label="scrivici")

# --------------------------------------------------------------------------- #
LEGAL_PAGE = section(
    '<div class="prose legal">'
    + "<h2>Informazioni ai sensi del § 5 DDG (Germania) e dell’art. 2250 c.c. / art. 35 DPR 633/1972 (Italia)</h2>"
    + f"<p><strong>{L['company']}</strong><br>di {L['owner']}<br>{L['legal_form']}<br>{L['street']}<br>{L['zip_city']}<br>{L['country']}</p>"
    + f"<h3>Contatti</h3><p>Telefono: <a href='tel:{L['phone'].replace(' ', '')}'>{L['phone']}</a><br>E-mail: <a href='mailto:{L['email']}'>{L['email']}</a><br>PEC: <a href='mailto:{L['pec']}'>{L['pec']}</a></p>"
    + f"<h3>Dati fiscali e registro</h3><p>Partita IVA: IT {L['vat']}<br>Codice fiscale: {L['tax_code']}<br>"
      f"Iscrizione: {L['register']}, {L['rea']}</p>"
    + f"<h3>Controllo biologico</h3><p>Organismo di controllo: {L['bio_body']}<br>Codice: {L['bio_code']}<br>Origine: {L['bio_origin']}</p>"
    + f"<h3>Responsabile dei contenuti</h3><p>{L['content_responsible']}, {L['street']}, {L['zip_city']} (§ 18 c. 2 MStV)</p>"
    + "<h3>Natura del sito</h3><p>Questo sito ha esclusivamente scopo informativo e di presentazione dell’azienda. "
      "Non offre prodotti in vendita, non indica prezzi e non consente di concludere contratti a distanza.</p>"
    + "<h3>Risoluzione delle controversie</h3><p>Non siamo obbligati né disponibili a partecipare a procedure di "
      "risoluzione delle controversie dinanzi a un organismo di conciliazione per i consumatori.</p>"
    + "<h3>Avvertenza</h3><p>Le informazioni sulle proprietà dell’olio hanno carattere generale e non costituiscono consiglio medico.</p>"
    + "<h3>Crediti fotografici</h3>" + credits_list("it") + "<h3>Diritto d’autore e immagini</h3><p>Testi, immagini e grafiche di questo sito sono protetti dal diritto "
      "d’autore. Ogni utilizzo al di fuori dei limiti di legge richiede il nostro consenso scritto.</p>"
      "<p>Le illustrazioni di persone e paesaggi sono immagini create digitalmente e, in parte, generate con "
      f"intelligenza artificiale; i personaggi raffigurati sono immaginari.</p>"
      "<p>Font: Cormorant Garamond (SIL Open Font License 1.1), ospitato localmente.</p>"
    + f"<p class='fineprint'>Aggiornamento: {LEGAL_DATE['it']}</p>"
    + "</div>", label=None)

PRIVACY_PAGE = section(
    '<div class="prose legal">'
    + "<h2>1. Titolare del trattamento</h2>"
    + f"<p>{L['company']}, {L['owner']}, {L['street']}, {L['zip_city']}, {L['country']} – E-mail: {L['email']}, "
      f"Tel.: {L['phone']}.</p>"
    + "<h2>2. In sintesi</h2><p>Questo sito non utilizza cookie, pubblicità, social plugin, "
      "mappe o caratteri tipografici di terzi. I font sono ospitati sul nostro server. Trattiamo dati personali "
      "soltanto quando ciò è tecnicamente necessario per mostrare il sito o quando ci contatti. Per una statistica delle visite senza cookie utilizziamo GoatCounter; gli indirizzi IP non vengono memorizzati (vedi punto 4).</p>"
    + "<h2>3. Hosting e file di log</h2><p>Il sito è ospitato da Hostinger International Ltd., 61 Lordou Vironos Street, "
      "6023 Larnaca, Cipro. Il server si trova in Francia, le copie di sicurezza in Lituania. Hostinger fornisce anche la "
      "rete (CDN) che consegna le pagine. Quando visiti il sito, il server registra automaticamente dati tecnici: "
      "indirizzo IP, data e ora, pagina richiesta, browser, sistema operativo e sito di provenienza. Questi dati servono "
      "a garantire il funzionamento sicuro e stabile del sito.</p>"
      "<p>Base giuridica: art. 6, par. 1, lett. f) GDPR (legittimo interesse a una presentazione sicura ed efficiente).</p>"
    + "<h2>4. Statistiche delle visite con GoatCounter</h2><p>Per sapere quante persone visitano il nostro sito e quali pagine vengono lette utilizziamo il servizio di analisi web GoatCounter (gestito da Martin Tournoij, Irlanda; server presso Hetzner Online GmbH in Germania e Finlandia).</p>"
      "<p><strong>Cosa viene trasmesso:</strong> quando apri una pagina, il tuo browser invia a GoatCounter l’indirizzo della pagina senza parametri (ad es. /contatti/, ma non ?tema=…), il titolo della pagina, l’URL di provenienza (referrer), la larghezza dello schermo e i dati che ogni browser trasmette (indirizzo IP, identificativo del browser, lingua). GoatCounter conta inoltre i clic sui pulsanti che portano al modulo di contatto: nell’intestazione, nel menu, il pulsante fluttuante e i pulsanti all’interno delle pagine. Viene trasmesso solo il nome del pulsante (ad es. «cta-kopfzeile»).</p>"
      "<p><strong>Cosa viene conservato:</strong> per riconoscere le visite ripetute, GoatCounter calcola un valore di controllo da indirizzo IP e identificativo del browser. Indirizzo IP, identificativo del browser e questo valore restano solo nella memoria di lavoro e vengono cancellati al più tardi dopo 8 ore. In modo permanente vengono conservati solo dati aggregati (ad es. visite per pagina, browser, sistema operativo, paese, dimensione dello schermo), senza indirizzo IP e senza ID del visitatore. Non vengono impostati cookie; non ci è possibile risalire a singole persone.</p>"
      "<p>La base giuridica è l’art. 6, par. 1, lett. f GDPR (legittimo interesse a una valutazione dell’utilizzo del sito con il minimo di dati). Lo script di conteggio si trova sul nostro server; i dati sono trattati nell’UE. Ulteriori informazioni: <a href='https://www.goatcounter.com/help/privacy' rel='noopener'>informativa privacy di GoatCounter</a>.</p>"
      "<p><strong>Opposizione:</strong> puoi disattivare il conteggio in questo browser con un clic. Il browser lo ricorda con la voce «skipgc» nella memoria locale; nient’altro viene salvato. Anche un blocco dei contenuti o JavaScript disattivato impediscono il conteggio.</p>"
      '<p class="gc-optout"><button type="button" class="btn btn--quiet" data-gc-toggle hidden data-label-off="Disattiva le statistiche" data-label-on="Riattiva le statistiche">Disattiva le statistiche</button> <span data-gc-state data-on="Il conteggio è attivo in questo browser." data-off="Il conteggio è disattivato in questo browser." role="status"></span></p>'
    + "<h2>5. Modulo di contatto</h2>"
    + f"<p>Se ci scrivi tramite il modulo di contatto, i dati inseriti (e-mail, argomento, messaggio e, se indicato, nome) "
      f"vengono trasmessi tramite il servizio {FP['name']} (USA), che ce li inoltra via e-mail. "
      f"Il fornitore può trattare i dati negli {FP['country']}; il trasferimento avviene sulla base "
      f"dell’EU-U.S. Data Privacy Framework o di clausole contrattuali standard (art. 46 GDPR). "
      f"Informativa del fornitore: <a href='{FP['privacy_url']}' rel='noopener'>informativa privacy di Formspree</a>.</p>"
      "<p>Base giuridica: art. 6, par. 1, lett. f) GDPR (legittimo interesse a rispondere alle richieste); se la richiesta riguarda la conclusione di un contratto, anche art. 6, par. 1, lett. b) GDPR. I dati vengono cancellati quando la richiesta è "
      "evasa, salvo obblighi di conservazione previsti dalla legge.</p>"
      "<p><strong>Notizie sull’olio nuovo:</strong> se nel modulo scegli l’argomento «Notizie sull’olio nuovo» e spunti la "
      "relativa casella, conserviamo il tuo indirizzo e-mail, il tuo nome (se indicato) e il momento del consenso per scriverti "
      "una sola e-mail quando l’olio del prossimo raccolto sarà imbottigliato. Non ti mandiamo altro. La base giuridica è il tuo consenso (art. 6, par. 1, lett. a) GDPR). Il consenso è "
      f"facoltativo e puoi revocarlo in qualsiasi momento: basta una breve e-mail a {L['email']}. La revoca non pregiudica "
      "la liceità del trattamento effettuato in precedenza. Dopo quell’unica e-mail cancelliamo i dati, in caso di revoca anche prima. Non li cediamo a terzi "
      "per scopi pubblicitari.</p>"
    + "<h2>6. Contatto via e-mail o telefono</h2><p>Se ci contatti via e-mail o telefono, trattiamo i tuoi dati "
      "solo per rispondere alla richiesta (art. 6, par. 1, lett. b) e f) GDPR) e li cancelliamo quando non sono "
      "più necessari.</p>"
    + "<h2>7. Cookie e memorizzazione locale</h2><p>Questo sito – anche per le statistiche con GoatCounter – non imposta cookie e non salva informazioni sul "
      "tuo dispositivo. Unica eccezione: se disattivi le statistiche (punto 4), su tua richiesta il browser salva la voce «skipgc». Non è necessario un banner per i cookie.</p>"
    + "<h2>8. I tuoi diritti</h2><p>Hai diritto di accesso (art. 15), rettifica (art. 16), cancellazione "
      "(art. 17), limitazione (art. 18), portabilità (art. 20) e opposizione (art. 21 GDPR). Se il trattamento si "
      "basa sul consenso, puoi revocarlo in qualsiasi momento con effetto per il futuro.</p>"
      "<p><strong>Diritto di opposizione:</strong> puoi opporti in qualsiasi momento, per motivi legati alla tua "
      "situazione particolare, ai trattamenti basati sull’art. 6, par. 1, lett. f) GDPR.</p>"
    + f"<h2>9. Reclamo</h2><p>Hai il diritto di proporre reclamo a un’autorità di controllo, in particolare: "
      f"{L['authority_privacy']}.</p>"
    + "<h2>10. Sicurezza</h2><p>Il sito utilizza una connessione cifrata (HTTPS/TLS).</p>"
    + "<h2>11. Obbligo di fornire i dati</h2><p>Non sei tenuto a fornirci dati personali. Nel modulo di contatto sono obbligatori solo l’indirizzo e-mail e il messaggio; con l’argomento «Notizie sull’olio nuovo» solo l’e-mail. Il nome è facoltativo. Senza un indirizzo "
      "e-mail non possiamo risponderti.</p>"
    + f"<p class='fineprint'>Aggiornamento: {LEGAL_DATE['it']}</p>"
    + "</div>", label=None)

# --------------------------------------------------------------------------- #
PAGES = {
    "home": {
        "badge": 'Olio nuovo · Raccolta 2026',
        "title": "Villa Belvedere – Olio extravergine d’oliva biologico del Monte Pisano",
        "description": "Villa Belvedere: antica casa colonica sul Monte Pisano dal 1536. Olio extravergine d’oliva "
                       "biologico, 378 mg/kg di polifenoli totali (raccolto 2026), storia, oliveto e olivicoltori.",
        "h1": "Questi alberi secolari ci hanno cercati.",
        "lead": "2.320 olivi sul Monte Pisano, alcuni di circa 300 anni. Circa 450 li abbiamo risvegliati da un sonno profondo.",
        "text": "I mezzadri piantarono i primi alberi intorno al 1735. Nel 2026 gli alberi risvegliati ci hanno dato 380 litri di olio extravergine: fruttato, con note di agrumi, erba appena tagliata e carciofo.",
        "hero": "ralph-christina-terrazza",
        "hero_alt": "Ralph e Christina Striewski seduti sorridenti su un muretto a secco sotto un vecchio olivo di Villa Belvedere; Christina tiene in mano una bottiglia d’olio",
        "hero_cta": '<p class="hero-cta">' + btn("conte", "Scopri la storia") + cta("Avvisami quando c’è l’olio nuovo", "nuovo", "home-hero", "btn btn--ghost") + "</p>",
        "images": ["ralph-christina-terrazza", "vista-belvedere-sera", "tramonto-giardino-belvedere", "oliveto-sera-pianura",
                   "notte-pisa-oliveto", "crepuscolo-cipressi", "lanterna-belvedere", "pisa-durante-raccolta", "olive-controluce-sera", "olive-mature-rami"],
        "body": HOME,
    },
    "conte": {
        "title": "L’Olio del Conte – quasi 500 anni di storia di Villa Belvedere",
        "description": "Dal 1536 casa colonica dei mezzadri sul Monte Pisano, dal 1735 oliveto su lunette: la storia di "
                       "Villa Belvedere, dei conti della Seta e del suo olio.",
        "h1": "L’Olio del Conte", "nav": "L’Olio del Conte", "kicker": "Quasi cinque secoli di storia",
        "lead": "Da casa colonica dei mezzadri a oliveto biologico con frantoio proprio: la storia di Villa Belvedere.",
        "hero": "tramonto-olive-silhouette", "hero_alt": "Rami di olivo con olive in controluce contro il cielo rosso del tramonto a Belvedere",
        "schema": "Article",
        "images": ["tramonto-olive-silhouette", "ki-mezzadri-ernte", "ki-mezzadri-lunetta", "ki-mezzadri-famiglia", "ki-mezzadri-frantoio", "oliveto-sera-pianura", "olivo-lunetta", "corliano-frantoio-1901", "corliano-facciata", "oliveto-sera-cielo"],
        "body": CONTE,
    },
    "energia": {
        "badge": 'Olio nuovo · Raccolta 2026',
        "title": "Olio, Energia della Vita – extravergine bio e polifenoli",
        "description": "Cosa rende speciale un extravergine biologico con 378 mg/kg di polifenoli totali (raccolto 2026): parametri, oleocantale, "
                       "idrossitirosolo, raccolta precoce, assaggio e conservazione.",
        "h1": "Olio, Energia della Vita", "nav": "Olio, Energia della Vita", "kicker": "Extravergine biologico",
        "lead": "Amaro, piccante, profumato: tutto quello che c’è da sapere su un extravergine biologico con 378 mg/kg di polifenoli totali (raccolto 2026).",
        "hero": "olio-versato-2026", "hero_alt": "Olio extravergine di Villa Belvedere versato su un piatto bianco",
        "schema": "Article",
        "images": ["olio-versato-2026", "ulivo-olive-mature-2026", "raccolta-2026-reti"],
        "body": ENERGIA,
    },
    "olivicoltori": {
        "title": "Gli Olivicoltori – Ralph e Christina Striewski",
        "description": "Dal 2024 Ralph e Christina Striewski vivono a Villa Belvedere e curano l’oliveto secondo i "
                       "principi dell’agricoltura biologica. La nostra storia.",
        "h1": "Gli Olivicoltori", "nav": "Gli Olivicoltori", "kicker": "Dal 2024 a Belvedere",
        "lead": "Ralph e Christina Striewski: una nuova pagina in una storia lunga quasi cinque secoli.",
        "hero": "sera-cipressi-pianura", "hero_alt": "Sera a Villa Belvedere: cipressi e olivi in controluce contro il cielo del tramonto sopra la pianura di Pisa",
        "schema": "AboutPage",
        "images": ["sera-cipressi-pianura", "ralph-christina-lunetta", "ralph-christina-olivo", "raccolta-2026-albero"],
        "body": OLIVICOLTORI,
    },
    "contatti": {
        "title": "Contatti – Villa Belvedere",
        "description": "Contatta Villa Belvedere sul Monte Pisano: domande sull’olio extravergine biologico, sulla "
                       "storia della Villa o sull’oliveto.",
        "h1": "Contatti", "nav": "Contatti", "kicker": "Scrivici",
        "lead": "Siamo felici di rispondere alle tue domande.",
        "hero": "tramonto-giardino-belvedere", "hero_alt": "Tramonto dal giardino di Villa Belvedere sulla pianura di Pisa",
        "schema": "ContactPage",
        "body": CONTATTI,
    },
    "legal": {
        "title": "Note legali (Impressum)", "description": "Note legali e Impressum dell’Azienda Agricola Villa Belvedere di Corliano.",
        "h1": "Note legali", "nav": "Note legali", "body": LEGAL_PAGE,
    },
    "privacy": {
        "title": "Informativa sulla privacy", "description": "Informativa sul trattamento dei dati personali ai sensi del GDPR.",
        "h1": "Informativa sulla privacy", "nav": "Privacy", "body": PRIVACY_PAGE,
    },
    "sitemap": {
        "title": "Mappa del sito", "description": "Tutte le pagine del sito di Villa Belvedere in sintesi.",
        "h1": "Mappa del sito", "nav": "Mappa del sito", "body": "",
    },
}
