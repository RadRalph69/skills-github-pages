"""Deutsche Texte. Alle Texte sind Entwürfe und können frei angepasst werden."""
from config import LEGAL as L, LEGAL_DATE, FORM_PROVIDER as FP
from lib import (cta, cta_hint, cta_band, ki_row, testimonials, gallery, maps, photo, credits_list, fig, ph, link, section, split, h2, cards, portraits, facts, timeline, band,
                 table, note, calendar, btn, contact_form)

UI = {
    "float_cta": 'Schreib uns',
    "skip": "Zum Inhalt springen",
    "menu": "Menü",
    "nav_label": "Hauptnavigation",
    "lang_label": "Sprache",
    "breadcrumb": "Brotkrümelnavigation",
    "nav": {"home": "Home", "conte": "Öl des Grafen", "energia": "Öl, Energie des Lebens",
            "olivicoltori": "Die Ölbauern", "contatti": "Kontakt", "legal": "Impressum",
            "privacy": "Datenschutz", "sitemap": "Sitemap"},
    "footer_claim": "Biologisches natives Olivenöl extra aus den Olivenhainen des Monte Pisano, wo die Mezzadri um 1735 begannen, Olivenbäume zu pflanzen. Von der Ernte bis in die Flasche – alles auf unserem Hof.",
    "vat": "USt-IdNr. (P. IVA)",
    "footer_nav": "Seiten",
    "footer_legal": "Rechtliches",
    "info_only": "Diese Website dient ausschließlich der Information. Über diese Website werden keine Waren "
                 "verkauft und keine Verträge geschlossen.",
    "og_alt": "Olivenhain der Villa Belvedere am Monte Pisano bei Sonnenuntergang",
    "nf_title": "Seite nicht gefunden",
    "nf_text": "Die gesuchte Seite existiert nicht oder wurde verschoben.",
    "nf_link": "Zur Startseite",
}

MORE = "Weiterlesen"

# Kasten „Warum die harte Arbeit?“: steht auf der Startseite (erster Abschnitt unter dem Titelbild) und auf „Die Ölbauern“
VALORI = split(
        h2('Warum die harte Arbeit?', "valori", "Unser Warum")
        + '<div class="values"><div class="value"><h3>Olivenbäume brauchen Zuwendung</h3><p>Ein Olivenhain trägt nur, wenn ihn jemand Jahr für Jahr pflegt. Ohne Menschen überwuchern Brombeeren und Efeu die knorrigen Stämme. Wir schneiden sie frei, und die Bäume danken es: 2026 mit unserer ersten Ernte. Eine Symbiose, die glücklich macht.</p></div><div class="value"><h3>Die Bäume kämpfen um jede Frucht</h3><p>Ihre Wurzeln haben sich metertief in den steinigen Hang gebohrt. Das schmeckst du: fruchtig, mit Zitrus, frisch geschnittenem Gras und Artischocke, dazu eine leichte bis mittlere Schärfe. Damit es so bleibt, feilen wir an jedem Detail. Wir hören auf die Natur und auf erfahrene Fachleute.</p></div><div class="value"><h3>Wir begleiten die Bäume für eine Weile</h3><p>Unsere Olivenbäume haben eine lange Geschichte. Die Bauern, die sie unter Mühen gepflanzt und geerntet haben, kennen wir nicht. Wir würdigen ihre Arbeit, indem wir aus ihren Bäumen das bestmögliche Öl machen.</p></div></div>',
        fig("ralph-christina-olivo", "Ralph und Christina Striewski stehen unter einem alten Olivenbaum im Nachmittagslicht", "Unter einem unserer jahrhundertealten Olivenbäume"), rev=True)

HOME = (
    section(VALORI + '<p class="cta-hint">' + '<a class="btn" href="#voci" data-goatcounter-click="cta-home-warum-stimmen">Was andere über unser Öl sagen</a>' + "</p>",
            "section--cream", label="valori")
    + section(split(
        h2("Warum so wenig?", "perche", "Die Rettung der alten Bäume")
        + "<p>Zwischen den alten Stämmen wächst Gestrüpp. Wir schneiden die verwilderten Terrassen frei, Baum für Baum.</p>"
          "<p>2026 konnten wir erst rund 450 von 2.320 Bäumen ernten: 380 Liter, ungefähr eine Flasche pro Baum. "
          "Die übrigen folgen nach und nach.</p>"
          f"<p>{link('olivicoltori', 'Wer die Bäume zurückholt')}</p>",
        fig("dicembre-2026-pulizia", "Ein Mensch mit gelber Mütze schneidet im Olivenhain Gestrüpp und Sträucher frei", "Freischneiden im Olivenhain, Dezember 2026")),
        label="perche")
    + section(split(
        h2("Ein Hof, fünf Jahrhunderte, ein Öl", "intro", "Willkommen in der Villa Belvedere")
        + "<p>An den Hängen des Monte Pisano, zwischen Pisa und Lucca, liegt die Villa Belvedere di Corliano: ein altes toskanisches Bauernhaus aus Stein, umgeben von Oliventerrassen, die auf die Ebene und an klaren "
          "Tagen bis zum Meer blicken.</p>"
          "<p>Ab 1536 gehörte das Haus zu den Besitzungen der Grafen Agostini Fantini Venerosi della Seta. Um 1735 "
          "begannen die Halbpächter – die <em>Mezzadri</em> – den kahlen Hügel urbar zu machen und Olivenbäume zu pflanzen, jeden einzelnen geschützt durch ein halbmondförmiges Steinmäuerchen, die sogenannte „Lunetta“. Manche dieser Bäume sind heute rund "
          "300 Jahre alt.</p>"
          "<p>Heute pflegen wir den Olivenhain biologisch und pressen die Oliven in unserer eigenen Ölmühle: Von der Ernte bis in "
          "die Flasche geschieht alles hier – mit demselben Respekt vor dem Hügel.</p>"
          f"<p>{link('conte', 'Die Geschichte der Villa lesen')}</p>",
        fig("tramonto-giardino-belvedere", "Sonnenuntergang im Garten der Villa Belvedere: Pinien, Zypressen, eine Hängematte und die Sonne über der Ebene von Pisa und dem Meer",
            "Sonnenuntergang in unserem Garten, mit Blick über die Ebene von Pisa bis zum Meer")),
        "section--cream", label="intro")
    + '<section class="facts-band" aria-label="Villa Belvedere in Zahlen"><div class="wrap">'
    + facts([("1536", "Ursprung des Anwesens"), ("2.320", "Olivenbäume auf Trockenmauer-Terrassen"),
             ("135 m", "Höhe am Monte Pisano"), ("Bio", "zertifizierter ökologischer Anbau")])
    + "</div></section>"
    + section(
        h2("Drei Geschichten, ein Öl", "storie")
        + cards([
            ("conte", "corliano-frantoio-1901", "Historisches Foto der Ölmühle von Corliano aus dem Jahr 1901", "Öl des Grafen",
             "Fast 500 Jahre Geschichte: die Grafen della Seta, die Mezzadri, die Lunette und die Wiedergeburt der Villa."),
            ("energia", "olio-versato-2026", "Grüngoldenes Olivenöl fließt aus einer Flasche der Villa Belvedere auf einen weißen Teller", "Öl, Energie des Lebens",
             "Was ein biologisches natives Olivenöl extra mit vielen Polyphenolen besonders macht – einfach erklärt."),
            ("olivicoltori", "ralph-christina-collina", "Ralph und Christina Striewski auf einer Steinmauer, im Hintergrund der Hügel mit den Olivenbäumen", "Die Ölbauern",
             "Ralph und Christina Striewski: seit 2024 in Belvedere, mit den Händen in der Erde und dem Blick auf die Bäume."),
        ], MORE), label="storie")
    + section(
        h2("Stimmen zu unserem Öl", "voci", "Bewertungen")
        + '<p class="section-intro">Was Kenner, Freunde und Gäste über unser Öl sagen.</p>'
        + testimonials([('<p>Eine echte Überraschung ist für mich das Belvedere-Olivenöl von Ralph und Christina Striewski. Da ich mitbekommen habe, mit wieviel Ehrgeiz man hier zur Tat geschritten ist, war meine Erwartung auch an die erste 2026er Ernte schon hoch. Doch sie wurde übertroffen.</p><p>Das Öl ist in Bezug zur Stilistik grundsätzlich fruchtbetont und weist typische Aromanoten auf, die an Zitrus und frisch geschnittenes Gras erinnern. Im Geschmack ist es erstaunlich dicht, mit angenehmer Länge und einer delikaten Schärfe im Nachhall. Auf Anhieb ist den beiden hier ein Top-Olivenöl gelungen. Kompliment!</p>', 'Toni Wallner', 'Dipl.-Sommelier und Weinhändler · <a href="https://falstaff-weinhandel.de/" rel="noopener">falstaff-weinhandel.de</a>', None, None), ('<p>Ich hatte das Vergnügen, dieses native Olivenöl extra zu verkosten, und fand es wirklich ausgezeichnet. Es zeigt eine intensive, umhüllende Fruchtigkeit, geprägt von angenehmen Noten von Artischocke, begleitet von einer mittelstarken Schärfe, gut ausgewogen und harmonisch.</p><p>Am Gaumen ist es weich, rund und ausgewogen, mit einer angenehmen Länge, die seine sensorischen Eigenschaften unterstreicht. Es ist ein Öl, das die Typizität und Identität der toskanischen Landschaft voll zum Ausdruck bringt und die charakteristischen Merkmale der Öle vom Monte Pisano getreu widerspiegelt.</p><p>Ein Erzeugnis von großer Qualität, authentischer Ausdruck seiner Herkunft, das mit seinen Düften und Aromen von der toskanischen Tradition des Olivenanbaus erzählt.</p>', 'Nico Baroni', 'Agronom, Techniker und Experte für native und native extra Olivenöle', 'Aus dem Italienischen übersetzt', None), ('<p>Belvedere hat 2000 Jahre römisch-toskanische Geschichte. Als wir das Anwesen 1986 vom Grafen Agostini übernommen haben, war es ein Dornröschenschloss mit 2500 uralten Olivenbäumen, versteckt unter 10 Meter hohen Brombeerhecken. Nach Wiederherstellung des Olivenhains und Registrierung als Biobetrieb hat sich Belvedere zum Naturparadies entwickelt, mit Blick aufs Meer und auf die Inseln im toskanischen Archipel.</p><p>Das wunderbare Olivenöl von Belvedere hat in den letzten 160 Jahren von Palermo und London bis zur Weltausstellung in Paris 1867 viele Gold- und Silbermedaillen gewonnen. Unsere Familie und die vielen Freunde haben hier vierzig wunderschöne Jahre verbracht. Wir sind glücklich, mit Christina und Ralph Striewski die idealen Nachfolger zur Weiterführung der historischen Azienda gefunden zu haben.</p>', 'Simone und Rolf Freitag', 'Vorbesitzer von Belvedere · Dezember 2026', 'Die Medaillen erhielt im 19. Jahrhundert das Öl der Tenuta, nicht unser heutiges Öl.', 'rolf-freitag', 'Rolf Freitag')])
        + cta_hint('Möchtest du unser Öl kennenlernen?', 'Schreib uns', 'olio', 'home-stimmen'),
        "section--dark", label="voci")
    + band("oliveto-sera-pianura", "Der Olivenhain der Villa Belvedere im Abendlicht, mit Blick über die Ebene von Pisa bis zum Meer",
           "Von hier oben sieht man die Ebene, die einst Sumpf war, den Turm von Pisa – und am Abend das Meer, das golden wird.",
           "Villa Belvedere, Monte Pisano")
    + section(
        h2("Stimmungen aus Belvedere – Toskanischer Winter", "atmosfere", "Galerie")
        + '<p class="section-intro">Wintersonne über dem Hang, sattes Gras zwischen den Steinen, Kaktusfeigen zwischen den Olivenbäumen: ein paar Augenblicke aus dem Winter auf unserem Hügel.</p>'
        + gallery([('inverno-olivo-secolare', 'Ein alter Olivenbaum mit knorrigem Stamm am Hang, dahinter die Hügel des Monte Pisano', 'Alter Olivenbaum am Hang'), ('inverno-sole-oliveto', 'Die Wintersonne als Stern über dem Olivenhain, im Hintergrund die Ebene', 'Wintersonne über dem Hain'), ('fico-india-1', 'Rote Früchte des Feigenkaktus an einem Kaktusblatt, im Hintergrund unscharf der Olivenhain', 'Fico d’India im Winter'), ('inverno-roccia-muschio', 'Ein moosbewachsener Fels im grünen Gras zwischen alten Olivenbäumen', 'Moos und Fels zwischen den Bäumen'), ('inverno-sole-colline', 'Tiefe Wintersonne im Gegenlicht über den Olivenbäumen und den Hügeln', 'Tiefe Sonne über den Hügeln'), ('inverno-olivo-pietre', 'Ein Olivenbaum über Steinen und Gräsern vor tiefblauem Himmel', 'Olivenbaum vor blauem Himmel'), ('inverno-controluce-olivi', 'Gegenlicht am späten Nachmittag zwischen den Olivenbäumen, Blick in die Ebene', 'Nachmittag im Gegenlicht'), ('fico-india-3', 'Rote Kaktusfeigen auf den Blättern eines Feigenkaktus zwischen Olivenbäumen', 'Kaktusfeigen zwischen den Oliven'), ('inverno-cartello-caccia', 'Ein altes Schild „Divieto di caccia“ an einem Olivenstamm im Licht', 'Altes Jagdverbotsschild am Stamm'), ('inverno-olivo-roccia', 'Ein Olivenbaum hinter einem flachen Felsen im leuchtend grünen Wintergras', 'Grünes Wintergras'), ('inverno-olivo-pendio', 'Ein Olivenbaum über einem Felsen am Hang unter blauem Himmel', 'Olivenbaum über dem Felsen'), ('fico-india-4', 'Nahaufnahme reifer roter Kaktusfeigen in der Sonne', 'Kaktusfeigen in der Wintersonne')], 'Bild groß öffnen', "", more="Mehr Bilder ansehen"),
        "section--cream", label="atmosfere")
    + section(
        '<div class="cta-box">' + h2("Lern uns kennen", "visita")
        + "<p>Du hast Fragen zu unserem Öl, zur Geschichte der Villa oder zur Arbeit im Olivenhain? Schreib "
          "uns – wir antworten gern.</p>" + cta("Schreib uns", "olio", "home-ende") + "</div>",
        "section--cream", label="visita")
)

CONTE = (
    section(split(
        h2("Ein Bauernhaus auf den Hügeln von Pisa", "origini", "Die Anfänge")
        + '<p>Im Jahr 1536 war die Ebene von Pisa noch weitgehend sumpfig und stand zu manchen Jahreszeiten unter Wasser. Die Hügel des Monte Pisano waren vollständig abgeholzt und verlassen.</p><p>Um die Ebene und die Hügel wieder zu besiedeln, verpflichteten sich einige Familien des Pisaner Patriziats, christliche Arbeiter und Familien aus der Sklaverei in den sogenannten Barbareskenstaaten Nordafrikas freizukaufen. Sie waren bei Überfällen und Raubzügen an der toskanischen Küste verschleppt worden.</p><p>Die Grundbesitzer sorgten dafür, dass die Hügel bebaut werden konnten: Sie ließen ein Haus errichten und stellten die Geräte und das Vieh, die man zur Bewirtschaftung des Landes – des sogenannten Podere – und zur Ernährung seiner Bewohner brauchte. Im Gegenzug bewirtschafteten die Siedler das Land und teilten die Ernte zur Hälfte. So entstanden auf der Tenuta di Corliano 25 Höfe in der Ebene und am Hügel, insgesamt rund 200 Hektar.</p><p>Einer davon ist die Villa Belvedere: ein steinernes Bauernhaus mit Stall und Tenne, errichtet dort, wo sich der Blick ins Tal öffnet – daher sein Name, „schöne Aussicht“.</p>'
        + note('Diese historischen Informationen hat uns freundlicherweise der Conte Agostino Agostini Venerosi della Seta di Corliano zur Verfügung gestellt. Mehr Informationen über die Villa di Corliano: <a href="https://www.villadicorliano.it/en/home-english/" rel="noopener">villadicorliano.it</a>'),
        fig("oliveto-sera-pianura", "Alte Olivenbäume auf den Terrassen von Belvedere, im Hintergrund die Ebene von Pisa im Abendlicht", "Unser Olivenhain im Abendlicht, mit Blick über die Ebene nach Pisa")),
        label="origini")
    + section(
        h2("Fünf Jahrhunderte im Überblick", "cronologia", "Zeitleiste")
        + timeline([
            ('1536', 'Die Besiedlung', 'Um Ebene und abgeholzte Hügel wieder zu besiedeln, kaufen Familien des Pisaner Patriziats christliche Arbeiter und Familien frei, die von der toskanischen Küste in die Barbareskenstaaten verschleppt worden waren. Auf der Tenuta di Corliano entstehen 25 Höfe mit rund 200 Hektar – darunter die Villa Belvedere.'),
            ('1592', 'Die älteste Ansicht', 'Das älteste Bild der Villa di Corliano zeigt abgeholzte Hügel und um die Villa noch die mittelalterlichen Mauern der Burg.'),
            ("um 1735", "Vom kahlen Hügel zum Olivenhain", "Der Hügel ist noch kahl: Auf einer Ansicht der Villa di Corliano von 1755 sind noch keine Olivenhaine zu sehen. Die Mezzadri beginnen, ihn urbar zu machen und Olivenbäume zu pflanzen – die meisten gestützt von kleinen halbmondförmigen Steinmäuerchen, den „Lunette“. Einige dieser Bäume wachsen noch heute."),
            ('18.–20. Jh.', 'Die Zeit der Halbpacht', 'Die Ernte wird zur Hälfte zwischen Grundbesitzer und Bauernfamilie geteilt. Im Haus leben bis zu drei Generationen, die jeden Hof und jeden Baum beim Namen kennen.'),
            ('1865 – 1892', 'Prämiertes Öl', 'Das Öl der Tenuta Agostini Venerosi della Seta di Corliano wird auf Ausstellungen in Europa und Amerika ausgezeichnet – unter anderem in Wien, Philadelphia, Liverpool und Palermo.'),
            ("1964", "Das Ende einer Epoche", "Die Ländereien des Grafen Agostini Fantini Venerosi della Seta fallen an einen sardischen Bauunternehmer – ausgenommen die Villa di Corliano am Fuß des Monte Pisano, direkt unterhalb von Belvedere. Die Mezzadri verlassen Belvedere."),
            ("1964 – 1987", "Unklare Jahre", "Es folgen Jahre mit ungeklärten Besitzverhältnissen, in denen der Olivenhain nicht mehr wie früher gepflegt wird."),
            ("1987", "Die Wiedergeburt", "Der Münchner Unternehmer und Visionär Rolf Freitag erwirbt die Villa Belvedere und renoviert sie. Er bringt den Olivenhain auf Vordermann und setzt von Anfang an auf Bio: Nach drei Jahren Umstellung erhält er schon 2003 das Bio-Gütesiegel. 2013 schafft er eine moderne Mori-Ölmühle an, um Öl auf höchstem Niveau zu produzieren."),
            ("2024", "Ein neues Kapitel", "Ralph und Christina Striewski kaufen die Villa Belvedere und ihren Olivenhain – zusammen mit der Azienda Agricola Villa Belvedere di Corliano, der Bio-Zertifizierung und der eigenen Ölmühle."),
        ]),
        "section--cream", label="cronologia")
    + section(split(
        h2("Die Lunette: Olivenbäume auf einem kahlen Hügel", "lunette")
        + "<p>Um 1735 begannen die Mezzadri, den Hügel zu verwandeln. Der Hang war noch kahl, das zeigen die ältesten Ansichten der Villa di Corliano unten. Sie machten ihn von Hand urbar, lasen die Steine "
          "aus dem Boden und bauten mit genau diesen Steinen um jeden jungen Olivenbaum ein kleines halbmondförmiges "
          "Mäuerchen: die <em>Lunetta</em> (Halbmond). Sie hält Erde und Regenwasser am steilen Hang und schützt die "
          "Wurzeln.</p>"
          "<p>Die meisten unserer Olivenbäume stehen bis heute in ihrer Lunetta. Manche sind rund 300 Jahre alt: "
          "Diese Halbpächter haben sie gepflanzt – mit dem Gedanken an ihre Enkel.</p>"
          "<p>Der Tag folgte der Sonne. Im Frühjahr wurde geschnitten, im Sommer gehackt, im Herbst geerntet – mit "
          "langen Stangen schlug man die Zweige über ausgebreiteten Tüchern. Die Frauen versorgten Garten, Tiere und "
          "Haus; die Kinder sammelten die heruntergefallenen Oliven auf, eine nach der anderen. Die Hälfte der Ernte "
          "gehörte dem Grafen.</p>",
        fig("olivo-lunetta", "Ein alter Olivenbaum auf seiner Lunetta, dem halbmondförmigen Steinmäuerchen, im Nachmittagslicht", "Ein Olivenbaum in seiner Lunetta, dem halbmondförmigen Mäuerchen der Mezzadri"))
        + maps([('corliano-veduta-1592', 'Alte gemalte Ansicht der Villa di Corliano in einem ovalen Rahmen: die Villa mit Mauern, hohe Bäume und dahinter kahle Hügel', 'Das älteste Bild (1592): Die Hügel sind abgeholzt, um die Villa stehen noch die mittelalterlichen Mauern der Burg. Auffällig sind drei prächtige Schwarzkiefern (<em>Pinus nigra</em>, „pino larice“), aus deren Holz man Schiffe baute.', 'Mit freundlicher Genehmigung des Conte Agostino Agostini Venerosi della Seta di Corliano'), ('corliano-veduta-1755', 'Ovaler Kupferstich der Villa di Corliano mit Nebengebäuden, jungen Bäumen auf der Wiese davor und den Hügeln dahinter', 'Bild von 1755: Olivenhaine sind noch nicht zu sehen.', 'Mit freundlicher Genehmigung des Conte Agostino Agostini Venerosi della Seta di Corliano')], 'Bild groß öffnen')
        + ki_row('So könnte es damals ausgesehen haben', 'Von den Mezzadri in Belvedere gibt es keine Fotografien. Diese Bilder zeigen im Stil alter Fotografien, wie die Arbeit auf dem Hügel ausgesehen haben könnte.', [('ki-mezzadri-ernte', 'Nachempfundene Darstellung im Stil einer alten Sepia-Fotografie: eine Mezzadri-Familie erntet Oliven auf Tüchern, Männer auf Leitern mit langen Stangen, ein Esel mit Körben', 'Die Olivenernte'), ('ki-mezzadri-lunetta', 'Nachempfundene Darstellung im Stil einer alten Sepia-Fotografie: zwei Bauern bauen ein halbmondförmiges Trockenmäuerchen um einen jungen Olivenbaum', 'Der Bau einer Lunetta'), ('ki-mezzadri-famiglia', 'Nachempfundene Darstellung im Stil einer alten Sepia-Fotografie: Porträt einer Mezzadri-Familie aus drei Generationen vor einem steinernen Bauernhaus', 'Eine Mezzadri-Familie'), ('ki-mezzadri-frantoio', 'Nachempfundene Darstellung im Stil einer alten Sepia-Fotografie: Mezzadri schütten Oliven in das Mühlsteinbecken und stapeln Fiscoli auf der Presse in der alten Ölmühle von Corliano', 'In der Ölmühle von Corliano')], 'KI-generierte Darstellung, keine historische Aufnahme', 'Bild groß öffnen'),
        "section--dark", label="lunette")
    + section(split(
        h2("Von der Ölmühle des Grafen zur eigenen Ölmühle", "frantoio")
        + "<p>Jahrhundertelang wanderten die Oliven aus Belvedere in Körben ins Tal, zur Ölmühle des Grafen in Corliano: ein "
          "großer Raum aus Stein, in dem ein Mühlstein aus Granit die Früchte zu Brei zermahlte, der dann auf Matten "
          "gepresst wurde. Das Öl ruhte in Tonkrügen; ein Teil ging an den Grafen, der Rest blieb der Familie auf dem "
          "Hof – das ganze Jahr über Nahrung, Medizin und Licht.</p>"
          "<p>1964 endete die Halbpacht in Belvedere, und die Mezzadri verließen das Haus. Nach Jahren mit unklaren "
          "Besitzverhältnissen kaufte Rolf Freitag 1987 das Anwesen, restaurierte es sorgfältig und machte den "
          "Olivenhain wieder produktiv. Von ihm haben wir 2024 nicht nur die Villa Belvedere und den Olivenhain übernommen, sondern auch "
          "die Azienda Agricola Villa Belvedere di Corliano mit Bio-Zertifizierung und <strong>eigener Ölmühle</strong>.</p>"
          "<p>Deshalb findet heute der gesamte Weg – von der Ernte bis in die Flasche – bei uns auf dem Grundstück statt.</p>"
          f"<p>{link('olivicoltori', 'Wer sich heute um die Bäume kümmert')}</p>",
        photo("corliano-frantoio-1901", "Historisches Foto der Ölmühle von Corliano aus dem Jahr 1901", "Die Ölmühle von Corliano im Jahr 1901 – heute zu besichtigen"),
        rev=True), label="frantoio")
    + section(
        h2('Ausgezeichnet auf den Ausstellungen des 19. Jahrhunderts', "premi", 'Prämiert')
        + '<p>Das Olivenöl vom Monte Pisano hatte schon im 19. Jahrhundert einen Namen. Zwischen 1865 und 1892 wurde das Öl der Tenuta Agostini Venerosi della Seta di Corliano – zu der damals auch die Olivenhaine von Belvedere gehörten – auf Ausstellungen in Europa und Amerika ausgezeichnet, darunter die Weltausstellungen in Wien und Philadelphia.</p><p>Gemalte Tafeln erinnern bis heute an diese Erfolge. Wir zeigen sie mit freundlicher Genehmigung des Conte Agostino Agostini Venerosi della Seta di Corliano.</p>'
        + gallery([('premio-1865-dublino', 'Gemalte Tafel: „1865 Esposizione di Dublino – premiato con menzione onorevole“', '1865 · Dublin – Ehrende Erwähnung'), ('premio-1868-pisa-livorno', 'Gemalte Tafel: „1868 Esposizione di Pisa e Livorno – premiato con medaglia di bronzo“', '1868 · Pisa und Livorno – Bronzemedaille'), ('premio-1873-vienna', 'Gemalte Tafel: „1873 Esposizione di Vienna – premiato con medaglia di bronzo“', '1873 · Wien – Bronzemedaille'), ('premio-1876-filadelfia', 'Gemalte Tafel: „1876 Esposizione di Filadelfia – premiato con medaglia di bronzo“', '1876 · Philadelphia – Bronzemedaille'), ('premio-1886-liverpool', 'Gemalte Tafel: „1886 Esposizione di Liverpool – premiato con medaglia d’oro“', '1886 · Liverpool – Goldmedaille'), ('premio-1886-parigi', 'Gemalte Tafel: „1886 Esposizione di Parigi – premiato con gran diploma“', '1886 · Paris – Großes Diplom'), ('premio-1892-palermo', 'Gemalte Tafel: „1892 Esposizione di Palermo – premiato con medaglia d’oro“', '1892 · Palermo – Goldmedaille')], 'Bild groß öffnen', 'Fotos der historischen Tafeln mit freundlicher Genehmigung des Conte Agostino Agostini Venerosi della Seta di Corliano', "gallery--wide")
        + note('Die Auszeichnungen galten dem Öl der Tenuta Agostini Venerosi della Seta di Corliano im 19. Jahrhundert, nicht unserem heutigen Öl. Die Tenuta Agostini Venerosi della Seta di Corliano heute – mit dem Restaurant <a href="https://www.ussero.com/osteria/" rel="noopener">L’Osteria dell’Ussero „da Antonio“</a>.'),
        "section--dark", label="premi")
    + section(split(
        h2("Die Villa di Corliano", "corliano", "Am Fuß des Monte Pisano")
        + "<p>Direkt unterhalb von Belvedere, am Fuß des Monte Pisano, liegt die Villa di Corliano, der Sitz der "
          "Grafen Agostini Fantini Venerosi della Seta. 1964 war sie der einzige Teil ihrer Besitzungen, der nicht an "
          "den sardischen Bauunternehmer ging.</p>"
          "<p>Zur Villa gehört auch die alte Ölmühle des Grafen, in der jahrhundertelang die Oliven des Hügels gepresst "
          "wurden – auch die aus Belvedere. Sie kann noch heute besichtigt werden.</p>",
        photo("corliano-facciata", "Fassade der Villa di Corliano am Fuß des Monte Pisano", "Die Villa di Corliano"))
        + maps([("corliano-mappa-tenuta", "Historische kolorierte Karte des Guts Corliano mit Höfen und Grenzen", "Das Gut Corliano auf einer historischen Karte"), ("corliano-mappa-parco", "Historischer Plan des Parks der Villa Agostini Venerosi della Seta in Corliano", "Der Park der Villa Agostini Venerosi della Seta in Corliano")], "Karte groß öffnen"),
        "section--cream", label="corliano")
    + section(split(
        h2('Der Mythos der Venilia, Nymphe der Quellwasser', "venilia", 'Mythen und Legenden von Corliano')
        + '<p>Vergil und Ovid erzählen, dass Venilia die Nymphe der Quellwasser war, Schwester der Amata und Gattin des Faunus, mit dem sie drei Kinder hatte: Turnus, Juturna und Canens.</p><p>Turnus, König der Rutuler, war der glücklose Held, dem König Latinus seine Tochter Lavinia versprochen hatte; noch vor der Hochzeit wurde er von Aeneas getötet. <em>Rutulus</em> ist ein etruskischer Name und bedeutet „rot“ oder „zinnoberrot“; Turnus wurde im Griechischen mit <em>Tyrrhenos</em> wiedergegeben.</p><p>Andere Mythographen sehen in Venilia die Nymphe und Gattin des Neptun, des Gottes der Meere, und setzen sie mit Diana gleich, der Göttin der Wälder.</p><p>Karl-Ludwig Elvers (Universität Bochum) vertritt die Ansicht, dass <em>Venulei</em> eine Variante von <em>Venilii</em> ist – den Nachkommen der Nymphe Venilia. Der deutsche Religionshistoriker und Altphilologe Walter Friedrich Otto (1874–1958) sieht in ihr die Familiengottheit des etruskischen Geschlechts der Venulei.</p><p>Die Ursprünge von Corliano reichen in die Römerzeit und zur <em>gens Venuleia</em> zurück. Sie soll entlang der Via Aemilia Scauri, nahe den Quellen des Aquädukts von Caldaccoli, einen Tempel für die Nymphe Venilia errichtet haben.</p>',
        fig('venilia-corliano', 'Stimmungsvolle Collage: die Villa di Corliano vor dem bewaldeten Hügel, im Vordergrund die Statue des Faunus mit der Flöte und die Gestalt einer Nymphe', 'Der Mythos von Venilia und Faunus in Corliano<br><small class="credit">Mit freundlicher Genehmigung des Conte Agostino Agostini Venerosi della Seta di Corliano</small>'))
        + split(
        '<h3>' + 'Die Kräfte des Ortes und San Torpè' + '</h3>' + '<p>Seit jeher sollen an diesem Ort alte Kräfte gebündelt sein. Manche Vermutungen verbinden sie mit einer uralten vulkanischen Warmquelle (<em>caldana</em>), die bis heute sichtbar ist und einen starken natürlichen Elektromagnetismus erzeugen soll: positive Kräfte, die sich Respekt verschaffen und – launisch, wie sie sind – auch strafen, wer den Ort nicht achtet. Dazu gehört ein uralter Mythos über das Wasser, nach dem es eine besondere Fähigkeit besitzt: ein Gedächtnis. In jüngerer Zeit vertrat Masaru Emoto diese Theorie; er war überzeugt, dass Wasser ein Gedächtnis habe und menschliche Gedanken und Gefühle in ihm bewahrt werden könnten.</p><p>Der Mythos der Venilia soll auch mit der Legende des heiligen Torpè verbunden sein – <em>Gaius Silvius Torpetius</em>, auch Torpete, Torpes oder Tropez genannt (? – Pisa, 29. April 68). Der Patrizier und Befehlshaber der kaiserlichen Garde Neros, erster christlicher Märtyrer Pisas, ist Schutzpatron der Seeleute, von Saint-Tropez und von Pisa. Der Legende nach bekehrte ihn der Einsiedler Antoninus von Lucca, der auf dem Hügel hinter Corliano lebte, und taufte ihn an der <em>fons vulgo</em> beim Romitorio di Corliano. Im Jahr 68 n. Chr. wurde er auf Befehl Kaiser Neros enthauptet.</p><p>Eine alte kirchliche Überlieferung verortete den Ort seiner Bekehrung auf den Monti Pisani hinter Corliano. Seitdem, so heißt es, ließen die wundertätig gewordenen Quellen jungen Müttern die Milch einschießen: Ihre milchfördernde Kraft, für die sie bis heute bekannt sind, verdankten sie der Taufe des heiligen Torpè.</p>',
        fig('venilia-nettuno', 'Wandgemälde im Großen Saal der Villa di Corliano: Neptun mit dem Dreizack und eine Nymphe auf einem Meereswagen, umgeben von Tritonen, Nereiden und Delfinen', 'Neptun und seine Gattin auf dem Meereswagen – nach manchen Mythographen Venilia. Wandgemälde im Großen Saal der Villa di Corliano<br><small class="credit">Mit freundlicher Genehmigung des Conte Agostino Agostini Venerosi della Seta di Corliano</small>'), rev=True)
        + note('Text: Conte Agostino Agostini Venerosi della Seta di Corliano – herzlichen Dank! Es handelt sich um Mythen, Legenden und Überlieferungen des Ortes, nicht um historisch gesicherte Tatsachen. Mehr Informationen über die Villa di Corliano: <a href="https://www.villadicorliano.it/en/home-english/" rel="noopener">villadicorliano.it</a>'),
        "section--dark", label="venilia")
    + band("oliveto-sera-cielo", "Olivenbäume von Belvedere unter einem wolkigen Abendhimmel, im Hintergrund das Tal Richtung Pisa",
           "Ein Olivenbaum gehört nicht dem, der ihn pflanzt, sondern denen, die nach ihm kommen.", "Toskanisches Bauernsprichwort")
    + cta_band('Neugierig auf mehr?', 'contatto-storia', 'Fünf Jahrhunderte Geschichte in einem Öl: Möchtest du mehr über Belvedere, Corliano und unser Öl erfahren? Wir erzählen gern.', cta('Kontakt aufnehmen', 'storia', 'conte-ende'))
)

ENERGIA = (
    section(split(
        h2("Was ist ein natives Olivenöl extra?", "evo", "Die Grundlagen")
        + "<p>Natives Olivenöl extra – auf Italienisch „olio extravergine“ – ist der Saft der Olive, gewonnen <strong>ausschließlich "
          "mit mechanischen Verfahren</strong>: Die Oliven werden gewaschen, gemahlen, gerührt und getrennt – ohne "
          "Lösungsmittel und ohne Raffination. Das EU-Recht unterscheidet mehrere Güteklassen für Olivenöl; „nativ extra“ ist die oberste.</p>"
          "<p>Das gilt für jedes Öl dieser Kategorie: Um „nativ extra“ heißen zu dürfen, muss es genaue chemische Grenzwerte einhalten und die Prüfung "
          "durch ein Verkostungspanel bestehen. Vorgeschrieben sind eine wahrnehmbare Fruchtigkeit und <strong>keine "
          "sensorischen Fehler</strong>.</p>",
        fig("olio-versato-2026", "Grüngoldenes Olivenöl fließt aus einer Flasche auf einen weißen Teller", "Die grüngoldene Farbe unseres neuen Öls 2026")),
        label="evo")
    + section(
        h2("Die gesetzlichen Kennwerte", "parametri")
        + table("Ausgewählte Analysewerte der Probe Ernte 2026 und Grenzwerte für die Kategorie „nativ extra“ (Delegierte Verordnung (EU) 2022/2104)",
                ["Parameter", "Grenzwert nativ extra", "Probe Ernte 2026"],
                [["Freie Säure (Ölsäure)", "≤ 0,80 %", "0,35 %"],
                 ["Peroxidzahl", "≤ 20 mEq O₂/kg", "7,6 mEq O₂/kg"],
                 ["K232", "≤ 2,50", "<span class=\"pending\">folgt</span>"],
                 ["K270", "≤ 0,22", "<span class=\"pending\">folgt</span>"],
                 ["Median der Fehler", "= 0", "<span class=\"pending\">folgt</span>"],
                 ["Median der Fruchtigkeit", "> 0", "<span class=\"pending\">folgt</span>"],
                 ["Polyphenole gesamt", "kein gesetzlicher Grenzwert", "<strong>378 mg/kg</strong>"]],
                "Prüfbericht Nr. 2026-7563 vom 23.10.2026, Enolab Service S.r.l., Capannoli (PI); Probe aus der Ernte vom 3. Oktober 2026. Gesamtpolyphenole berechnet als Gallussäure. Für die vollständige Einstufung fehlen noch K232, K270 und die Panelverkostung; diese Werte stehen noch aus. Die Tabelle lässt sich auf schmalen Bildschirmen seitlich scrollen.")
        + cta_hint('Den vollständigen Laborbericht senden wir dir gern zu.', 'Laborbericht anfragen', 'olio', 'energia-labor'),
        "section--cream", label="parametri")
    + section(split(
        h2("Polyphenole: die Kraft des Öls", "polifenoli", "Das Herz der Qualität")
        + "<p>Polyphenole sind natürliche Stoffe, die der Olivenbaum bildet, um seine Früchte zu schützen. Im nativen "
          "Olivenöl extra finden sich Dutzende davon; die bekanntesten sind <strong>Hydroxytyrosol</strong>, "
          "<strong>Tyrosol</strong>, <strong>Oleuropein</strong> (in seinen Abbauformen), <strong>Oleocanthal</strong> "
          "und <strong>Oleacein</strong>.</p>"
          "<p>Sie geben dem Öl seine <strong>bitteren</strong> und <strong>scharfen</strong> Noten: Das Kratzen im Hals "
          "nach dem Probieren geht vor allem auf das Oleocanthal zurück. Ein polyphenolreiches Öl ist außerdem "
          "stabiler: Es oxidiert langsamer und bewahrt seine Aromen länger.</p>"
          "<p>Wie viele Polyphenole ein Öl enthält, hängt von Sorte, Reifegrad, Klima und vor allem von der "
          "Verarbeitung ab. Deshalb ernten wir früh und verarbeiten die Oliven innerhalb weniger Stunden in unserer eigenen Ölmühle, nur wenige Schritte vom Hain entfernt.</p>",
        photo("ulivo-olive-mature-2026", "Reife, dunkle Oliven an den Zweigen eines Olivenbaums in Belvedere", "Reife Oliven am Baum, Ernte 2026"),
        rev=True), label="polifenoli")
    + section(
        h2("Was die Wissenschaft sagt – und was das Gesetz erlaubt", "claim")
        + note("<p class='claim-flag'><strong>Allgemeine Information.</strong> Für die Ernte 2026 verwenden wir die folgende Angabe nicht.</p>"
               "<p><strong>Zugelassene gesundheitsbezogene Angabe (Verordnung (EU) Nr. 432/2012):</strong> „Olivenöl-"
               "Polyphenole tragen dazu bei, die Blutfette vor oxidativem Stress zu schützen.“ Die positive Wirkung "
               "stellt sich bei einer täglichen Aufnahme von 20 g Olivenöl ein.</p>"
               "<p>Die Angabe darf nur für Olivenöl verwendet werden, das <strong>mindestens 5 mg Hydroxytyrosol und "
               "dessen Derivate je 20 g</strong> Öl enthält (entspricht 250 mg/kg). "
               f"Unser Öl enthält 378 mg/kg Polyphenole gesamt. Maßgeblich für diese Angabe ist jedoch der Gehalt an Hydroxytyrosol und dessen Derivaten, der eine eigene Analyse erfordert. Sie ist in Arbeit – bis das Ergebnis vorliegt, nehmen wir diese Angabe für unser Öl nicht in Anspruch.</p>",
               "note note--claim")
        + "<p>Natives Olivenöl extra ist ein zentraler Bestandteil der Mittelmeerküche. Es besteht zum größten Teil aus "
          "<strong>Ölsäure</strong>, einer einfach ungesättigten Fettsäure, und enthält von Natur aus <strong>Vitamin E</strong> "
          "(Tocopherole), <strong>Squalen</strong> sowie <strong>Farbstoffe</strong> wie Chlorophylle und Carotinoide.</p>"
          + '<p class="fineprint">Die Informationen auf dieser Seite sind allgemeiner Natur und ersetzen keine ärztliche '
            "oder ernährungswissenschaftliche Beratung. Eine abwechslungsreiche, ausgewogene Ernährung und eine gesunde "
            "Lebensweise sind wichtig.</p>",
        "section--cream", label="claim")
    + section(split(
        h2("Bio – vom Baum bis ins Öl", "bio", "Unsere Arbeitsweise")
        + "<ul class='ticks'>"
          "<li><strong>Ökologischer Landbau</strong> nach Verordnung (EU) 2018/848: keine chemischen Herbizide, keine "
          "synthetischen Dünger; Begrünung, Gründüngung und behutsamer Schnitt.</li>"
          f"<li><strong>Kontrollstelle:</strong> {L['bio_body']} – Code {L['bio_code']}, Herkunft: {L['bio_origin']}.</li>"
          "<li><strong>Frühe Ernte</strong> zwischen Oktober und Anfang November, wenn die Oliven beginnen, ihre Farbe zu wechseln.</li>"
          "<li><strong>Von Hand oder mit Erntekämmen</strong>, auf Netzen: Keine Olive wird vom Boden aufgelesen.</li>"
          "<li><strong>Verarbeitung innerhalb weniger Stunden in unserer hofeigenen Ölmühle</strong> mit Kaltextraktion "
          "(unter 27 °C): von der Ernte bis in die Flasche alles auf unserem Hof.</li>"
          "<li><strong>Lagerung</strong> in Edelstahltanks unter Schutzgas, geschützt vor Licht und Wärme.</li>"
          "</ul>"
          "<p>Sorten in unserem Hain: vor allem <strong>Frantoio</strong> und <strong>Leccino</strong>, dazu einige <strong>Moraiolo</strong> – die klassischen Sorten der Toskana.</p>",
        photo("raccolta-2026-reti", "Zwei Menschen mit Erntekämmen auf Netzen unter den Olivenbäumen von Belvedere", "Die Ernte 2026: Netze, Erntekämme und viele Hände")),
        label="bio")
    + section(
        h2("Woran man ein großes Öl erkennt", "assaggio", "Die Verkostung")
        + '<div class="trio">'
          "<div><h3>Fruchtig</h3><p>Duft nach frischer Olive, geschnittenem Gras, Artischocke, grüner Mandel, Tomate. "
          "Am „grünen“ Fruchtton erkennt man die frühe Ernte.</p></div>"
          "<div><h3>Bitter</h3><p>Eine bittere Note auf der Zunge ist ein Qualitätsmerkmal, kein Fehler: Sie zeigt "
          "gesunde, polyphenolreiche Oliven.</p></div>"
          "<div><h3>Scharf</h3><p>Das Kratzen im Hals, manchmal mit einem kleinen Hustenreiz, ist das Zeichen des "
          "Oleocanthals. Je intensiver, desto jünger und lebendiger das Öl.</p></div>"
          "</div>"
          "<p><strong>Aufbewahrung:</strong> dunkel, kühl (14–18 °C) und gut verschlossen. Olivenöl wird mit der Zeit "
          "nicht besser: Am besten genießt man es innerhalb von 12–18 Monaten nach der Pressung.</p>"
          "<p><strong>In der Küche:</strong> roh auf geröstetem Brot, Hülsenfrüchten, Gemüse und toskanischen Suppen – "
          "aber auch zum Kochen, denn dank seiner Antioxidantien verträgt natives Olivenöl extra Hitze gut.</p>",
        "section--dark", label="assaggio")
    + cta_band('Fragen zu unserem Öl?', 'domande', 'Zu Ernte, Sorten, Verkostung oder Laborwerten – wir antworten gern und erzählen dir mehr über das Öl von Belvedere.', cta('Frage stellen', 'olio', 'energia-ende'))
)

OLIVICOLTORI = (
    section(split(
        h2("Ralph und Christina Striewski", "noi", "Wer wir sind")
        + "<p>Olivenbauern zu werden, war nie unser Plan. Ralph ist 41 Jahre lang geflogen – von 1981 bis 2022 als "
          "Pilot bei der Lufthansa, zuletzt als Kapitän auf dem Airbus A350. Christina ist Modedesignerin: Von 2013 bis "
          "2021 haben wir gemeinsam unsere Modefirma Arcanum Fashion geführt, die glänzende Mode produzierte "
          "(<a href='https://www.instagram.com/vanilla.pearl/' rel='noopener'>Christina auf Instagram</a>).</p>"
          "<p>Doch anscheinend haben uns die Olivenbäume gerufen. Nach dem ersten Gespräch und dem ersten Besuch auf "
          "der Villa Belvedere war uns sofort klar, dass dies unser Ort werden würde. Alles Weitere war Organisation – "
          "und seit dem Kauf 2024 jede Menge Arbeit und eine ganz neue Materie, die wir lernen.</p>"
          "<p>Wir sind keine geborenen Landwirte: Wir haben gelernt – und lernen jeden Tag – von den Nachbarn, von denen, "
          "die den Hain vor uns gepflegt haben, und von den Bäumen selbst. Mit ihnen führen wir eine Arbeit fort, die vor "
          "fast 300 Jahren begann, als die Mezzadri die ersten Olivenbäume pflanzten.</p>",
        fig("ralph-christina-lunetta", "Ralph und Christina Striewski sitzen lachend auf einer Lunetta unter einem alten Olivenbaum", "Ralph und Christina in ihrem Olivenhain")),
        label="noi")
    + section(VALORI, "section--cream", label="valori")
    + section(
        h2("Ein Jahr im Olivenhain", "anno", "Der Kalender")
        + calendar([
            ("Januar – März", "Schnitt", "Wir lichten die Kronen aus, damit Licht und Luft in den Baum gelangen. Alte, vernachlässigte Bäume bekommen die Potatura di riforma, einen Verjüngungsschnitt, damit sie neu austreiben und wieder tragen."),
            ("April – Mai", "Blüte", "Die Bäume bedecken sich mit kleinen weißen Blüten – die empfindlichste Zeit."),
            ("Juni – August", "Fruchtansatz", "Die Früchte bilden sich und wachsen; wir kümmern uns um Boden und Mauern."),
            ("September", "Warten", "Wir beobachten die Reife und bereiten Netze, Kisten und Werkzeug vor."),
            ("Oktober – November", "Ernte und Pressung", "Wir ernten bei der Farbumstellung und pressen die Oliven noch am selben Tag in unserer eigenen Ölmühle.", "raccolta-2026-pendio", "Ernte 2026 am steilen Hang: ein Mensch mit Erntekamm auf den ausgelegten Netzen unter den Olivenbäumen"),
            ("Dezember", "Freischneiden und neues Öl", "Wir befreien verwilderte Terrassen von Sträuchern und Büschen und machen die Lunette wieder sichtbar. Abends probieren wir das neue Öl.", "dicembre-2026-pulizia", "Dezember 2026: Ein Mensch mit gelber Mütze schneidet im Olivenhain Gestrüpp und Sträucher frei"),
        ])
        + gallery([('dicembre-2026-oliveto', 'Zwischen zwei alten Olivenstämmen hindurch: ein Mensch schneidet weiter oben am Hang Gestrüpp frei', 'Der verwilderte Hang'), ('dicembre-2026-sega', 'Ein Mensch mit Säge räumt Äste und Sträucher zwischen den Olivenbäumen', 'Säge und Geduld'), ('dicembre-2026-macchia', 'Ein Mensch in Warnkleidung verschwindet fast im dichten Buschwerk am Hang', 'Mitten in der Macchia'), ('dicembre-2026-motosega', 'Ein Mensch in Warnkleidung kniet mit der Motorsäge im Unterholz', 'Mit der Motorsäge'), ('dicembre-2026-insieme', 'Zwei Menschen ziehen gemeinsam einen Busch aus dem Hang unter den Olivenbäumen', 'Gemeinsam anpacken'), ('dicembre-2026-ramaglie', 'Ein Mensch in Warnkleidung kniet zwischen jungen Stämmen und räumt abgeschnittene Äste zusammen', 'Äste aufräumen')], 'Bild groß öffnen', 'Freischneiden im Olivenhain, Dezember 2026')
        + cta_hint('Erlebe die Ernte 2027 mit – sprich uns an.', 'Ernte miterleben', 'visita', 'olivicoltori-ernte'),
        "section--dark", label="anno")
    + section(split(
        h2("Die Olivenbäume von Belvedere", "olivi")
        + f"<p>Unser Olivenhain umfasst 2.320 Bäume auf ca. 7,5 Hektar Terrassen, zwischen 100 und "
          f"160 Metern Höhe. Manche Bäume sind ca. 300 Jahre alt: Die Mezzadri haben sie in "
          "ihre Lunette gepflanzt, und sie werden noch Früchte tragen, wenn wir längst nicht mehr hier sind.</p>"
          "<p>Als wir 2024 die Villa Belvedere und ihren Olivenhain kauften, war – und ist immer noch – einiges zu tun, damit wir alle Bäume "
          "wieder abernten können. Mit der Azienda Agricola Villa Belvedere di Corliano haben wir auch die "
          "Bio-Zertifizierung und die eigene Ölmühle übernommen. Deshalb findet der gesamte Prozess – vom Ernten bis in "
          "die Flasche – bei uns auf dem Grundstück statt.</p>"
          f"<p>{link('energia', 'Die Eigenschaften unseres Öls entdecken')}</p>",
        photo("raccolta-2026-albero", "Ein Mensch erntet mit einem Erntekamm Oliven auf ausgelegte Netze unter einem Olivenbaum", "Ernte 2026 unter einem alten Olivenbaum"),
        rev=True), label="olivi")
    + cta_band('Besuch uns im Olivenhain', 'visita-oliveto', 'Nach Absprache zeigen wir dir die Lunette, die alten Bäume und unsere Ölmühle.', cta('Besuch vereinbaren', 'visita', 'olivicoltori-ende'))
)

FORM = {
    "name": "Vor- und Nachname", "email": "E-Mail", "topic": "Thema",
    "topics": ["Informationen zum Öl", "Vom neuen Öl erfahren", "Geschichte der Villa", "Besuch im Olivenhain", "Presse und Medien", "Sonstiges"],
    "message": "Nachricht",
    "news": "Ja, schreibt mir eine E-Mail, wenn es Neuigkeiten zum neuen Öl gibt. Meine Einwilligung kann ich jederzeit widerrufen.",
    "privacy": "Was mit deinen Angaben geschieht, steht in unserer {link}.", "newtab": "(öffnet in neuem Tab)",
    "privacy_link": "Datenschutzerklärung", "send": "Nachricht senden", "required": "Pflichtfelder",
    "ok": "Vielen Dank! Deine Nachricht wurde gesendet. Wir melden uns so bald wie möglich.",
    "err": "Leider ist ein Fehler aufgetreten. Bitte versuch es erneut oder schreib uns direkt per E-Mail.",
    "sending": "Wird gesendet …", "hp": "Dieses Feld bitte leer lassen",
}

CONTATTI = section(
    '<div class="contact-grid"><div class="prose">'
    + h2("Schreib uns", "scrivici")
    + "<p>Du hast Fragen zu unserem Öl, zur Geschichte der Villa Belvedere oder zur Arbeit im Olivenhain? Du "
      "möchtest uns persönlich kennenlernen? Nutze das Formular oder schreib uns eine E-Mail.</p>"
    + note("Das Formular ist ausschließlich für Fragen und Informationen gedacht. Über diese Website werden keine "
           "Bestellungen angenommen und keine Verträge geschlossen.")
    + f"<h3>Direkter Kontakt</h3><address>{L['company']}<br>{L['street']}<br>{L['zip_city']}<br>Italien<br>"
      f"Tel.: <a href=\"tel:{L['phone'].replace(' ', '')}\">{L['phone']}</a><br>E-Mail: <a href=\"mailto:{L['email']}\">{L['email']}</a></address>"
    + "<h3>Anfahrt</h3><p>Die Villa Belvedere liegt an den Hängen des Monte Pisano bei San Giuliano Terme, "
      "unweit von Pisa. Eine Wegbeschreibung schicken wir dir gern auf Anfrage. Bitte melde dich vor einem "
      "Besuch bei uns: Der Olivenhain ist ein Arbeitsort.</p>"
    + "</div>"
    + contact_form(FORM, "de")
    + "</div>", label="scrivici")

LEGAL_PAGE = section(
    '<div class="prose legal">'
    + "<h2>Angaben gemäß § 5 DDG</h2>"
    + f"<p><strong>{L['company']}</strong><br>Inhaber: {L['owner']}<br>Rechtsform: {L['legal_form']} (Einzelunternehmen)<br>{L['street']}<br>{L['zip_city']}<br>Italien</p>"
    + f"<h3>Kontakt</h3><p>Telefon: <a href='tel:{L['phone'].replace(' ', '')}'>{L['phone']}</a><br>E-Mail: <a href='mailto:{L['email']}'>{L['email']}</a><br>PEC (zertifizierte E-Mail): <a href='mailto:{L['pec']}'>{L['pec']}</a></p>"
    + f"<h3>Steuer- und Registerangaben</h3><p>Umsatzsteuer-Identifikationsnummer (Partita IVA): IT {L['vat']}<br>"
      f"Steuernummer (Codice fiscale): {L['tax_code']}<br>Registereintrag: {L['register']}, {L['rea']}</p>"
    + f"<h3>Öko-Kontrollstelle</h3><p>{L['bio_body']}<br>Code: {L['bio_code']}<br>Herkunftsangabe: {L['bio_origin']}</p>"
    + f"<h3>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h3><p>{L['content_responsible']}, {L['street']}, {L['zip_city']}, Italien</p>"
    + "<h3>Charakter dieser Website</h3><p>Diese Website dient ausschließlich der Information und der Vorstellung "
      "unseres Betriebs. Es werden keine Waren angeboten, keine Preise genannt und keine Fernabsatzverträge "
      "geschlossen.</p>"
    + "<h3>Verbraucherstreitbeilegung</h3><p>Wir sind nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren "
      "vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>"
    + "<h3>Hinweis</h3><p>Die Informationen zu den Eigenschaften von Olivenöl sind allgemeiner Natur und stellen keine medizinische Beratung dar.</p>"
    + "<h3>Fotonachweise</h3>" + credits_list("de") + "<h3>Urheberrecht</h3><p>Die Texte, Bilder und Grafiken dieser Website unterliegen dem "
      "Urheberrecht. Jede Verwertung außerhalb der Grenzen des Urheberrechts bedarf unserer schriftlichen "
      "Zustimmung.</p>"
      "<p>Die Illustrationen von Personen und Landschaften sind digital erstellt und teilweise mit künstlicher "
      f"Intelligenz erzeugt; die dargestellten Personen sind fiktiv.</p>"
      "<p>Schrift: Cormorant Garamond (SIL Open Font License 1.1), lokal eingebunden.</p>"
    + f"<p class='fineprint'>Stand: {LEGAL_DATE['de']}</p>"
    + "</div>")

PRIVACY_PAGE = section(
    '<div class="prose legal">'
    + "<h2>1. Verantwortlicher</h2>"
    + f"<p>{L['company']}, {L['owner']}, {L['street']}, {L['zip_city']}, Italien – E-Mail: {L['email']}, "
      f"Telefon: {L['phone']}.</p>"
    + "<h2>2. Auf einen Blick</h2><p>Diese Website verwendet keine Cookies, "
      "keine Werbung, keine Social-Media-Plugins, keine Karten und keine Schriftarten von Drittanbietern. Die "
      "Schriften werden von unserem eigenen Server geladen. Personenbezogene Daten verarbeiten wir nur, soweit "
      "dies für die Bereitstellung der Website technisch nötig ist oder wenn du uns kontaktierst. Für eine Besucherstatistik ohne Cookies nutzen wir GoatCounter; IP-Adressen werden dabei nicht gespeichert (siehe Punkt 4).</p>"
    + "<h2>3. Hosting und Server-Logfiles</h2><p>Diese Website wird bei GitHub Pages gehostet, einem Dienst der "
      "GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA. Beim Aufruf der Website "
      "werden automatisch technische Daten erfasst (IP-Adresse, Datum und Uhrzeit, aufgerufene Seite, Browser, "
      "Betriebssystem, Referrer-URL). Diese Daten dienen dem sicheren und stabilen Betrieb der Website.</p>"
      "<p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an einer sicheren und "
      "effizienten Bereitstellung). GitHub kann Daten in den USA verarbeiten; GitHub ist nach dem EU-U.S. Data "
      "Privacy Framework zertifiziert (Angemessenheitsbeschluss, Art. 45 DSGVO). Weitere Informationen: "
      "<a href='https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement' rel='noopener'>Datenschutzerklärung von GitHub</a>.</p>"
    + "<h2>4. Reichweitenmessung mit GoatCounter</h2><p>Um zu erfahren, wie viele Menschen unsere Website besuchen und welche Seiten gelesen werden, nutzen wir den Webanalyse-Dienst GoatCounter (betrieben von Martin Tournoij, Irland; Server bei der Hetzner Online GmbH in Deutschland und Finnland).</p>"
      "<p><strong>Was übertragen wird:</strong> Beim Aufruf einer Seite sendet dein Browser an GoatCounter die aufgerufene Adresse ohne Parameter (z. B. /de/kontakt/, nicht aber ?tema=…), den Seitentitel, die Referrer-URL (von welcher Seite du kommst), die Bildschirmbreite sowie die Angaben, die jeder Browser mitsendet (IP-Adresse, Browser-Kennung, Sprache). Außerdem zählt GoatCounter Klicks auf die Schaltflächen, die zum Kontaktformular führen: in der Kopfzeile, im Menü, die schwebende Schaltfläche und die Schaltflächen in den einzelnen Seiten. Übertragen wird dabei nur der Name der Schaltfläche (z. B. „cta-kopfzeile“).</p>"
      "<p><strong>Was gespeichert wird:</strong> Um Mehrfachaufrufe zu erkennen, bildet GoatCounter aus IP-Adresse und Browser-Kennung einen Prüfwert. IP-Adresse, Browser-Kennung und dieser Prüfwert werden nur im Arbeitsspeicher gehalten und nach höchstens 8 Stunden gelöscht. Dauerhaft gespeichert werden nur zusammengefasste Zahlen (z. B. Aufrufe je Seite, Browser, Betriebssystem, Land, Bildschirmgröße), ohne IP-Adresse und ohne Besucher-ID. Es werden keine Cookies gesetzt; ein Rückschluss auf einzelne Personen ist uns nicht möglich.</p>"
      "<p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an einer datensparsamen Auswertung der Nutzung unserer Website). Das Zählskript liegt auf unserem eigenen Server; die Daten werden in der EU verarbeitet. Weitere Informationen: <a href='https://www.goatcounter.com/help/privacy' rel='noopener'>Datenschutzhinweise von GoatCounter</a>.</p>"
      "<p><strong>Widerspruch:</strong> Du kannst die Zählung in diesem Browser mit einem Klick abschalten. Dein Browser merkt sich das mit dem Eintrag „skipgc“ im lokalen Speicher; mehr wird nicht gespeichert. Auch ein Inhaltsblocker oder abgeschaltetes JavaScript verhindert die Zählung.</p>"
      '<p class="gc-optout"><button type="button" class="btn btn--quiet" data-gc-toggle hidden data-label-off="Reichweitenmessung deaktivieren" data-label-on="Reichweitenmessung wieder aktivieren">Reichweitenmessung deaktivieren</button> <span data-gc-state data-on="Die Zählung ist in diesem Browser aktiv." data-off="Die Zählung ist in diesem Browser abgeschaltet." role="status"></span></p>'
    + "<h2>5. Kontaktformular</h2>"
    + f"<p>Wenn du uns über das Kontaktformular schreibst, werden deine Angaben (E-Mail-Adresse, Thema, Nachricht "
      f"und, falls angegeben, Name) über den Dienst {FP['name']} (USA) an uns per E-Mail weitergeleitet. Der Anbieter "
      f"kann Daten in den {FP['country']} verarbeiten; die Übermittlung erfolgt auf Grundlage des EU-U.S. Data "
      f"Privacy Framework bzw. von EU-Standardvertragsklauseln (Art. 46 DSGVO). Datenschutzhinweise des Anbieters: "
      f"<a href='{FP['privacy_url']}' rel='noopener'>Datenschutzerklärung von Formspree</a>.</p>"
      "<p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an der Beantwortung von Anfragen); soweit deine Anfrage auf den Abschluss eines Vertrags gerichtet ist, zusätzlich Art. 6 Abs. 1 lit. b DSGVO. Die Daten werden gelöscht, sobald "
      "deine Anfrage erledigt ist, sofern keine gesetzlichen Aufbewahrungspflichten bestehen.</p>"
      "<p><strong>Nachricht zum neuen Öl:</strong> Wenn du im Formular das Thema „Vom neuen Öl erfahren“ wählst und das "
      "Kästchen dafür ankreuzt, speichern wir deine E-Mail-Adresse, deinen Namen (falls angegeben) und den Zeitpunkt deiner Einwilligung, um dich per E-Mail "
      "über das neue Öl von Belvedere zu informieren. Rechtsgrundlage ist deine Einwilligung (Art. 6 Abs. 1 lit. a DSGVO). "
      "Sie ist freiwillig, und du kannst sie jederzeit widerrufen: Eine kurze E-Mail an "
      f"{L['email']} genügt. Die Rechtmäßigkeit der Verarbeitung bis zum Widerruf bleibt davon unberührt. Wir speichern "
      "diese Angaben bis zu deinem Widerruf und geben sie nicht zu Werbezwecken weiter.</p>"
    + "<h2>6. Kontakt per E-Mail oder Telefon</h2><p>Wenn du uns per E-Mail oder Telefon kontaktierst, verarbeiten "
      "wir deine Angaben nur zur Bearbeitung deiner Anfrage (Art. 6 Abs. 1 lit. b und f DSGVO) und löschen sie, "
      "sobald sie nicht mehr erforderlich sind.</p>"
    + "<h2>7. Cookies und lokale Speicherung</h2><p>Diese Website setzt keine Cookies und speichert keine "
      "Informationen auf deinem Endgerät (§ 25 TDDDG) – auch die Reichweitenmessung mit GoatCounter kommt ohne aus. Einzige Ausnahme: Wenn du die Reichweitenmessung abschaltest (Punkt 4), speichert dein Browser auf deinen Wunsch den Eintrag „skipgc“. Ein Cookie-Banner ist nicht erforderlich.</p>"
    + "<h2>8. Deine Rechte</h2><p>Du hast das Recht auf Auskunft (Art. 15), Berichtigung (Art. 16), Löschung "
      "(Art. 17), Einschränkung der Verarbeitung (Art. 18), Datenübertragbarkeit (Art. 20) und Widerspruch "
      "(Art. 21 DSGVO). Eine erteilte Einwilligung kannst du jederzeit mit Wirkung für die Zukunft widerrufen.</p>"
      "<p><strong>Widerspruchsrecht:</strong> Du kannst der Verarbeitung deiner Daten, die auf Art. 6 Abs. 1 lit. f "
      "DSGVO beruht, aus Gründen, die sich aus deiner besonderen Situation ergeben, jederzeit widersprechen.</p>"
    + f"<h2>9. Beschwerderecht</h2><p>Du hast das Recht, sich bei einer Datenschutz-Aufsichtsbehörde zu beschweren, "
      f"insbesondere in dem Mitgliedstaat deines Aufenthaltsorts. Für uns zuständig ist: {L['authority_privacy']}.</p>"
    + "<h2>10. Sicherheit</h2><p>Diese Website nutzt aus Sicherheitsgründen eine SSL-/TLS-Verschlüsselung (HTTPS).</p>"
    + "<h2>11. Pflicht zur Bereitstellung</h2><p>Du bist nicht verpflichtet, uns personenbezogene Daten zu "
      "überlassen. Im Kontaktformular sind nur deine E-Mail-Adresse und deine Nachricht Pflichtfelder; beim Thema „Vom neuen Öl erfahren“ nur die E-Mail-Adresse. Dein Name ist freiwillig. Ohne E-Mail-Adresse können wir dir nicht antworten.</p>"
    + f"<p class='fineprint'>Stand: {LEGAL_DATE['de']}</p>"
    + "</div>")

PAGES = {
    "home": {
        "badge": 'Olio nuovo · Ernte 2026',
        "title": "Villa Belvedere – natives Bio-Olivenöl extra vom Monte Pisano",
        "description": "Villa Belvedere: altes Bauernhaus am Monte Pisano seit 1536. Biologisches Olivenöl extra "
                       "vergine mit vielen Polyphenolen – Geschichte, Olivenhain und Ölbauern.",
        "h1": "Diese uralten Bäume haben uns gesucht.",
        "lead": "2.320 Olivenbäume am Monte Pisano, manche rund 300 Jahre alt. Rund 450 haben wir aus dem Tiefschlaf geweckt.",
        "text": "Mezzadri haben die ersten Bäume um 1735 gepflanzt. 2026 gaben uns die wachen Bäume 380 Liter natives Olivenöl extra: fruchtig, mit Zitrus, frischem Gras und Artischocke.",
        "hero": "ralph-christina-terrazza",
        "hero_alt": "Ralph und Christina Striewski sitzen lachend auf einer Trockenmauer unter einem alten Olivenbaum der Villa Belvedere, Christina hält eine Flasche Olivenöl",
        "hero_cta": '<p class="hero-cta">' + btn("conte", "Die Geschichte entdecken") + cta("Als Erster vom neuen Öl erfahren", "nuovo", "home-hero", "btn btn--ghost") + "</p>",
        "images": ["ralph-christina-terrazza", "vista-belvedere-sera", "tramonto-giardino-belvedere", "oliveto-sera-pianura",
                   "notte-pisa-oliveto", "crepuscolo-cipressi", "lanterna-belvedere", "pisa-durante-raccolta", "olive-controluce-sera", "olive-mature-rami"],
        "body": HOME,
    },
    "conte": {
        "title": "Öl des Grafen – fast 500 Jahre Geschichte der Villa Belvedere",
        "description": "Seit 1536 Bauernhaus der Halbpächter am Monte Pisano, seit 1735 Olivenhain auf Lunette: die "
                       "Geschichte der Villa Belvedere, der Grafen della Seta und ihres Öls.",
        "h1": "Öl des Grafen", "nav": "Öl des Grafen", "kicker": "Fast fünf Jahrhunderte Geschichte",
        "lead": "Vom Bauernhaus der Halbpächter zum Bio-Olivenhain mit eigener Ölmühle: die Geschichte der Villa Belvedere.",
        "hero": "tramonto-olive-silhouette", "hero_alt": "Olivenzweige mit Oliven als Silhouette vor dem Abendrot über Belvedere",
        "schema": "Article",
        "images": ["tramonto-olive-silhouette", "ki-mezzadri-ernte", "ki-mezzadri-lunetta", "ki-mezzadri-famiglia", "ki-mezzadri-frantoio", "oliveto-sera-pianura", "olivo-lunetta", "corliano-frantoio-1901", "corliano-facciata", "oliveto-sera-cielo"],
        "body": CONTE,
    },
    "energia": {
        "badge": 'Olio nuovo · Ernte 2026',
        "title": "Öl, Energie des Lebens – Bio-Olivenöl und Polyphenole",
        "description": "Was ein biologisches natives Olivenöl extra mit hohem Polyphenolgehalt ausmacht: Kennwerte, "
                       "Oleocanthal, Hydroxytyrosol, frühe Ernte, Verkostung und Lagerung.",
        "h1": "Öl, Energie des Lebens", "nav": "Öl, Energie des Lebens", "kicker": "Bio · nativ extra",
        "lead": "Bitter, scharf, duftend: alles Wissenswerte über ein biologisches natives Olivenöl extra mit vielen Polyphenolen.",
        "hero": "olio-versato-2026", "hero_alt": "Olivenöl der Villa Belvedere fließt auf einen weißen Teller",
        "schema": "Article",
        "images": ["olio-versato-2026", "ulivo-olive-mature-2026", "raccolta-2026-reti"],
        "body": ENERGIA,
    },
    "olivicoltori": {
        "title": "Die Ölbauern – Ralph und Christina Striewski",
        "description": "Seit 2024 leben Ralph und Christina Striewski in der Villa Belvedere und bewirtschaften den "
                       "Olivenhain ökologisch. Unsere Geschichte.",
        "h1": "Die Ölbauern", "nav": "Die Ölbauern", "kicker": "Seit 2024 in Belvedere",
        "lead": "Ralph und Christina Striewski: ein neues Kapitel in einer Geschichte, die fast fünf Jahrhunderte zurückreicht.",
        "hero": "sera-cipressi-pianura", "hero_alt": "Abend in der Villa Belvedere: Zypressen und Olivenbäume als Silhouette vor dem Sonnenuntergang über der Ebene von Pisa",
        "schema": "AboutPage",
        "images": ["sera-cipressi-pianura", "ralph-christina-lunetta", "ralph-christina-olivo", "raccolta-2026-albero"],
        "body": OLIVICOLTORI,
    },
    "contatti": {
        "title": "Kontakt – Villa Belvedere",
        "description": "Kontakt zur Villa Belvedere am Monte Pisano: Fragen zum biologischen nativen Olivenöl extra, "
                       "zur Geschichte der Villa oder zum Olivenhain.",
        "h1": "Kontakt", "nav": "Kontakt", "kicker": "Schreib uns",
        "lead": "Wir freuen uns auf deine Fragen.",
        "hero": "tramonto-giardino-belvedere", "hero_alt": "Sonnenuntergang im Garten der Villa Belvedere über der Ebene von Pisa",
        "schema": "ContactPage",
        "body": CONTATTI,
    },
    "legal": {
        "title": "Impressum", "description": "Impressum der Azienda Agricola Villa Belvedere di Corliano am Monte Pisano (Toskana).",
        "h1": "Impressum", "nav": "Impressum", "body": LEGAL_PAGE,
    },
    "privacy": {
        "title": "Datenschutzerklärung", "description": "Datenschutzerklärung nach DSGVO der Azienda Agricola Villa Belvedere di Corliano.",
        "h1": "Datenschutzerklärung", "nav": "Datenschutz", "body": PRIVACY_PAGE,
    },
    "sitemap": {
        "title": "Sitemap", "description": "Alle Seiten der Website der Villa Belvedere im Überblick.",
        "h1": "Sitemap", "nav": "Sitemap", "body": "",
    },
}
