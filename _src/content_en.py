"""English texts. All texts are drafts and can be edited freely."""
from config import LEGAL as L, LEGAL_DATE, FORM_PROVIDER as FP
from lib import (cta, cta_hint, cta_band, ki_row, testimonials, gallery, maps, photo, credits_list, fig, ph, link, section, split, h2, cards, portraits, facts, timeline, band,
                 table, note, calendar, btn, contact_form)

UI = {
    "float_cta": 'Write to us',
    "skip": "Skip to content",
    "menu": "Menu",
    "nav_label": "Main navigation",
    "lang_label": "Language",
    "breadcrumb": "Breadcrumb",
    "nav": {"home": "Home", "conte": "The Count’s Oil", "energia": "Oil, Energy of Life",
            "olivicoltori": "The Olive Growers", "contatti": "Contact", "legal": "Legal notice",
            "privacy": "Privacy policy", "sitemap": "Site map"},
    "footer_claim": "Organic extra virgin olive oil from the groves of Monte Pisano, where the mezzadri began planting olive trees around 1735. From harvest to bottle, everything on our estate.",
    "vat": "VAT no. (P. IVA)",
    "footer_nav": "Pages",
    "footer_legal": "Legal",
    "info_only": "This website is for information purposes only. No products are sold and no contracts are "
                 "concluded through this website.",
    "og_alt": "Olive grove of Villa Belvedere on Monte Pisano at sunset",
    "nf_title": "Page not found",
    "nf_text": "The page you are looking for does not exist or has been moved.",
    "nf_link": "Back to the home page",
}

MORE = "Read more"

# Kasten „Warum die harte Arbeit?“: steht auf der Startseite (erster Abschnitt unter dem Titelbild) und auf „Die Ölbauern“
VALORI = split(
        h2('Why all the hard work?', "valori", "Our why")
        + '<div class="values"><div class="value"><h3>Olive trees need care</h3><p>An olive grove only bears fruit if someone tends it year after year. Without people, brambles and ivy smother the gnarled trunks. We cut them free, and the trees thank us: in 2026 with our first harvest. A symbiosis that makes us happy.</p></div><div class="value"><h3>The trees fight for every fruit</h3><p>Their roots have bored metres deep into the stony hillside. You can taste it: fruity, with citrus, freshly cut grass and artichoke, and a light to medium pungency. To keep it that way, we refine every detail. We listen to nature and to experienced specialists.</p></div><div class="value"><h3>We look after the trees for a while</h3><p>Our olive trees have a long history. We do not know the farmers who planted and harvested them with such effort. We honour their work by making the best oil we can from their trees.</p></div></div>',
        fig("ralph-christina-olivo", "Ralph and Christina Striewski standing beneath an old olive tree in the afternoon light", "Beneath one of our centuries-old olive trees"), rev=True)

HOME = (
    section(VALORI + '<p class="cta-hint">' + '<a class="btn" href="#voci" data-goatcounter-click="cta-home-warum-stimmen">What others say about our oil</a>' + "</p>",
            "section--cream", label="valori")
    + section(split(
        h2("Why so little?", "perche", "Bringing back the old trees")
        + "<p>Scrub grows between the old trunks. We are clearing the overgrown terraces, tree by tree.</p>"
          "<p>In 2026 we could harvest only around 450 of the 2,320 trees: 380 litres, roughly one bottle per tree. "
          "The others will follow, little by little.</p>"
          f"<p>{link('olivicoltori', 'Meet the people bringing them back')}</p>",
        fig("dicembre-2026-pulizia", "A person in a yellow beanie clearing scrub and shrubs in the olive grove", "Clearing the olive grove, December 2026")),
        label="perche")
    + section(split(
        h2("One farm, five centuries, one oil", "intro", "Welcome to Villa Belvedere")
        + "<p>On the slopes of Monte Pisano, between Pisa and Lucca, stands Villa Belvedere di Corliano: an old Tuscan stone farmhouse "
          "surrounded by olive terraces that look out over the plain and, on clear days, all "
          "the way to the sea.</p>"
          "<p>From 1536 the house was part of the estates of the Counts Agostini Fantini Venerosi della Seta. Around 1735 "
          "the sharecroppers – the <em>mezzadri</em> – began cultivating the bare hill and planting olive trees, each one "
          "protected by a crescent-shaped stone wall, the “lunetta”. Some of those trees are now around 300 years old.</p>"
          "<p>Today we farm the grove organically and press our olives in our own mill: from harvest to bottle, everything "
          "happens here, with the same respect for the hill.</p>"
          f"<p>{link('conte', 'Read the story of the Villa')}</p>",
        fig("tramonto-giardino-belvedere", "Sunset in the garden of Villa Belvedere: pines, cypresses, a hammock and the sun over the plain of Pisa and the sea",
            "Sunset in our garden, looking out over the plain of Pisa to the sea")),
        "section--cream", label="intro")
    + '<section class="facts-band" aria-label="Villa Belvedere in numbers"><div class="wrap">'
    + facts([("1536", "origin of the estate"), ("2,320", "olive trees on dry-stone terraces"),
             ("135 m", "above sea level on Monte Pisano"), ("Organic", "certified organic farming")])
    + "</div></section>"
    + section(
        h2("Three stories, one oil", "storie")
        + cards([
            ("conte", "corliano-frantoio-1901", "Historic photograph of the Corliano olive mill, 1901", "The Count’s Oil",
             "Almost five hundred years of history: the Counts della Seta, the mezzadri, the lunette and the Villa’s rebirth."),
            ("energia", "olio-versato-2026", "Green-gold olive oil pouring from a Villa Belvedere bottle onto a white plate", "Oil, Energy of Life",
             "What makes an organic extra virgin olive oil with 378 mg/kg total polyphenols (2026 harvest) special – explained simply."),
            ("olivicoltori", "ralph-christina-collina", "Ralph and Christina Striewski on a stone wall, with the olive-covered hill behind them", "The Olive Growers",
             "Ralph and Christina Striewski: at Belvedere since 2024, with their hands in the soil and their eyes on the trees."),
        ], MORE), label="storie")
    + section(
        h2("What people say about our oil", "voci", "Reviews")
        + '<p class="section-intro">What experts, friends and guests say about our oil.</p>'
        + testimonials([('<p>For me, the Belvedere olive oil from Ralph and Christina Striewski is a genuine surprise. Having seen how ambitiously they set to work, my expectations of their first harvest, in 2026, were already high. Yet they were exceeded.</p><p>Stylistically the oil is clearly fruit-forward, with typical aromatic notes reminiscent of citrus and freshly cut grass. On the palate it is remarkably dense, with a pleasant length and a delicate pungency on the finish. At the very first attempt, the two have produced a top-class olive oil. Compliments!</p>', 'Toni Wallner', 'Certified sommelier and wine merchant · <a href="https://falstaff-weinhandel.de/" rel="noopener">falstaff-weinhandel.de</a>', 'Translated from German', None), ('<p>I had the pleasure of tasting this extra virgin olive oil and found it truly excellent. It presents an intense, enveloping fruitiness, marked by pleasant notes of artichoke and accompanied by a medium-intensity pungency that is well balanced and harmonious.</p><p>On the palate it is smooth, round and balanced, with a pleasant persistence that brings out its organoleptic qualities. It is an oil that fully expresses the typicity and identity of the Tuscan territory, faithfully reflecting the distinctive traits of the oils of Monte Pisano.</p><p>A product of great quality, an authentic expression of its territory, which tells the story of the Tuscan olive-growing tradition through its aromas and flavours.</p>', 'Nico Baroni', 'Agronomist, technician and expert in virgin and extra virgin olive oils', 'Translated from Italian', None), ('<p>Belvedere has 2,000 years of Roman and Tuscan history. When we took over the estate from Count Agostini in 1986, it was a Sleeping Beauty’s castle, with 2,500 ancient olive trees hidden beneath bramble hedges ten metres high. After the olive grove was restored and registered as an organic farm, Belvedere became a natural paradise, with views of the sea and the islands of the Tuscan Archipelago.</p><p>Over the last 160 years, the wonderful olive oil of Belvedere has won many gold and silver medals, from Palermo and London to the 1867 World’s Fair in Paris. Our family and our many friends spent forty wonderful years here. We are happy to have found in Christina and Ralph Striewski the ideal successors to carry on this historic estate.</p>', 'Simone and Rolf Freitag', 'Former owners of Belvedere · December 2026', 'Translated from German · The medals went to the Tenuta’s oil in the 19th century, not to our oil of today.', 'rolf-freitag', 'Rolf Freitag')])
        + cta_hint('Would you like to get to know our oil?', 'Write to us', 'olio', 'home-stimmen'),
        "section--dark", label="voci")
    + band("oliveto-sera-pianura", "The Villa Belvedere olive grove in the evening light, looking out over the plain of Pisa to the sea",
           "From up here you see the plain that was once marshland, the tower of Pisa – and, in the evening, the sea turning to gold.",
           "Villa Belvedere, Monte Pisano")
    + section(
        h2("Moods of Belvedere – Tuscan winter", "atmosfere", "Gallery")
        + '<p class="section-intro">Winter sun on the slope, lush grass between the stones, prickly pears among the olive trees: a few moments of winter on our hill.</p>'
        + gallery([('inverno-olivo-secolare', 'An old olive tree with a gnarled trunk on the slope, the hills of Monte Pisano behind', 'Old olive tree on the slope'), ('inverno-sole-oliveto', 'The winter sun as a star above the olive grove, the plain in the background', 'Winter sun over the grove'), ('fico-india-1', 'Red prickly pear fruits on a cactus pad, the olive grove blurred behind', 'Fico d’India in winter'), ('inverno-roccia-muschio', 'A moss-covered rock in the green grass between old olive trees', 'Moss and rock among the trees'), ('inverno-sole-colline', 'Low winter sun against the light above the olive trees and the hills', 'Low sun over the hills'), ('inverno-olivo-pietre', 'An olive tree above stones and grasses against a deep blue sky', 'Olive tree against the blue sky'), ('inverno-controluce-olivi', 'Late-afternoon backlight between the olive trees, looking out over the plain', 'Afternoon against the light'), ('fico-india-3', 'Red prickly pears on the pads of a cactus among the olive trees', 'Prickly pears among the olives'), ('inverno-cartello-caccia', 'An old “Divieto di caccia” (no hunting) sign on an olive trunk in the light', 'Old sign on the trunk'), ('inverno-olivo-roccia', 'An olive tree behind a flat rock in bright green winter grass', 'Green winter grass'), ('inverno-olivo-pendio', 'An olive tree above a rock on the slope under a blue sky', 'Olive tree above the rock'), ('fico-india-4', 'Close-up of ripe red prickly pears in the sun', 'Prickly pears in the winter sun')], 'Open image', "", more="See more pictures"),
        "section--cream", label="atmosfere")
    + section(
        '<div class="cta-box">' + h2("Get to know us", "visita")
        + "<p>Do you have questions about our oil, the history of the Villa or life in the olive grove? Write to us – "
          "we are happy to answer.</p>" + cta("Write to us", "olio", "home-ende") + "</div>",
        "section--cream", label="visita")
)

CONTE = (
    section(split(
        h2("A farmhouse in the hills of Pisa", "origini", "The beginnings")
        + '<p>In 1536 the plain of Pisa was still largely marshland and, in some seasons, under water. The hills of Monte Pisano had been completely deforested and abandoned.</p><p>To repopulate the plain and the hills, several families of the Pisan patriciate undertook to ransom Christian labourers and families from slavery in the so-called Barbary States of North Africa, where they had been taken during raids and pillaging on the Tuscan coast.</p><p>The landowners made the hills fit for cultivation: they had a house built and provided the tools and livestock needed to work the land – the so-called podere – and to feed its inhabitants. In return the settlers farmed it and split the harvest in half. In this way 25 farms came into being on the Corliano estate, on the plain and on the hill, some 200 hectares in all.</p><p>One of them is Villa Belvedere: a stone farmhouse with a stable and a threshing floor, built where the view opens onto the valley – hence its name, “beautiful view”.</p>'
        + note('This historical information was kindly provided to us by Conte Agostino Agostini Venerosi della Seta di Corliano. More information about Villa di Corliano: <a href="https://www.villadicorliano.it/en/home-english/" rel="noopener">villadicorliano.it</a>'),
        fig("oliveto-sera-pianura", "Old olive trees on the Belvedere terraces, with the plain of Pisa in the evening light behind", "Our olive grove in the evening light, looking out over the plain towards Pisa")),
        label="origini")
    + section(
        h2("Five centuries at a glance", "cronologia", "Timeline")
        + timeline([
            ('1536', 'The settlement', 'To repopulate the plain and the deforested hills, families of the Pisan patriciate ransom Christian labourers and families who had been carried off from the Tuscan coast to the Barbary States. 25 farms, some 200 hectares, come into being on the Corliano estate – among them Villa Belvedere.'),
            ('1592', 'The oldest view', 'The oldest image of Villa di Corliano shows deforested hills and, around the villa, the medieval walls of the castle still standing.'),
            ("c. 1735", "From bare hill to olive grove", "The hill is still bare: on a view of Villa di Corliano from 1755 no olive groves can yet be seen. The mezzadri begin to cultivate it and plant olive trees, most of them supported by small crescent-shaped dry-stone walls, the “lunette”. Some of those trees still grow today."),
            ('18th–20th c.', 'The age of sharecropping', 'The harvest is split in half between landowner and farming family. Up to three generations live in the house, knowing every farm and every tree by name.'),
            ('1865 – 1892', 'An award-winning oil', 'The oil of the Tenuta Agostini Venerosi della Seta di Corliano receives awards at exhibitions in Europe and America – among them Vienna, Philadelphia, Liverpool and Palermo.'),
            ("1964", "The end of an era", "The lands of Count Agostini Fantini Venerosi della Seta pass to a Sardinian building contractor – except for Villa di Corliano at the foot of Monte Pisano, directly below Belvedere. The mezzadri leave Belvedere."),
            ("1964 – 1986", "Uncertain years", "Years of unclear ownership follow, during which the olive grove is no longer tended as it once was."),
            ("1986", "Rebirth", "Munich entrepreneur and visionary Rolf Freitag acquires Villa Belvedere and renovates it. He restores the olive grove and commits to organic farming from the start: after a three-year conversion he is awarded organic certification as early as 2003. In 2013 he installs a modern Mori olive mill to produce oil of the very highest quality."),
            ("2024", "A new chapter", "Ralph and Christina Striewski buy Villa Belvedere and its olive grove, together with the Azienda Agricola Villa Belvedere di Corliano, its organic certification and its own olive mill."),
        ]),
        "section--cream", label="cronologia")
    + section(split(
        h2("The lunette: olive trees on a bare hill", "lunette")
        + "<p>Around 1735 the mezzadri began to transform the hill. The slope was still bare, as the oldest views of Villa di Corliano below show. They broke the ground by hand, pulled the stones "
          "from the soil and used those very stones to build a small crescent-shaped wall around each young olive tree: "
          "the <em>lunetta</em> (half-moon). It holds soil and rainwater on the steep slope and protects the roots.</p>"
          "<p>Most of our olive trees still stand inside their lunetta today. Some are around 300 years old: those "
          "sharecroppers planted them, thinking of their grandchildren.</p>"
          "<p>The day followed the sun. Trees were pruned in spring, the soil hoed in summer, and in autumn the harvest "
          "came – long poles beating the branches above cloths spread on the ground. The women looked after the garden, "
          "the animals and the house; the children gathered fallen olives, one by one. Half the harvest belonged to the "
          "Count.</p>",
        fig("olivo-lunetta", "An old olive tree on its lunetta, the crescent-shaped stone wall, in the afternoon light", "An olive tree in its lunetta, the crescent-shaped wall built by the mezzadri"))
        + maps([('corliano-veduta-1592', 'Old painted view of Villa di Corliano in an oval frame: the villa with its walls, tall trees and bare hills behind', 'The oldest image (1592): the hills are deforested, and the medieval walls of the castle still surround the villa. Note the three fine black pines (<em>Pinus nigra</em>, “pino larice”), whose timber was used to build ships.', 'By kind permission of Conte Agostino Agostini Venerosi della Seta di Corliano'), ('corliano-veduta-1755', 'Oval engraving of Villa di Corliano with its side buildings, young trees on the lawn in front and the hills behind', 'Image from 1755: no olive groves are visible yet.', 'By kind permission of Conte Agostino Agostini Venerosi della Seta di Corliano')], 'Open large image')
        + ki_row('What it may have looked like', 'No photographs of the mezzadri of Belvedere survive. These images recreate, in the style of old photographs, how work on the hill may have looked.', [('ki-mezzadri-ernte', 'Reconstruction in the style of an old sepia photograph: a sharecropping family harvesting olives onto cloths, men on ladders with long poles, a donkey with baskets', 'The olive harvest'), ('ki-mezzadri-lunetta', 'Reconstruction in the style of an old sepia photograph: two farmers building a crescent-shaped dry-stone wall around a young olive tree', 'Building a lunetta'), ('ki-mezzadri-famiglia', 'Reconstruction in the style of an old sepia photograph: portrait of a three-generation sharecropping family in front of a stone farmhouse', 'A sharecropping family'), ('ki-mezzadri-frantoio', 'Reconstruction in the style of an old sepia photograph: mezzadri tipping olives into the millstone basin and stacking fiscoli on the press in the old Corliano mill', 'In the Corliano olive mill')], 'AI-generated image, not a historical photograph', 'Open the image in full size'),
        "section--dark", label="lunette")
    + section(split(
        h2("From the Count’s mill to our own mill", "frantoio")
        + "<p>For centuries Belvedere’s olives went down to the valley in baskets, to the Count’s mill at Corliano: a large stone "
          "room where a granite millstone crushed the fruit into a paste that was then pressed on mats. The oil rested "
          "in terracotta jars; part of it went to the Count, the rest stayed with the farm family – all year round it "
          "was food, medicine and light.</p>"
          "<p>In 1964 sharecropping at Belvedere came to an end and the mezzadri left the house. After years of unclear ownership, Rolf "
          "Freitag bought the estate in 1986, restored it carefully and brought the olive grove back into production. "
          "In 2024 we took over from him not only Villa Belvedere and its grove, but also the Azienda Agricola Villa Belvedere "
          "di Corliano, with its organic certification and <strong>its own olive mill</strong>.</p>"
          "<p>That is why today the whole process – from harvest to bottle – takes place right here on our estate.</p>"
          f"<p>{link('olivicoltori', 'Who looks after the trees today')}</p>",
        photo("corliano-frantoio-1901", "Historic photograph of the Corliano olive mill in 1901", "The Corliano olive mill in 1901 – open to visitors today"),
        rev=True), label="frantoio")
    + section(
        h2('Honoured at the exhibitions of the 19th century', "premi", 'Awarded')
        + '<p>Olive oil from Monte Pisano already had a name in the 19th century. Between 1865 and 1892 the oil of the Tenuta Agostini Venerosi della Seta di Corliano – which then also included the olive groves of Belvedere – received awards at exhibitions in Europe and America, among them the world’s fairs in Vienna and Philadelphia.</p><p>Painted plaques still recall these successes today. We show them by kind permission of Conte Agostino Agostini Venerosi della Seta di Corliano.</p>'
        + gallery([('premio-1865-dublino', 'Painted plaque: “1865 Esposizione di Dublino – premiato con menzione onorevole”', '1865 · Dublin – Honourable mention'), ('premio-1868-pisa-livorno', 'Painted plaque: “1868 Esposizione di Pisa e Livorno – premiato con medaglia di bronzo”', '1868 · Pisa and Livorno – Bronze medal'), ('premio-1873-vienna', 'Painted plaque: “1873 Esposizione di Vienna – premiato con medaglia di bronzo”', '1873 · Vienna – Bronze medal'), ('premio-1876-filadelfia', 'Painted plaque: “1876 Esposizione di Filadelfia – premiato con medaglia di bronzo”', '1876 · Philadelphia – Bronze medal'), ('premio-1886-liverpool', 'Painted plaque: “1886 Esposizione di Liverpool – premiato con medaglia d’oro”', '1886 · Liverpool – Gold medal'), ('premio-1886-parigi', 'Painted plaque: “1886 Esposizione di Parigi – premiato con gran diploma”', '1886 · Paris – Grand diploma'), ('premio-1892-palermo', 'Painted plaque: “1892 Esposizione di Palermo – premiato con medaglia d’oro”', '1892 · Palermo – Gold medal')], 'Open large image', 'Photos of the historic plaques by kind permission of Conte Agostino Agostini Venerosi della Seta di Corliano', "gallery--wide")
        + note('These awards were given to the 19th-century oil of the Tenuta Agostini Venerosi della Seta di Corliano, not to our oil of today. The Tenuta Agostini Venerosi della Seta di Corliano today, with the restaurant <a href="https://www.ussero.com/osteria/" rel="noopener">L’Osteria dell’Ussero “da Antonio”</a>.'),
        "section--dark", label="premi")
    + section(split(
        h2("Villa di Corliano", "corliano", "At the foot of Monte Pisano")
        + "<p>Directly below Belvedere, at the foot of Monte Pisano, stands Villa di Corliano, seat of the Counts "
          "Agostini Fantini Venerosi della Seta. In 1964 it was the only part of their estates that did not pass to "
          "the Sardinian building contractor.</p>"
          "<p>The villa also includes the Count’s old olive mill, where the olives of the hill – Belvedere’s among "
          "them – were pressed for centuries. It can still be visited today.</p>",
        photo("corliano-facciata", "Façade of Villa di Corliano at the foot of Monte Pisano", "Villa di Corliano"))
        + maps([("corliano-mappa-tenuta", "Historic hand-coloured map of the Corliano estate with farms and boundaries", "The Corliano estate on a historic map"), ("corliano-mappa-parco", "Historic plan of the park of Villa Agostini Venerosi della Seta at Corliano", "The park of Villa Agostini Venerosi della Seta at Corliano")], "Open the map in full size"),
        "section--cream", label="corliano")
    + section(split(
        h2('The myth of Venilia, nymph of the spring waters', "venilia", 'Myths and legends of Corliano')
        + '<p>Virgil and Ovid tell us that Venilia was the nymph of the spring waters, sister of Amata and wife of Faunus, with whom she had three children: Turnus, Juturna and Canens.</p><p>Turnus, king of the Rutuli, was the ill-fated hero to whom King Latinus had promised his daughter Lavinia; he was killed by Aeneas before the wedding. <em>Rutulus</em> is an Etruscan name meaning “red” or “vermilion”, and Turnus was rendered in Greek as <em>Tyrrhenos</em>.</p><p>Other mythographers see Venilia as the nymph and wife of Neptune, god of the sea, and identify her with Diana, goddess of the woods.</p><p>Karl-Ludwig Elvers (University of Bochum) holds that <em>Venulei</em> is a variant of <em>Venilii</em>, the descendants of the nymph Venilia. Walter Friedrich Otto (1874–1958), the German historian of religion and classical philologist, identifies her as the family deity of the Etruscan clan of the Venulei.</p><p>The origins of Corliano go back to Roman times and to the <em>gens Venuleia</em>, who are said to have built a temple to the nymph Venilia along the Via Aemilia Scauri, near the springs of the Caldaccoli aqueduct.</p>',
        fig('venilia-corliano', 'Evocative collage: Villa di Corliano before the wooded hill, in the foreground the statue of Faunus playing the flute and the figure of a nymph', 'The myth of Venilia and Faunus at Corliano<br><small class="credit">By kind permission of Conte Agostino Agostini Venerosi della Seta di Corliano</small>'))
        + split(
        '<h3>' + 'The energies of the place and San Torpè' + '</h3>' + '<p>Ancient energies are said to have always been concentrated in this place. Some theories link them to a very old volcanic warm spring (<em>caldana</em>), still visible today, which is said to generate strong natural electromagnetism: positive energies that command respect and, mischievous as they are, can also punish those who do not respect the place. Linked to this is an ancestral myth about water, according to which it has a special faculty: memory. In more recent times this theory was championed by Masaru Emoto, who was convinced that water could have a memory and that human thoughts and emotions could be preserved in it.</p><p>The myth of Venilia is also said to be linked to the legend of Saint Torpè – <em>Gaius Silvius Torpetius</em>, also known as Torpete, Torpes or Tropez (? – Pisa, 29 April 68). A patrician and commander of Nero’s imperial guard, and the first Christian martyr of Pisa, he is the patron saint of sailors, of Saint-Tropez and of Pisa. According to legend he was converted by the hermit Antoninus of Lucca, who lived on the hill behind Corliano, and baptised at the <em>fons vulgo</em> near the Romitorio di Corliano; in AD 68 he was beheaded on the orders of the emperor Nero.</p><p>An old church tradition placed the site of his conversion in the Monti Pisani behind Corliano. Since then, it is said, the springs, now held to be miraculous, brought milk to new mothers: they owed to Saint Torpè’s baptism the milk-giving power for which they are still known.</p>',
        fig('venilia-nettuno', 'Mural in the great hall of Villa di Corliano: Neptune with his trident and a nymph on a sea chariot, surrounded by tritons, nereids and dolphins', 'Neptune and his bride on the sea chariot – according to some mythographers, Venilia. Mural in the great hall of Villa di Corliano<br><small class="credit">By kind permission of Conte Agostino Agostini Venerosi della Seta di Corliano</small>'), rev=True)
        + note('Text: Conte Agostino Agostini Venerosi della Seta di Corliano – with our warm thanks. These are myths, legends and traditions of the place, not historically established facts. More information about Villa di Corliano: <a href="https://www.villadicorliano.it/en/home-english/" rel="noopener">villadicorliano.it</a>'),
        "section--dark", label="venilia")
    + band("oliveto-sera-cielo", "Belvedere olive trees under a cloudy evening sky, with the valley towards Pisa behind",
           "An olive tree does not belong to the one who plants it, but to those who come after.", "Tuscan farmers’ saying")
    + cta_band('Curious to learn more?', 'contatto-storia', 'Five centuries of history in one oil: would you like to know more about Belvedere, Corliano and our oil? We would love to tell you.', cta('Get in touch', 'storia', 'conte-ende'))
)

ENERGIA = (
    section(split(
        h2("What is extra virgin olive oil?", "evo", "The basics")
        + "<p>Extra virgin olive oil is the juice of the olive, obtained <strong>solely by mechanical means</strong>: "
          "the olives are washed, crushed, malaxed and separated – without solvents and without refining. EU law defines "
          "several grades of olive oil; extra virgin is the top one.</p>"
          "<p>This applies to every oil in the category: to be called “extra virgin”, it must meet precise chemical limits and pass the judgement of a "
          "tasting panel. It must show a perceptible fruitiness and <strong>no sensory defects</strong>.</p>",
        fig("olio-versato-2026", "Green-gold olive oil pouring from a bottle onto a white plate", "The green-gold colour of our new 2026 oil")),
        label="evo")
    + section(
        h2("The legal parameters", "parametri")
        + table("Selected analysis values of the 2026 harvest sample and limits for the extra virgin category (Delegated Regulation (EU) 2022/2104)",
                ["Parameter", "Extra virgin limit", "Sample, 2026 harvest"],
                [["Free acidity (oleic acid)", "≤ 0.80 %", "0.35 %"],
                 ["Peroxide value", "≤ 20 mEq O₂/kg", "7.6 mEq O₂/kg"],
                 ["K232", "≤ 2.50", "<span class=\"pending\">to follow</span>"],
                 ["K270", "≤ 0.22", "<span class=\"pending\">to follow</span>"],
                 ["Median of defects", "= 0", "<span class=\"pending\">to follow</span>"],
                 ["Median of fruitiness", "> 0", "<span class=\"pending\">to follow</span>"],
                 ["Total polyphenols", "no legal limit", "<strong>378 mg/kg</strong>"]],
                "Test report no. 2026-7563 of 23 October 2026, Enolab Service S.r.l., Capannoli (PI); sample from the harvest of 3 October 2026. Total polyphenols expressed as gallic acid. For the full classification, K232, K270 and the panel tasting are still missing; these values are pending. On narrow screens the table scrolls sideways.")
        + cta_hint('We will gladly send you the full laboratory report.', 'Request the report', 'olio', 'energia-labor'),
        "section--cream", label="parametri")
    + section(split(
        h2("Polyphenols: the strength of the oil", "polifenoli", "The heart of quality")
        + "<p>Polyphenols are natural substances the olive tree produces to protect its fruit. Extra virgin olive oil "
          "contains dozens of them; the best known are <strong>hydroxytyrosol</strong>, <strong>tyrosol</strong>, "
          "<strong>oleuropein</strong> (in its derived forms), <strong>oleocanthal</strong> and <strong>oleacein</strong>.</p>"
          "<p>They give the oil its <strong>bitter</strong> and <strong>pungent</strong> notes: the peppery tickle in the "
          "throat after tasting is mainly due to oleocanthal. A polyphenol-rich oil is also more stable – it oxidises "
          "more slowly and keeps its aromas for longer.</p>"
          "<p>The amount depends on the variety, ripeness, climate and above all on processing. That is why we harvest "
          "early and process the olives within a few hours in our own mill, just steps from the grove.</p>",
        photo("ulivo-olive-mature-2026", "Ripe dark olives on the branches of an olive tree at Belvedere", "Ripe olives on the tree, 2026 harvest"),
        rev=True), label="polifenoli")
    + section(
        h2("What science says – and what the law allows", "claim")
        + note("<p class='claim-flag'><strong>General information.</strong> We do not use the following claim for the 2026 harvest.</p>"
               "<p><strong>Authorised health claim (Regulation (EU) No 432/2012):</strong> “Olive oil polyphenols "
               "contribute to the protection of blood lipids from oxidative stress.” The beneficial effect is obtained "
               "with a daily intake of 20 g of olive oil.</p>"
               "<p>The claim may only be used for olive oil containing <strong>at least 5 mg of hydroxytyrosol and its "
               "derivatives per 20 g</strong> of oil (equivalent to 250 mg/kg). "
               f"Our oil contains 378 mg/kg of total polyphenols. What counts for this claim, however, is the content of hydroxytyrosol and its derivatives, which requires a specific analysis. It is under way – until the result is available, we do not apply this claim to our oil.</p>",
               "note note--claim")
        + "<p>Extra virgin olive oil is a cornerstone of the Mediterranean diet. It consists mostly of <strong>oleic "
          "acid</strong>, a monounsaturated fatty acid, and naturally contains <strong>vitamin E</strong> (tocopherols), "
          "<strong>squalene</strong> and <strong>pigments</strong> such as chlorophylls and carotenoids.</p>"
          + '<p class="fineprint">The information on this page is general in nature and does not replace advice from a '
            "doctor or nutritionist. A varied, balanced diet and a healthy lifestyle are important.</p>",
        "section--cream", label="claim")
    + section(split(
        h2("Organic, from tree to oil", "bio", "How we work")
        + "<ul class='ticks'>"
          "<li><strong>Organic farming</strong> under Regulation (EU) 2018/848: no chemical herbicides, no synthetic "
          "fertilisers; ground cover, green manure and careful pruning.</li>"
          f"<li><strong>Control body:</strong> {L['bio_body']} – code {L['bio_code']}, origin: {L['bio_origin']}.</li>"
          "<li><strong>Early harvest</strong> between October and early November, as the olives begin to change colour.</li>"
          "<li><strong>By hand or with harvesting rakes</strong>, onto nets: no olive is picked up from the ground.</li>"
          "<li><strong>Milling within a few hours in our own estate mill</strong>, with cold extraction (below 27 °C): from harvest to bottle, everything on our estate.</li>"
          "<li><strong>Storage</strong> in stainless steel tanks under inert gas, protected from light and heat.</li>"
          "</ul>"
          "<p>Varieties in our grove: mainly <strong>Frantoio</strong> and <strong>Leccino</strong>, with some <strong>Moraiolo</strong> – the classic varieties of Tuscany.</p>",
        photo("raccolta-2026-reti", "Two people with harvesting rakes on nets beneath the olive trees of Belvedere", "The 2026 harvest: nets, rakes and many hands")),
        label="bio")
    + section(
        h2("How to recognise a great oil", "assaggio", "Tasting")
        + '<div class="trio">'
          "<div><h3>Fruity</h3><p>Aromas of fresh olive, cut grass, artichoke, green almond, tomato. A “green” "
          "fruitiness reveals an early harvest.</p></div>"
          "<div><h3>Bitter</h3><p>A bitter note on the tongue is a mark of quality, not a defect: it shows healthy, "
          "polyphenol-rich olives.</p></div>"
          "<div><h3>Pungent</h3><p>The peppery tickle in the throat, sometimes with a little cough, is the sign of "
          "oleocanthal. The more intense, the younger and livelier the oil.</p></div>"
          "</div>"
          "<p><strong>Storage:</strong> away from light and heat, at 14–18 °C, tightly closed. Olive oil does not improve "
          "with age: it is best enjoyed within 12–18 months of milling.</p>"
          "<p><strong>In the kitchen:</strong> raw on toasted bread, pulses, vegetables and Tuscan soups – but also for "
          "cooking, as its antioxidants help extra virgin olive oil withstand heat well.</p>",
        "section--dark", label="assaggio")
    + cta_band('Questions about our oil?', 'domande', 'About the harvest, varieties, tasting or lab values – we are happy to answer and tell you more about the oil of Belvedere.', cta('Ask a question', 'olio', 'energia-ende'))
)

OLIVICOLTORI = (
    section(split(
        h2("Ralph and Christina Striewski", "noi", "Who we are")
        + "<p>Becoming olive growers was never our plan. Ralph flew for 41 years – from 1981 to 2022 as a Lufthansa pilot, most recently as an Airbus A350 captain. Christina is a fashion designer: from 2013 to 2021 we ran our "
          "own fashion label together, Arcanum Fashion, which produced shimmering, glossy fashion "
          "(<a href='https://www.instagram.com/vanilla.pearl/' rel='noopener'>Christina on Instagram</a>).</p>"
          "<p>But it seems the olive trees called us. After the first conversation and the first visit to Villa "
          "Belvedere, we knew at once that this would become our place. Everything else was organisation – and since buying the estate in 2024, a great deal of work and a whole new subject to learn.</p>"
          "<p>We were not born farmers: we have learned – and learn every day – from our neighbours, from those who "
          "tended the grove before us and from the trees themselves. With them, we carry on work that began almost three "
          "hundred years ago, when the mezzadri planted the first olive trees.</p>",
        fig("ralph-christina-lunetta", "Ralph and Christina Striewski, smiling, sitting on a stone lunetta beneath an old olive tree", "Ralph and Christina in their olive grove")),
        label="noi")
    + section(VALORI, "section--cream", label="valori")
    + section(
        h2("A year in the olive grove", "anno", "The calendar")
        + calendar([
            ("January – March", "Pruning", "We thin the crowns so that light and air can reach inside the tree. Old, neglected trees receive the potatura di riforma, a rejuvenation pruning, so that they put out new growth and bear fruit again."),
            ("April – May", "Flowering", "The trees are covered in tiny white flowers – the most delicate moment."),
            ("June – August", "Fruit set", "The fruit forms and grows; we tend the soil and the walls."),
            ("September", "Waiting", "We watch the olives ripen and prepare nets, crates and tools."),
            ("October – November", "Harvest and milling", "We pick as the olives turn colour and press them the same day in our own mill.", "raccolta-2026-pendio", "2026 harvest on the steep slope: a person with a harvesting rake on nets spread beneath the olive trees"),
            ("December", "Clearing and new oil", "We free overgrown terraces from shrubs and bushes and bring the lunette back into view. In the evenings we taste the new oil.", "dicembre-2026-pulizia", "December 2026: a person in a yellow beanie clearing scrub and shrubs in the olive grove"),
        ])
        + gallery([('dicembre-2026-oliveto', 'Between two old olive trunks: further up the slope a person is clearing scrub', 'The overgrown slope'), ('dicembre-2026-sega', 'A person with a saw clearing branches and shrubs between the olive trees', 'Saw and patience'), ('dicembre-2026-macchia', 'A person in high-visibility clothing almost disappears into the dense scrub on the slope', 'Deep in the macchia'), ('dicembre-2026-motosega', 'A person in high-visibility clothing kneeling with a chainsaw in the undergrowth', 'With the chainsaw'), ('dicembre-2026-insieme', 'Two people pulling a bush out of the slope together beneath the olive trees', 'Working together'), ('dicembre-2026-ramaglie', 'A person in high-visibility clothing kneeling between young stems, gathering cut branches', 'Gathering the cuttings')], 'Open large image', 'Clearing the olive grove, December 2026')
        + cta_hint('Experience the 2027 harvest with us – just let us know.', 'Join the harvest', 'visita', 'olivicoltori-ernte'),
        "section--dark", label="anno")
    + section(split(
        h2("The olive trees of Belvedere", "olivi")
        + f"<p>Our grove has 2,320 trees on approx. 7.5 hectares of terraces, between 100 and "
          f"160 metres above sea level. Some trees are around 300 years old: the mezzadri planted them "
          "in their lunette, and they will bear fruit long after we are gone.</p>"
          "<p>When we bought Villa Belvedere and its grove in 2024, there was – and still is – a good deal of work to do before "
          "every tree can be harvested again. With the Azienda Agricola Villa Belvedere di Corliano we also took over the organic certification and the estate’s own olive mill, so the whole process, from harvest to bottle, "
          "takes place here on our land.</p>"
          f"<p>{link('energia', 'Discover the qualities of our oil')}</p>",
        photo("raccolta-2026-albero", "A person harvesting olives with a rake onto nets spread beneath an olive tree", "2026 harvest beneath an old olive tree"),
        rev=True), label="olivi")
    + cta_band('Visit us in the olive grove', 'visita-oliveto', 'By appointment we will show you the lunette, the ancient trees and our olive mill.', cta('Arrange a visit', 'visita', 'olivicoltori-ende'))
)

FORM = {
    "name": "Full name", "email": "Email", "topic": "Subject",
    "topics": ["About the oil", "News about the new oil", "History of the Villa", "Visiting the olive grove", "Press and media", "Other"],
    "message": "Message",
    "news": "Yes, email me once when the oil from the next harvest has been bottled. I can withdraw my consent at any time.",
    "privacy": "What happens to your details is explained in our {link}.", "newtab": "(opens in a new tab)",
    "privacy_link": "privacy policy", "send": "Send message", "required": "Required fields",
    "ok": "Thank you! Your message has been sent. We will get back to you as soon as possible.",
    "err": "Something went wrong. Please try again or write to us directly by email.",
    "sending": "Sending…", "hp": "Please leave this field empty",
}

CONTATTI = section(
    '<div class="contact-grid"><div class="prose">'
    + h2("Write to us", "scrivici")
    + "<p>Do you have questions about our oil, the history of Villa Belvedere or work in the olive grove? Would you "
      "like to meet us in person? Use the form or send us an email.</p>"
    + note("This form is for questions and information only. No orders are accepted and no contracts are "
           "concluded through this website.")
    + f"<h3>Direct contact</h3><address>{L['company']}<br>{L['street']}<br>{L['zip_city']}<br>Italy<br>"
      f"Phone: <a href=\"tel:{L['phone'].replace(' ', '')}\">{L['phone']}</a><br>Email: <a href=\"mailto:{L['email']}\">{L['email']}</a></address>"
    + "<h3>How to find us</h3><p>Villa Belvedere lies on the slopes of Monte Pisano near San Giuliano Terme, "
      "not far from Pisa. We will gladly send you directions on request. If you would like to visit, please get in "
      "touch first: the olive grove is a working farm.</p>"
    + "</div>"
    + contact_form(FORM, "en")
    + "</div>", label="scrivici")

LEGAL_PAGE = section(
    '<div class="prose legal">'
    + "<h2>Information pursuant to § 5 DDG (Germany) and Italian law</h2>"
    + f"<p><strong>{L['company']}</strong><br>Owner: {L['owner']}<br>Legal form: {L['legal_form']} (sole proprietorship)<br>{L['street']}<br>{L['zip_city']}<br>Italy</p>"
    + f"<h3>Contact</h3><p>Phone: <a href='tel:{L['phone'].replace(' ', '')}'>{L['phone']}</a><br>Email: <a href='mailto:{L['email']}'>{L['email']}</a><br>PEC (certified email): <a href='mailto:{L['pec']}'>{L['pec']}</a></p>"
    + f"<h3>Tax and registration</h3><p>VAT number (Partita IVA): IT {L['vat']}<br>Tax code (Codice fiscale): {L['tax_code']}<br>"
      f"Registered with: {L['register']}, {L['rea']}</p>"
    + f"<h3>Organic control body</h3><p>{L['bio_body']}<br>Code: {L['bio_code']}<br>Origin: {L['bio_origin']}</p>"
    + f"<h3>Responsible for content</h3><p>{L['content_responsible']}, {L['street']}, {L['zip_city']}, Italy</p>"
    + "<h3>Nature of this website</h3><p>This website is purely informational and presents our farm. No products are "
      "offered for sale, no prices are shown and no distance contracts are concluded.</p>"
    + "<h3>Consumer dispute resolution</h3><p>We are neither willing nor obliged to take part in dispute resolution "
      "proceedings before a consumer arbitration board.</p>"
    + "<h3>Note</h3><p>Information on the properties of olive oil is general in nature and does not constitute medical advice.</p>"
    + "<h3>Photo credits</h3>" + credits_list("en") + "<h3>Copyright</h3><p>The texts, images and graphics on this website are protected by "
      "copyright. Any use beyond the limits of copyright law requires our written consent.</p>"
      "<p>The illustrations of people and landscapes are digitally created and partly generated with artificial "
      f"intelligence; the people depicted are fictional.</p>"
      "<p>Font: Cormorant Garamond (SIL Open Font License 1.1), hosted locally.</p>"
    + f"<p class='fineprint'>Last updated: {LEGAL_DATE['en']}</p>"
    + "</div>")

PRIVACY_PAGE = section(
    '<div class="prose legal">'
    + "<h2>1. Controller</h2>"
    + f"<p>{L['company']}, {L['owner']}, {L['street']}, {L['zip_city']}, Italy – Email: {L['email']}, Phone: {L['phone']}.</p>"
    + "<h2>2. At a glance</h2><p>This website uses no cookies, no advertising, no "
      "social media plugins, no maps and no third-party fonts. Fonts are served from our own server. We only process "
      "personal data where technically necessary to provide the website, or when you contact us. For cookie-free visitor statistics we use GoatCounter; IP addresses are not stored (see section 4).</p>"
    + "<h2>3. Hosting and server log files</h2><p>This website is hosted by Hostinger International Ltd., 61 Lordou Vironos Street, "
      "6023 Larnaca, Cyprus. The server is located in France, backups are kept in Lithuania. Hostinger also provides the "
      "network (CDN) that delivers the pages. When you visit the website, the server automatically records technical "
      "data: IP address, date and time, page requested, browser, operating system and referrer URL. This data is used "
      "to run the website securely and reliably.</p>"
      "<p>Legal basis: Art. 6(1)(f) GDPR (legitimate interest in secure and efficient provision).</p>"
    + "<h2>4. Visitor statistics with GoatCounter</h2><p>To find out how many people visit our website and which pages are read, we use the web analytics service GoatCounter (operated by Martin Tournoij, Ireland; servers at Hetzner Online GmbH in Germany and Finland).</p>"
      "<p><strong>What is sent:</strong> when you open a page, your browser sends GoatCounter the page address without parameters (e.g. /en/contact/, but not ?tema=…), the page title, the referrer URL (the page you came from), the screen width and the data every browser sends (IP address, browser identifier, language). GoatCounter also counts clicks on the buttons that lead to the contact form: in the header, in the menu, the floating button and the buttons within the pages. Only the button’s name is sent (e.g. “cta-kopfzeile”).</p>"
      "<p><strong>What is stored:</strong> to recognise repeat views, GoatCounter derives a check value from the IP address and browser identifier. The IP address, browser identifier and this value are held only in working memory and deleted after 8 hours at the latest. Only aggregated figures are stored permanently (e.g. views per page, browser, operating system, country, screen size), without IP address and without visitor ID. No cookies are set; we cannot identify individual persons.</p>"
      "<p>The legal basis is Art. 6(1)(f) GDPR (legitimate interest in evaluating the use of our website with as little data as possible). The counting script is hosted on our own server; the data is processed in the EU. Further information: <a href='https://www.goatcounter.com/help/privacy' rel='noopener'>GoatCounter privacy policy</a>.</p>"
      "<p><strong>Objection:</strong> you can switch off the counting in this browser with one click. Your browser remembers this with the entry “skipgc” in local storage; nothing else is stored. A content blocker or disabled JavaScript also prevents counting.</p>"
      '<p class="gc-optout"><button type="button" class="btn btn--quiet" data-gc-toggle hidden data-label-off="Switch off visitor statistics" data-label-on="Switch visitor statistics back on">Switch off visitor statistics</button> <span data-gc-state data-on="Counting is active in this browser." data-off="Counting is switched off in this browser." role="status"></span></p>'
    + "<h2>5. Contact form</h2>"
    + f"<p>If you write to us using the contact form, your details (email address, subject, message and, if given, name) are "
      f"forwarded to us by email via the service {FP['name']} (USA). The provider may process data in "
      f"the {FP['country']}; transfers are based on the EU-U.S. Data Privacy Framework or EU standard contractual "
      f"clauses (Art. 46 GDPR). Provider’s privacy policy: <a href='{FP['privacy_url']}' rel='noopener'>Formspree privacy policy</a>.</p>"
      "<p>Legal basis: Art. 6(1)(f) GDPR (legitimate interest in answering enquiries); where your enquiry relates to entering into a contract, also Art. 6(1)(b) GDPR. The data is deleted once your enquiry has been dealt with, unless statutory retention "
      "obligations apply.</p>"
      "<p><strong>News about the new oil:</strong> if you choose the subject “News about the new oil” in the form and tick the "
      "corresponding box, we store your email address, your name (if given) and the time of your consent in order to email you "
      "once when the oil from the next harvest has been bottled. We send nothing else. The legal basis is your consent (Art. 6(1)(a) GDPR). It is voluntary and you can withdraw it at any time: "
      f"a short email to {L['email']} is enough. Withdrawal does not affect the lawfulness of processing before it. After that one email "
      "we delete the data, or earlier if you withdraw your consent. We do not pass it on for advertising purposes.</p>"
    + "<h2>6. Contact by email or phone</h2><p>If you contact us by email or phone, we process your details only to "
      "handle your enquiry (Art. 6(1)(b) and (f) GDPR) and delete them when they are no longer needed.</p>"
    + "<h2>7. Cookies and local storage</h2><p>This website sets no cookies and stores no information on your device – the GoatCounter statistics work without them too. "
      "The only exception: if you switch off the statistics (section 4), your browser stores the entry “skipgc” at your request. A cookie banner is not required.</p>"
    + "<h2>8. Your rights</h2><p>You have the right of access (Art. 15), rectification (Art. 16), erasure (Art. 17), "
      "restriction of processing (Art. 18), data portability (Art. 20) and to object (Art. 21 GDPR). You may withdraw "
      "any consent at any time with effect for the future.</p>"
      "<p><strong>Right to object:</strong> you may object at any time, on grounds relating to your particular "
      "situation, to processing based on Art. 6(1)(f) GDPR.</p>"
    + f"<h2>9. Right to lodge a complaint</h2><p>You have the right to lodge a complaint with a data protection "
      f"supervisory authority, in particular in the member state of your residence. Our competent authority is: "
      f"{L['authority_privacy']}.</p>"
    + "<h2>10. Security</h2><p>This website uses SSL/TLS encryption (HTTPS).</p>"
    + "<h2>11. Obligation to provide data</h2><p>You are not obliged to provide us with personal data. In the contact form only your email address and your message are required; for the subject “News about the new oil” only your email address. Your name is optional. Without an email "
      "address we cannot reply to you.</p>"
    + f"<p class='fineprint'>Last updated: {LEGAL_DATE['en']}</p>"
    + "</div>")

PAGES = {
    "home": {
        "badge": 'Olio nuovo · 2026 harvest',
        "title": "Villa Belvedere – Organic Extra Virgin Olive Oil from Monte Pisano",
        "description": "Villa Belvedere: an old farmhouse on Monte Pisano since 1536. Organic extra virgin olive oil, "
                       "378 mg/kg total polyphenols (2026 harvest) – history, olive grove and olive growers.",
        "h1": "These ancient trees found us.",
        "lead": "2,320 olive trees on Monte Pisano, some around 300 years old. We have woken around 450 of them from a deep sleep.",
        "text": "Mezzadri planted the first trees around 1735. In 2026 the awakened trees gave us 380 litres of extra virgin olive oil: fruity, with citrus, freshly cut grass and artichoke.",
        "hero": "ralph-christina-terrazza",
        "hero_alt": "Ralph and Christina Striewski sit smiling on a dry-stone wall beneath an old olive tree at Villa Belvedere; Christina holds a bottle of olive oil",
        "hero_cta": '<p class="hero-cta">' + btn("conte", "Discover the story") + cta("Be the first to hear about the new oil", "nuovo", "home-hero", "btn btn--ghost") + "</p>",
        "images": ["ralph-christina-terrazza", "vista-belvedere-sera", "tramonto-giardino-belvedere", "oliveto-sera-pianura",
                   "notte-pisa-oliveto", "crepuscolo-cipressi", "lanterna-belvedere", "pisa-durante-raccolta", "olive-controluce-sera", "olive-mature-rami"],
        "body": HOME,
    },
    "conte": {
        "title": "The Count’s Oil – Almost 500 Years of Villa Belvedere",
        "description": "A sharecroppers’ farmhouse on Monte Pisano since 1536, an olive grove on lunette since 1735: the "
                       "story of Villa Belvedere, the Counts della Seta and its oil.",
        "h1": "The Count’s Oil", "nav": "The Count’s Oil", "kicker": "Almost five centuries of history",
        "lead": "From sharecroppers’ farmhouse to organic olive grove with its own mill: the story of Villa Belvedere.",
        "hero": "tramonto-olive-silhouette", "hero_alt": "Olive branches with olives silhouetted against the red sunset sky over Belvedere",
        "schema": "Article",
        "images": ["tramonto-olive-silhouette", "ki-mezzadri-ernte", "ki-mezzadri-lunetta", "ki-mezzadri-famiglia", "ki-mezzadri-frantoio", "oliveto-sera-pianura", "olivo-lunetta", "corliano-frantoio-1901", "corliano-facciata", "oliveto-sera-cielo"],
        "body": CONTE,
    },
    "energia": {
        "badge": 'Olio nuovo · 2026 harvest',
        "title": "Oil, Energy of Life – Organic Olive Oil and Polyphenols",
        "description": "What makes an organic extra virgin olive oil with 378 mg/kg total polyphenols (2026 harvest): legal parameters, oleocanthal, "
                       "hydroxytyrosol, early harvest, tasting and storage.",
        "h1": "Oil, Energy of Life", "nav": "Oil, Energy of Life", "kicker": "Organic extra virgin",
        "lead": "Bitter, pungent, fragrant: everything worth knowing about an organic extra virgin olive oil with 378 mg/kg total polyphenols (2026 harvest).",
        "hero": "olio-versato-2026", "hero_alt": "Villa Belvedere olive oil pouring onto a white plate",
        "schema": "Article",
        "images": ["olio-versato-2026", "ulivo-olive-mature-2026", "raccolta-2026-reti"],
        "body": ENERGIA,
    },
    "olivicoltori": {
        "title": "The Olive Growers – Ralph and Christina Striewski",
        "description": "Since 2024 Ralph and Christina Striewski have lived at Villa Belvedere, tending the olive grove "
                       "according to the principles of organic farming. Our story.",
        "h1": "The Olive Growers", "nav": "The Olive Growers", "kicker": "At Belvedere since 2024",
        "lead": "Ralph and Christina Striewski: a new chapter in a story almost five centuries long.",
        "hero": "sera-cipressi-pianura", "hero_alt": "Evening at Villa Belvedere: cypresses and olive trees silhouetted against the sunset over the plain of Pisa",
        "schema": "AboutPage",
        "images": ["sera-cipressi-pianura", "ralph-christina-lunetta", "ralph-christina-olivo", "raccolta-2026-albero"],
        "body": OLIVICOLTORI,
    },
    "contatti": {
        "title": "Contact – Villa Belvedere",
        "description": "Contact Villa Belvedere on Monte Pisano: questions about our organic extra virgin olive oil, the "
                       "history of the Villa or the olive grove.",
        "h1": "Contact", "nav": "Contact", "kicker": "Write to us",
        "lead": "We look forward to your questions.",
        "hero": "tramonto-giardino-belvedere", "hero_alt": "Sunset in the garden of Villa Belvedere over the plain of Pisa",
        "schema": "ContactPage",
        "body": CONTATTI,
    },
    "legal": {
        "title": "Legal notice", "description": "Legal notice (Impressum) of Azienda Agricola Villa Belvedere di Corliano.",
        "h1": "Legal notice", "nav": "Legal notice", "body": LEGAL_PAGE,
    },
    "privacy": {
        "title": "Privacy policy", "description": "Privacy policy under the GDPR of Azienda Agricola Villa Belvedere di Corliano.",
        "h1": "Privacy policy", "nav": "Privacy policy", "body": PRIVACY_PAGE,
    },
    "sitemap": {
        "title": "Site map", "description": "All pages of the Villa Belvedere website at a glance.",
        "h1": "Site map", "nav": "Site map", "body": "",
    },
}
