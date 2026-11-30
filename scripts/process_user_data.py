import os
import zipfile
import json
import re

UPLOAD_DIR = r"C:\Users\Joseph Zen\.gemini\antigravity\brain\8e10a445-5f3c-4b9f-a6cf-84e6e4387436\.user_uploaded"
DOCX1_PATH = os.path.join(UPLOAD_DIR, "media_1796052370050_e3c7e634.docx")
DOCX2_PATH = os.path.join(UPLOAD_DIR, "media_1796052370055_3cb517c8.docx")
PDF_PATH = os.path.join(UPLOAD_DIR, "media_1796052370049_f01d3751.pdf")

PUBLIC_DIR = os.path.join(os.getcwd(), "public", "species")
INTAKE_DIR = os.path.join(os.getcwd(), "content-intake", "images")
os.makedirs(PUBLIC_DIR, exist_ok=True)
os.makedirs(INTAKE_DIR, exist_ok=True)

# 1. Extract PDF JPEGs
with open(PDF_PATH, "rb") as f:
    pdf_bytes = f.read()

start_marker = b"\xff\xd8\xff"
end_marker = b"\xff\xd9"

pdf_images = []
idx = 0
while True:
    s = pdf_bytes.find(start_marker, idx)
    if s == -1:
        break
    e = pdf_bytes.find(end_marker, s)
    if e == -1:
        break
    e += 2
    chunk = pdf_bytes[s:e]
    if len(chunk) > 10000:
        pdf_images.append(chunk)
    idx = e

print(f"Loaded {len(pdf_images)} PDF images.")

# 2. Extract DOCX images
docx1_images = {}
with zipfile.ZipFile(DOCX1_PATH) as z:
    for name in z.namelist():
        if name.startswith("word/media/"):
            docx1_images[os.path.basename(name)] = z.read(name)

docx2_images = {}
with zipfile.ZipFile(DOCX2_PATH) as z:
    for name in z.namelist():
        if name.startswith("word/media/"):
            docx2_images[os.path.basename(name)] = z.read(name)

def save_image(slug, img_bytes):
    filename = f"{slug}.jpg"
    p1 = os.path.join(PUBLIC_DIR, filename)
    p2 = os.path.join(INTAKE_DIR, filename)
    with open(p1, "wb") as f:
        f.write(img_bytes)
    with open(p2, "wb") as f:
        f.write(img_bytes)
    return f"/species/{filename}"

species_list = []

# --- DOCX 1: 9 Specimens ---
docx1_specs = [
    {
        "slug": "butterfly-pea-pukingan",
        "commonName": "Butterfly Pea / Blue Pea / Pukingan",
        "scientificName": "Clitoria ternatea",
        "category": "Flora & Flowers",
        "greekName": "Kleitorís (κλειτορίς), ancient Greek anatomical term referenced in early botanical naming; Ternatea refers to Ternate Island in the Moluccas (Maluku Islands)",
        "latinName": "Clitoria ternatea (ternatea is Neo-Latin for 'of Ternate,' where early European specimens were collected)",
        "origin": "Native to tropical equatorial Asia (including the Philippines and Indonesia) and now widely naturalized across the tropics.",
        "description": "A slender twining perennial vine in the legume family with pinnate green leaves and striking, vivid cobalt-blue pea-shaped flowers featuring a creamy-yellow throat.",
        "funFact": "Its deep blue petals are rich in anthocyanins that act as a natural pH indicator—turning vibrant purple or magenta when lemon juice is added to butterfly pea tea.",
        "img": docx1_images.get("image1.jpg")
    },
    {
        "slug": "katuray-vegetable-hummingbird",
        "commonName": "Vegetable Hummingbird / Katuray / Agati",
        "scientificName": "Sesbania grandiflora",
        "category": "Trees & Ferns",
        "greekName": "None classical Greek (Sesbania is Neo-Latin derived from Arabic saisabān / Persian sīsabān, a traditional name for the plant)",
        "latinName": "Sesbania grandiflora (grandiflora combines Latin grandis 'large' + flos/floris 'flower,' referring to its oversized blossoms)",
        "origin": "Native to Maritime Southeast Asia and northern Australia, widely grown throughout the Philippines.",
        "description": "A fast-growing, soft-wooded small tree with compound feathery leaves and large, drooping, crescent-shaped creamy-white pea flowers.",
        "funFact": "In the Philippines and across Southeast Asia, the large white flowers of katuray are harvested as an edible vegetable—commonly blanched for salads (ensalada) or added to soups.",
        "img": docx1_images.get("image2.jpg")
    },
    {
        "slug": "sensitive-plant-makahiya",
        "commonName": "Sensitive Plant / Bashful Mimosa / Makahiya",
        "scientificName": "Mimosa pudica",
        "category": "Flora & Flowers",
        "greekName": "Mîmos (μῖμος), meaning 'mime' or 'actor' (alluding to the way its leaves 'mimic' animal sensitivity by moving when touched)",
        "latinName": "Mimosa pudica (pudica is Latin for 'bashful,' 'shy,' or 'modest')",
        "origin": "Native to South and Central America, now a widespread pantropical herb across the Philippines and Asia.",
        "description": "A low-growing, prickly creeping herb with finely divided bipinnate leaves composed of rows of small, fern-like green leaflets.",
        "funFact": "When touched, shaken, or warmed, rapid changes in water pressure (turgor) at the base of the leaflets cause the leaves to fold inward and droop within seconds—a defense called thigmonasty that startles herbivores.",
        "img": docx1_images.get("image3.jpg")
    },
    {
        "slug": "pigeon-orchid",
        "commonName": "Pigeon Orchid / Dove Orchid",
        "scientificName": "Dendrobium crumenatum",
        "category": "Flora & Flowers",
        "greekName": "Déndron (δένδρον) meaning 'tree' + bíos (βίος) meaning 'life' ('tree-life,' referring to its epiphytic habit of growing on trees)",
        "latinName": "Dendrobium crumenatum (crumenatum is Latin for 'pouch-like' or 'swollen like a purse,' referring to the swollen base of its stems)",
        "origin": "Native to Southeast Asia, including the Philippines, Malaysia, Indonesia, and southern China.",
        "description": "An epiphytic orchid clinging to rough tree bark with tangled aerial roots, bulbous stem bases, and slender segmented canes bearing alternate, leathery lance-shaped leaves.",
        "funFact": "Pigeon orchids exhibit synchronized mass flowering—triggered precisely nine days after a sudden drop in temperature caused by a tropical rainstorm, opening fragrant white, dove-shaped blooms that last only a single day.",
        "img": docx1_images.get("image4.jpg")
    },
    {
        "slug": "cassava-kamoteng-kahoy",
        "commonName": "Cassava / Manioc / Tapioca Plant / Kamoteng Kahoy",
        "scientificName": "Manihot esculenta",
        "category": "Trees & Ferns",
        "greekName": "None classical Greek (Manihot is Neo-Latin adapted from manioc, a Tupian indigenous name from Brazil)",
        "latinName": "Manihot esculenta (esculenta is Latin for 'edible' or 'fit for food')",
        "origin": "Native to South America (west-central Brazil) and cultivated extensively throughout the Philippines and global tropics.",
        "description": "A woody, upright shrub with scarred, jointed stems and long-stalked, deeply palmate leaves divided into five to nine narrow, lance-shaped lobes.",
        "funFact": "Cassava is one of the world's most drought-tolerant staple crops, storing dense reserves of starch (the source of tapioca and cassava cake) in large underground tuberous roots.",
        "img": docx1_images.get("image5.jpg")
    },
    {
        "slug": "coconut-palm-niyog",
        "commonName": "Coconut Palm (seedling) / Niyog",
        "scientificName": "Cocos nucifera",
        "category": "Trees & Ferns",
        "greekName": "None classical Greek (Cocos derives from Portuguese/Spanish coco, meaning 'grinning face' or 'skull,' referring to the three 'eyes' on the coconut shell)",
        "latinName": "Cocos nucifera (nucifera combines Latin nux/nucis 'nut' + ferre 'to bear,' meaning 'nut-bearing')",
        "origin": "Native to the coastal Indo-Pacific region (including Maritime Southeast Asia and the Philippines).",
        "description": "A young palm seedling emerging from soil with pleated, glossy green fronds that begin splitting from broad juvenile blades into narrow pinnate leaflets.",
        "funFact": "Often called the 'Tree of Life' in the Philippines, every part of the coconut palm is utilized—and its buoyant, fibrous husk allows coconuts to float across oceans for months and sprout on distant shores.",
        "img": docx1_images.get("image6.jpg")
    },
    {
        "slug": "siam-weed-hagonoy",
        "commonName": "Siam Weed / Devil Weed / Hagonoy",
        "scientificName": "Chromolaena odorata",
        "category": "Flora & Flowers",
        "greekName": "Chrôma (χρῶμα) meaning 'color' + chlaîna (χλαῖνα) meaning 'cloak/mantle' (referring to the colored bracts surrounding its flower heads)",
        "latinName": "Chromolaena odorata (odorata is Latin for 'fragrant' or 'scented,' referring to the pungent aroma of its crushed leaves)",
        "origin": "Native to the Americas (from Florida and Mexico to South America), now widely naturalized across tropical Asia and the Philippines.",
        "description": "A fast-growing herbaceous perennial shrub with soft green stems and opposite, triangular-to-diamond-shaped leaves with coarsely toothed margins and three prominent veins.",
        "funFact": "When crushed between the fingers, Chromolaena odorata leaves release a sharp, distinctive medicinal scent and are traditionally used in rural Philippine folk medicine as a poultice for minor cuts and wounds.",
        "img": docx1_images.get("image7.jpg")
    },
    {
        "slug": "little-ironweed-tagulinaw",
        "commonName": "Little Ironweed / Ash-Colored Fleabane / Tagulinaw",
        "scientificName": "Cyanthillium cinereum",
        "category": "Flora & Flowers",
        "greekName": "Kýanos (κύανος) meaning 'dark blue/violet' + anthýllion (ἀνθύλλιον) meaning 'little flower'",
        "latinName": "Cyanthillium cinereum (cinereum is Latin for 'ash-colored' or 'ash-gray,' referring to the fine grayish hairs on its stems and foliage)",
        "origin": "Native to tropical Asia, Africa, and Australia, commonly found in meadows, roadsides, and gardens across the Philippines.",
        "description": "A slender, branching annual herb in the aster family bearing small, tubular purplish-white florets that mature into fluffy white dandelion-like seed heads (pappus).",
        "funFact": "Its airy, parachute-like white seed tufts catch even the lightest breeze to disperse seeds far and wide, and the whole plant has long been used in traditional herbal teas across Asia.",
        "img": docx1_images.get("image8.jpg")
    },
    {
        "slug": "ivy-gourd-tamling",
        "commonName": "Ivy Gourd / Scarlet Gourd / Tamling",
        "scientificName": "Coccinia grandis",
        "category": "Flora & Flowers",
        "greekName": "Kókkos (κόκκος) meaning 'berry' or 'scarlet grain' (via Latin coccinus, referring to the bright red color of its fully ripe fruit)",
        "latinName": "Coccinia grandis (grandis is Latin for 'large' or 'great')",
        "origin": "Native to tropical Africa and tropical Asia (from India through Southeast Asia and the Philippines).",
        "description": "A vigorous climbing vine in the gourd family with coiled tendrils, angular heart-to-ivy-shaped toothed green leaves, and smooth oval berries that transition from dark green to bright scarlet when ripe.",
        "funFact": "Ivy gourd is a classic 'backyard vine' in tropical Asia—its young shoots and unripe green fruits are cooked like mini-cucumbers in stir-fries and curries, while birds eagerly disperse the seeds of its sweet red berries.",
        "img": docx1_images.get("image9.jpg")
    }
]

# --- DOCX 2: 30 Specimens ---
docx2_specs = [
    {
        "slug": "flame-of-the-woods-santan",
        "commonName": "Flame of the Woods / Jungle Flame / Santan",
        "scientificName": "Ixora coccinea",
        "category": "Flora & Flowers",
        "greekName": "None directly classical Greek (the genus name is widely thought to derive from Īśvara, the Sanskrit name of Lord Shiva, adapted into botanical Latin)",
        "latinName": "Ixora coccinea (coccinea is Neo-Latin from coccinus, meaning 'scarlet' or 'crimson-red')",
        "origin": "Native to southern India, Sri Lanka, and parts of Southeast Asia.",
        "description": "An evergreen tropical shrub featuring dense, rounded clusters of small four-petaled scarlet or coral-red tubular flowers above glossy, leathery dark-green leaves.",
        "funFact": "In tropical gardens, its sweet nectar attracts butterflies and hummingbirds, and children in many regions suck nectar straight from the base of its tiny tubular blooms.",
        "img": docx2_images.get("image1.jpg")
    },
    {
        "slug": "garden-croton-variegated",
        "commonName": "Garden Croton / Variegated Croton",
        "scientificName": "Codiaeum variegatum",
        "category": "Flora & Flowers",
        "greekName": "Krotṓn (κροτών), meaning 'tick' (alluding to the tick-like shape/size of seeds in related Croton taxa)",
        "latinName": "Codiaeum variegatum (variegatum is Latin for 'variegated' or 'diversely colored')",
        "origin": "Native to insular Southeast Asia, northern Australia, and the western Pacific islands.",
        "description": "A woody tropical shrub prized for bold, leathery leaves splashed with greens, oranges, yellows, and reds, sending up tall spikes of delicate white star-like florets.",
        "funFact": "Crotons are famous for shifting leaf colors depending on sunlight intensity and soil conditions—more sun generally brings out brighter reds, oranges, and yellows.",
        "img": docx2_images.get("image2.jpg")
    },
    {
        "slug": "straight-edge-red-parasol-dragonfly",
        "commonName": "Straight-Edge Red Parasol / Red-Winged Dragonfly",
        "scientificName": "Neurothemis terminata",
        "category": "Insects",
        "greekName": "Derived from Greek roots commonly used in odonate taxonomy (neuron meaning 'nerve/vein' and themis meaning 'law/order' or personified right, referring to wing venation/structure)",
        "latinName": "Neurothemis terminata (terminata is Latin meaning 'bounded,' 'ended,' or 'terminated,' referring to the distinct dark/translucent wing markings)",
        "origin": "Widely distributed across tropical and subtropical Asia, from Southeast Asia and the Philippines to parts of East Asia and Oceania.",
        "description": "A medium-sized dragonfly with amber-brown or reddish-brown banded wings and clear tips; while mature males turn deep red overall, females and younger individuals display warm golden-amber or brownish tones.",
        "funFact": "Dragonflies have nearly 360-degree vision thanks to large compound eyes made of thousands of ommatidia, making them nimble aerial hunters of mosquitoes and small insects.",
        "img": docx2_images.get("image3.jpg")
    },
    {
        "slug": "papaya-pawpaw",
        "commonName": "Papaya / Pawpaw",
        "scientificName": "Carica papaya",
        "category": "Trees & Ferns",
        "greekName": "Karíkē (καρική), an ancient Greek term referring to a type of fig",
        "latinName": "Carica papaya (carica from Latin carica, a kind of fig, paired with papaya from Arawakan/Taíno)",
        "origin": "Domesticated in Mesoamerica (southern Mexico and Central America) and now cultivated across tropical regions worldwide.",
        "description": "A fast-growing, tree-like herbaceous plant with a single unbranched, scarred stem topped by large palmate leaves and clusters of oblong green fruits that ripen to yellow-orange.",
        "funFact": "Papaya trees can produce male, female, or hermaphrodite flowers—and their milky sap contains papain, a natural enzyme widely used as a meat tenderizer.",
        "img": docx2_images.get("image4.jpg")
    },
    {
        "slug": "crepe-jasmine-pandakaki",
        "commonName": "Crepe Jasmine / Pinwheel Jasmine / Pandakaki",
        "scientificName": "Tabernaemontana divaricata",
        "category": "Flora & Flowers",
        "greekName": "None classical Greek (the genus honors German botanist Jakob Theodor von Bergzabern, Latinized as Tabernaemontanus)",
        "latinName": "Tabernaemontana divaricata (divaricata is Latin for 'spreading wide' or 'divergent,' describing its branching/petal spread)",
        "origin": "Native to South and Southeast Asia (including India and surrounding tropical regions).",
        "description": "An evergreen shrub with glossy dark-green leaves, white milky sap, and pure white five-petaled pinwheel-shaped flowers that often release a gentle fragrance in the evening.",
        "funFact": "Because its five twisted petals resemble a spinning pinwheel, it is commonly called 'pinwheel flower' and is a staple in tropical hedges and home yards.",
        "img": docx2_images.get("image5.jpg")
    },
    {
        "slug": "okra-ladys-finger",
        "commonName": "Okra / Lady's Finger / Gumbo",
        "scientificName": "Abelmoschus esculentus",
        "category": "Flora & Flowers",
        "greekName": "None classical Greek (Abelmoschus is Neo-Latin adapted from Arabic abū l-misk, meaning 'father of musk,' referring to musky-scented seeds)",
        "latinName": "Abelmoschus esculentus (esculentus is Latin for 'edible' or 'fit for food')",
        "origin": "Originated in tropical Africa/Northeast Africa (widely cultivated since antiquity across Africa, the Middle East, and South Asia).",
        "description": "An upright, warm-season annual vegetable in the mallow family with lobed leaves, hibiscus-like blossoms, and ridged, tapered green seed pods.",
        "funFact": "Okra pods grow remarkably fast once flowering begins—farmers often harvest them every couple of days so they stay tender before becoming overly fibrous.",
        "img": docx2_images.get("image6.jpg")
    },
    {
        "slug": "common-zinnia",
        "commonName": "Common Zinnia / Youth-and-Old-Age",
        "scientificName": "Zinnia elegans",
        "category": "Flora & Flowers",
        "greekName": "None classical Greek (named after German botanist Johann Gottfried Zinn)",
        "latinName": "Zinnia elegans (elegans is Latin for 'elegant' or 'graceful')",
        "origin": "Native to Mexico and parts of Central/South America.",
        "description": "A sun-loving flowering annual with sturdy stems, opposite rough-textured leaves, and daisy-like flower heads in vivid pinks, reds, corals, and oranges around a central disc.",
        "funFact": "Zinnias are magnets for pollinators—especially butterflies—and continuous deadheading (snipping spent blooms) encourages the plant to keep producing flowers all season.",
        "img": docx2_images.get("image7.jpg")
    },
    {
        "slug": "variegated-gandarusa",
        "commonName": "Variegated Gandarusa / Willow-Leaved Justicia",
        "scientificName": "Justicia gendarussa (variegated cultivar)",
        "category": "Flora & Flowers",
        "greekName": "None classical Greek (Justicia honors Scottish horticulturist James Justice; gendarussa derives from an Indonesian/Malay name)",
        "latinName": "Justicia gendarussa",
        "origin": "Native to tropical Asia, including parts of Southeast Asia and southern China.",
        "description": "A slender-leaved shrub with narrow, lance-shaped foliage; this variegated form displays silvery-white and creamy margins contrasting against soft green centers.",
        "funFact": "It roots readily from stem cuttings and is frequently grown along garden borders to add cool, light-reflecting foliage contrast among solid-green plants.",
        "img": docx2_images.get("image8.jpg")
    },
    {
        "slug": "golden-speckled-croton",
        "commonName": "Golden/Yellow Speckled Croton ('Sunny Star' type)",
        "scientificName": "Codiaeum variegatum",
        "category": "Flora & Flowers",
        "greekName": "Krotṓn (κροτών), meaning 'tick' (from its genus etymology)",
        "latinName": "Codiaeum variegatum",
        "origin": "Native to insular Southeast Asia, northern Australia, and the western Pacific.",
        "description": "A colorful shrub with narrow, glossy leaves heavily splashed and speckled with bright golden-yellow over deep green.",
        "funFact": "Like other Codiaeum variegatum varieties, its sap contains milky latex and compounds that can irritate sensitive skin, so pruning is best done with care.",
        "img": docx2_images.get("image9.jpg")
    },
    {
        "slug": "indian-spurge-tree-grasshopper",
        "commonName": "Indian Spurge Tree / Milk Hedge (with grasshopper)",
        "scientificName": "Euphorbia neriifolia",
        "category": "Trees & Ferns",
        "greekName": "Euphórbion (εὐφόρβιον), ancient Greek name for the plant/its medicinal milky sap (traditionally linked to Euphorbus, physician to King Juba II of Mauretania)",
        "latinName": "Euphorbia neriifolia (neriifolia combines Latin nerium, 'oleander,' and folium, 'leaf,' referring to leaves resembling oleander)",
        "origin": "Native to South and Southeast Asia.",
        "description": "A thick, fleshy, succulent-like shrub or small tree with paired spines along leaf nodes and paddle-shaped green leaves exuding white latex when cut.",
        "funFact": "Its white latex is a classic defense mechanism in the spurge family—sticky and caustic/irritating—which deters many herbivores, though hardy insects like grasshoppers still perch on and navigate its foliage.",
        "img": docx2_images.get("image10.jpg")
    },
    {
        "slug": "lynx-spider-orange-spotted",
        "commonName": "Lynx Spider (Orange-spotted/striped form)",
        "scientificName": "Oxyopes sp. (family Oxyopidae)",
        "category": "Arachnids",
        "greekName": "Oxýōps (ὀξυώψ), meaning 'sharp-sighted' (from oxýs 'sharp' + ṓps 'eye/sight')",
        "latinName": "Oxyopes (botanical/zoological Neo-Latin derived directly from the Greek oxýōps)",
        "origin": "Cosmopolitan across warm, temperate, and tropical regions worldwide (especially diverse in tropical Asia).",
        "description": "An agile, small-to-medium hunting spider with long spiny legs and a bright orange-and-black patterned body, perched here in the gap of a fenestrated leaf.",
        "funFact": "Unlike orb-weaving spiders, lynx spiders do not build webs to trap prey; instead, they rely on keen eyesight and cat-like leaps to ambush insects directly on leaves and stems.",
        "img": docx2_images.get("image11.jpg")
    },
    {
        "slug": "dragon-tail-plant-cebu-blue",
        "commonName": "Dragon-Tail Plant / Cebu Blue / Centipede Tongavine",
        "scientificName": "Epipremnum pinnatum",
        "category": "Trees & Ferns",
        "greekName": "Epí (ἐπί) meaning 'upon' + prémnon (πρέμνον) meaning 'stump' or 'tree trunk' (referring to its habit of climbing up tree trunks)",
        "latinName": "Epipremnum pinnatum (pinnatum is Latin for 'feathered' or 'pinnate,' referring to the deeply divided leaf lobes)",
        "origin": "Native to Southeast Asia (including the Philippines), northern Australia, and the western Pacific islands.",
        "description": "A climbing tropical aroid with glossy green leaves that develop deep, feather-like splits (fenestrations) as the vine climbs upward against rough bark.",
        "funFact": "Juvenile Epipremnum pinnatum plants have solid, unsplit leaves—they only develop their dramatic dragon-tail splits once they find a tree trunk to climb toward brighter light.",
        "img": docx2_images.get("image12.jpg")
    },
    {
        "slug": "artists-bracket-fungus",
        "commonName": "Artist's Bracket / Shelf Fungus / Polypore Conk",
        "scientificName": "Ganoderma sp. (likely Ganoderma applanatum)",
        "category": "Fungi & Mushrooms",
        "greekName": "Gános (γάνος) meaning 'brightness' or 'sheen' + dérma (δέρμα) meaning 'skin' (referring to the shiny or varnished upper crust of many species)",
        "latinName": "Ganoderma (applanatum is Latin for 'flattened')",
        "origin": "Cosmopolitan in forested regions worldwide, growing on decaying or wounded hardwood trunks and roots.",
        "description": "A woody, shelf-like bracket fungus protruding horizontally from dark tree bark, featuring a dark brownish-black upper surface with a pale cream-white growing rim.",
        "funFact": "The pale underside of Ganoderma applanatum bruises dark brown immediately when scratched, which is why artists have historically etched detailed drawings onto dried conks—earning it the nickname 'artist's conk.'",
        "img": docx2_images.get("image13.jpg")
    },
    {
        "slug": "green-bottle-fly-metallic",
        "commonName": "Green Bottle Fly / Metallic Blow Fly",
        "scientificName": "Lucilia sp. (family Calliphoridae)",
        "category": "Insects",
        "greekName": "None classical Greek for the genus (Calliphoridae comes from Greek kállos 'beauty' + phérō 'to bear')",
        "latinName": "Lucilia (from Latin lux / lucere, meaning 'light' or 'to shine,' referring to its gleaming metallic body)",
        "origin": "Widely distributed across tropical, subtropical, and temperate regions worldwide.",
        "description": "A medium-sized fly resting on a dry twig, easily recognized by its brilliant metallic blue-green thorax and abdomen, large reddish-brown eyes, and clear veined wings.",
        "funFact": "Despite their reputation as nuisance insects, green bottle flies are important ecological decomposers and pollinators—and sterile larvae of Lucilia sericata are even used in modern medicine ('maggot therapy') to clean stubborn wounds.",
        "img": docx2_images.get("image14.jpg")
    },
    {
        "slug": "pantropical-huntsman-spider",
        "commonName": "Pantropical Huntsman Spider / Cane Spider",
        "scientificName": "Heteropoda venatoria",
        "category": "Arachnids",
        "greekName": "Héteros (ἕτερος) meaning 'different/other' + poús / podós (πούς / ποδός) meaning 'foot/leg' (referring to variations in leg proportions)",
        "latinName": "Heteropoda venatoria (venatoria is Latin for 'of hunting' or 'belonging to a hunter')",
        "origin": "Native to tropical Asia (including Southeast Asia and the Philippines), now established across pantropical regions worldwide.",
        "description": "A large, flattened, mottled brown-and-tan spider with long, spiny, crab-like legs held sideways and a pale cream band across the front of its face.",
        "funFact": "Huntsman spiders don't weave webs to catch prey—they rely on bursts of speed and sideways-angled joints to sprint across bark and leaves, hunting cockroaches and other insects.",
        "img": docx2_images.get("image15.jpg")
    },
    {
        "slug": "yam-hawk-moth-mating-pair",
        "commonName": "Yam Hawk Moth / Pale Brown Hawk Moth (mating pair)",
        "scientificName": "Theretra nessus",
        "category": "Insects",
        "greekName": "Thērḗtēr (θηρητήρ), meaning 'hunter'",
        "latinName": "Theretra nessus (nessus references Nessus, a centaur in classical Greco-Roman mythology)",
        "origin": "Widely distributed across the Indo-Australian tropics, from India, Southeast Asia, and the Philippines to Japan and northern Australia.",
        "description": "Two streamlined hawk moths joined end-to-end while mating on a leaf, showing olive-brown swept-back forewings, white-bordered thoraxes, and golden-orange sides along their tapered abdomens.",
        "funFact": "Yam hawk moths are powerhouse flyers that hover like hummingbirds at dusk and dawn while sipping nectar through a long, coiled proboscis.",
        "img": docx2_images.get("image16.jpg")
    },
    {
        "slug": "owlet-moth-caterpillar",
        "commonName": "Owlet Moth Caterpillar (Hibiscus Caterpillar)",
        "scientificName": "Xanthodes transversa",
        "category": "Insects",
        "greekName": "Xanthós (ξανθός) meaning 'yellow' + eîdos (εἶδος) meaning 'form/appearance'",
        "latinName": "Xanthodes transversa (transversa is Latin for 'crosswise' or 'transverse,' describing the bold dark cross-bands on the adult yellow moth's wings)",
        "origin": "Native to South and Southeast Asia, extending into East Asia and northern Australia.",
        "description": "A strikingly patterned caterpillar feeding on a lobed mallow-family leaf, displaying a bright red-orange head capsule, a vibrant yellow dorsal stripe, black-and-white checkered flanks, and sparse fine hairs.",
        "funFact": "Caterpillars in the genus Xanthodes specialize on plants in the mallow family (Malvaceae)—such as wild hibiscus, urena, and okra—and eventually pupate into bright lemon-yellow moths with crisp brown V-shaped wing stripes.",
        "img": docx2_images.get("image17.jpg")
    },
    {
        "slug": "red-pumpkin-beetle",
        "commonName": "Red Pumpkin Beetle / Leaf Beetle",
        "scientificName": "Aulacophora foveicollis",
        "category": "Insects",
        "greekName": "Aûlax (αὖλαξ) meaning 'furrow/groove' + phorós (φορός) meaning 'bearing' (referring to a transverse groove across the pronotum)",
        "latinName": "Aulacophora foveicollis (foveicollis combines Latin fovea 'small pit' + collis 'neck/thorax')",
        "origin": "Widely distributed across tropical and subtropical Asia, the Mediterranean region, and parts of Africa.",
        "description": "A small, oval, glossy orange-amber beetle with thread-like antennae and dark eyes, resting beside chew marks along a green leaf blade.",
        "funFact": "When startled or disturbed, leaf beetles in this group often perform 'thanatosis'—instantly tucking their legs and dropping off the leaf to play dead in the undergrowth.",
        "img": docx2_images.get("image18.jpg")
    },
    {
        "slug": "female-huntsman-spider-egg-sac",
        "commonName": "Female Huntsman Spider carrying her egg sac",
        "scientificName": "Heteropoda sp. (family Sparassidae)",
        "category": "Arachnids",
        "greekName": "Héteros (ἕτερος) 'different' + poús (πούς) 'foot' (genus Heteropoda); sparássō (σπαράσσω) 'to tear/rend' (family Sparassidae)",
        "latinName": "Heteropoda (Neo-Latin compound from Greek roots)",
        "origin": "Tropical Asia and pantropical regions worldwide.",
        "description": "A speckled grayish-brown huntsman spider clinging to the underside of a young bronze-tinted leaf while cradling a large, round, pillow-like white silk egg sac underneath her body with her pedipalps and front legs.",
        "funFact": "A female huntsman spider guards her flat, disc-shaped egg sac tirelessly for several weeks without eating, fiercely defending it until hundreds of tiny spiderlings emerge.",
        "img": docx2_images.get("image19.jpg")
    },
    {
        "slug": "taro-elephant-ear-gabi",
        "commonName": "Taro / Elephant Ear / Gabi",
        "scientificName": "Colocasia esculenta",
        "category": "Flora & Flowers",
        "greekName": "Kolokasía (κολοκασία), ancient Greek name for the edible root/lotus-like aquatic plant",
        "latinName": "Colocasia esculenta (esculenta is Latin for 'edible' or 'fit for food')",
        "origin": "Native to tropical South and Southeast Asia, and one of the oldest cultivated root crops in human history.",
        "description": "A lush tropical herbaceous plant with dark purplish-red petioles (leaf stalks) attached near the center of large, heart-shaped, matte-green peltate leaves.",
        "funFact": "Taro leaves are naturally superhydrophobic—microscopic wax crystals cause raindrops to bead up into silvery spheres and roll right off, taking dust and spores with them.",
        "img": docx2_images.get("image20.jpg")
    },
    {
        "slug": "white-field-woodland-mushroom",
        "commonName": "White Field / Woodland Mushroom",
        "scientificName": "Leucoagaricus sp. / Agaricus sp.",
        "category": "Fungi & Mushrooms",
        "greekName": "Leukós (λευκός) meaning 'white' + agarikón (ἀγαρικόν), ancient Greek name for a tree fungus (from Agaria in Sarmatia)",
        "latinName": "Leucoagaricus (Neo-Latin derived from Greek leukós + agarikón)",
        "origin": "Cosmopolitan in moist woodland soil and leaf litter across tropical and temperate regions worldwide.",
        "description": "A small, smooth, dome-capped white mushroom with a faint buff-tan center, emerging from damp leaf litter beneath a decaying log.",
        "funFact": "Mushrooms are just the temporary fruiting bodies of a vast underground network of thread-like mycelium that breaks down dead leaves and wood, recycling nutrients back into forest soil.",
        "img": docx2_images.get("image21.jpg")
    },
    {
        "slug": "spotted-orb-weaver",
        "commonName": "Spotted Orb-Weaver / Tropical Orb-Weaver",
        "scientificName": "Neoscona sp.",
        "category": "Arachnids",
        "greekName": "Néos (νέος) meaning 'new' + skônos (σκῶνος) / kônos (κῶνος) meaning 'cone' or 'pointed' (combined in Neo-Latin taxonomy)",
        "latinName": "Neoscona (punctigera is Latin for 'bearing spots/punctures')",
        "origin": "Widely distributed across tropical and subtropical Asia, the Pacific, and pantropical regions worldwide.",
        "description": "A stout, hairy, bark-brown orb-weaving spider with a rounded, textured abdomen and tucked, spiny legs resting on a broad leaf beside silk threads.",
        "funFact": "Many Neoscona orb-weavers build large vertical wheel-shaped webs at dusk to catch nocturnal moths and beetles, then eat their own silk web at dawn to recycle its proteins while hiding motionless on a leaf during the day.",
        "img": docx2_images.get("image22.jpg")
    },
    {
        "slug": "false-bird-of-paradise-heliconia",
        "commonName": "False Bird of Paradise / Golden Lobster-Claw Heliconia",
        "scientificName": "Heliconia psittacorum",
        "category": "Flora & Flowers",
        "greekName": "Helikṓn (Ἑλικών), Mount Helicon in Greece, mythical home of the Muses (alluding to its botanical kinship with bananas, genus Musa)",
        "latinName": "Heliconia psittacorum (psittacorum is Neo-Latin from Greek psíttakos, meaning 'of parrots,' referring to its vivid tropical colors)",
        "origin": "Native to northern South America and the Caribbean, and widely cultivated as an ornamental plant across the Philippines and tropical Asia.",
        "description": "An upright, banana-like tropical perennial with broad, parallel-veined green leaves and a zigzagging inflorescence of boat-shaped golden-orange bracts cradling clusters of tubular yellow-orange flowers.",
        "funFact": "Heliconia bracts act like colorful cups that hold rainwater and shelter tiny aquatic micro-ecosystems—including insect larvae and tree frogs—while attracting sunbirds and hummingbirds.",
        "img": docx2_images.get("image23.jpg")
    },
    {
        "slug": "golden-silk-orb-weaver",
        "commonName": "Golden Silk Orb-Weaver / Giant Wood Spider",
        "scientificName": "Nephila pilipes",
        "category": "Arachnids",
        "greekName": "Néphō (νέφω) meaning 'to spin' + phílos (φίλος) meaning 'loving/fond of' ('fond of spinning')",
        "latinName": "Nephila pilipes (pilipes combines Latin pilus 'hair' + pes 'foot,' referring to fuzzy leg tufts in younger stages)",
        "origin": "Native across South, East, and Southeast Asia (including the Philippines) to northern Australia.",
        "description": "A long-legged orb-weaver suspended in an aerial web against bright foliage, showing a glowing orange-amber underside, dark-banded joints, and a patterned oblong abdomen.",
        "funFact": "Golden orb-weavers spin silk tinted with golden carotenoids that looks like fine gold thread in sunlight—and is strong enough that fishermen in parts of the Indo-Pacific have historically woven it into small nets and lures.",
        "img": docx2_images.get("image24.jpg")
    },
    {
        "slug": "red-margined-assassin-bug",
        "commonName": "Red-Margined Assassin Bug / Harpactorine Assassin Bug",
        "scientificName": "Sycanus sp. or Rhynocoris sp.",
        "category": "Insects",
        "greekName": "Rhýnchos (ῥύγχος) meaning 'snout/beak' + kóris (κόρις) meaning 'bug' (for Rhynocoris); Sýkanos (Σύκανος) is a classical Greek proper name",
        "latinName": "Reduviidae derives from Latin reduvia ('hangnail' or 'remnant,' referring to the lateral abdominal segments)",
        "origin": "Native to tropical South and Southeast Asia, including the Philippines.",
        "description": "A sleek, predatory true bug perched on a green leaf, distinguished by a glossy blue-black head and thorax, a bright crimson-red border along the abdomen, and red-banded hind legs.",
        "funFact": "Assassin bugs are beneficial garden predators that ambush caterpillars and beetles, using a curved, needle-like beak (rostrum) to inject paralyzing enzymes before feeding.",
        "img": docx2_images.get("image25.jpg")
    },
    {
        "slug": "short-horned-grasshopper",
        "commonName": "Short-Horned Grasshopper / Rice or Meadow Grasshopper",
        "scientificName": "Acrididae family (e.g., Catantops sp.)",
        "category": "Insects",
        "greekName": "Akrís / Akrídos (ἀκρίς / ἀκρίδος), ancient Greek word for 'grasshopper' or 'locust'",
        "latinName": "Acrididae (Neo-Latin family name derived from Greek akrís)",
        "origin": "Cosmopolitan across grasslands, forest edges, and agricultural landscapes throughout tropical Asia and worldwide.",
        "description": "A compact, mottled earth-brown grasshopper with short antennae, large compound eyes, and muscular, dark-banded hind jumping legs resting on a broad veined leaf.",
        "funFact": "A grasshopper's hind legs work like biological catapults—a specialized spring-like protein called resilin stores elastic energy before release, launching the insect up to 20 times its own body length.",
        "img": docx2_images.get("image26.jpg")
    },
    {
        "slug": "amber-winged-marsh-hawk-dragonfly",
        "commonName": "Amber-Winged / Red-Veined Marsh Hawk Dragonfly",
        "scientificName": "Neurothemis sp. (Neurothemis fluctuans)",
        "category": "Insects",
        "greekName": "Neûron (νεῦρον) meaning 'nerve/vein' + Thémis (Θέμις) meaning 'order/law' (referring to the intricate, dense network of wing veins)",
        "latinName": "Neurothemis (fluctuans is Latin for 'waving' or 'undulating')",
        "origin": "Native to tropical South and Southeast Asia, including the Philippine archipelago.",
        "description": "A golden-amber dragonfly clinging to a slender vine stem, featuring finely reticulated (net-veined) amber wings with clear rounded tips, green-and-reddish compound eyes, and a black-spotted golden abdomen.",
        "funFact": "Unlike many dragonflies with sparse wing cells, Neurothemis species have ultra-dense, lace-like wing venation that gives their wings a stained-glass shimmer in sunlight.",
        "img": docx2_images.get("image27.jpg")
    },
    {
        "slug": "weaver-ant-hantik",
        "commonName": "Weaver Ant / Asian Red Weaver Ant (Hantik)",
        "scientificName": "Oecophylla smaragdina",
        "category": "Insects",
        "greekName": "Oîkos (οἶκος) meaning 'house/nest' + phýllon (φύλλον) meaning 'leaf' ('leaf-house,' referring to nests woven from living leaves)",
        "latinName": "Oecophylla smaragdina (smaragdina is Latin from Greek smáragdos, meaning 'emerald-green,' named after the green-tinted queens)",
        "origin": "Native to tropical Asia and northern Australia, including India, Southeast Asia, and the Philippines.",
        "description": "A group of slender, long-legged reddish-orange arboreal ants cooperating along moss-covered tree bark to transport prey back to their colony.",
        "funFact": "Weaver ants build aerial nests by forming living chains of workers to pull leaves together, then gently squeezing their own larvae like glue guns to weave the leaf edges shut with larval silk.",
        "img": docx2_images.get("image28.jpg")
    },
    {
        "slug": "clustered-wood-decay-mushroom",
        "commonName": "Clustered Wood-Decay Mushroom / Tropical Brittlestem",
        "scientificName": "Psathyrella sp. (order Agaricales)",
        "category": "Fungi & Mushrooms",
        "greekName": "Psathyrós (ψαθυρός) meaning 'friable' or 'crumbly' (for Psathyrella)",
        "latinName": "Psathyrella (Neo-Latin diminutive derived from Greek psathyrós, referring to fragile caps and stems)",
        "origin": "Cosmopolitan in moist tropical and temperate forests, growing densely on decaying wood, roots, and leaf litter.",
        "description": "A dense cluster of pale cream-to-tan mushrooms with wavy, shallowly depressed caps, brownish centers, and slender whitish stems emerging from rotting bark.",
        "funFact": "Saprobic wood mushrooms like these produce specialized lignin- and cellulose-digesting enzymes—making them nature's primary recyclers that turn fallen timber back into rich forest humus.",
        "img": docx2_images.get("image29.jpg")
    },
    {
        "slug": "orange-leaf-beetle",
        "commonName": "Orange Leaf Beetle / Pumpkin Beetle",
        "scientificName": "Aulacophora sp.",
        "category": "Insects",
        "greekName": "Aûlax (αὖλαξ) meaning 'furrow/groove' + phorós (φορός) meaning 'bearing'",
        "latinName": "Aulacophora (indica is Latin for 'of India/Indies')",
        "origin": "Widespread across tropical and subtropical Asia, including the Philippines.",
        "description": "A small, glossy amber-orange leaf beetle with long slender antennae and green-tinted legs perched right along the freshly chewed margin of a green leaf.",
        "funFact": "Adult Aulacophora beetles often chew characteristic semicircular trenches into leaves before feeding—a clever trick that severs the leaf's sap veins and reduces the flow of sticky or bitter plant defense chemicals.",
        "img": docx2_images.get("image30.jpg")
    }
]

# --- PDF: 6 Unique Specimens ---
pdf_unique_specs = [
    {
        "slug": "mother-of-cocoa-kakawate",
        "commonName": "Mother of Cocoa / Kakawate",
        "scientificName": "Gliricidia sepium",
        "category": "Trees & Ferns",
        "greekName": "None (The genus name is built from Latin roots)",
        "latinName": "glis = 'dormouse' + caedere = 'to kill' (the bark was used as rat poison); sepium = 'of hedges'",
        "origin": "Native to Mexico and Central America; widely planted across tropical Asia, including the Philippines.",
        "description": "Fast-growing leguminous tree with pinnate leaves of pointed, oval leaflets. Often planted as a living fence, shade tree or support for crops.",
        "funFact": "It fixes nitrogen in the soil, and its leaves are used as green manure to feed other crops.",
        "img": pdf_images[0] # Photo 1
    },
    {
        "slug": "katuray-whole-tree",
        "commonName": "Katuray Tree (Whole Plant Form)",
        "scientificName": "Sesbania grandiflora",
        "category": "Trees & Ferns",
        "greekName": "None (Name is of Arabic/Persian origin 'sesban')",
        "latinName": "grandiflora = 'large-flowered'",
        "origin": "Southeast Asia; widely cultivated in tropical regions.",
        "description": "Young tree seen from a distance, with long feathery leaves made of many small oblong leaflets. A single cream flower can be seen hanging near the center of the plant.",
        "funFact": "It grows very fast and can reach several meters in only a couple of years, which makes it good for shade and as a living fence.",
        "img": pdf_images[3] # Photo 4
    },
    {
        "slug": "wave-moth-geometridae",
        "commonName": "Wave Moth",
        "scientificName": "Family Geometridae (subfamily Sterrhinae)",
        "category": "Insects",
        "greekName": "geometres (γεωμέτρης) = 'earth measurer'; Lepidoptera: lepis (λεπίς) = 'scale' + pteron (πτερόν) = 'wing'",
        "latinName": "Idaea from Mount Ida; Scopula = 'little broom'",
        "origin": "Geometrid moths live worldwide; this type is common in tropical Asia.",
        "description": "A small, pale cream moth with thin, fine wavy lines on its wings and tiny dark dots. It rests with its wings spread flat.",
        "funFact": "The caterpillars of this family are called loopers or inchworms because they move as if measuring the ground.",
        "img": pdf_images[4] # Photo 5
    },
    {
        "slug": "cinnabar-bracket-fungus",
        "commonName": "Cinnabar Bracket Fungus",
        "scientificName": "Pycnoporus sanguineus",
        "category": "Fungi & Mushrooms",
        "greekName": "pyknos (πυκνός) = 'dense' + poros (πόρος) = 'pore'",
        "latinName": "sanguineus = 'blood-red'",
        "origin": "Tropical and subtropical regions worldwide.",
        "description": "Orange, fan-shaped shelf fungus growing on dead wood, with concentric growth zones and a velvety surface. A bit of green moss grows next to it. It breaks down wood.",
        "funFact": "It makes a pigment (cinnabarin) and enzymes that scientists study for antibacterial uses and for breaking down dyes.",
        "img": pdf_images[5] # Photo 6
    },
    {
        "slug": "orange-leaf-mimic-moth",
        "commonName": "Orange Leaf-Mimic Moth",
        "scientificName": "Family Geometridae (uncertain)",
        "category": "Insects",
        "greekName": "Order Lepidoptera: lepis (λεπίς) = 'scale' + pteron (πτερόν) = 'wing'",
        "latinName": "Moth = Old English 'moththe'",
        "origin": "Likely a tropical Asian forest-edge species; the exact species is unknown.",
        "description": "Orange-brown moth with a pointed, triangular wing shape and darker banding, looking like a dry leaf. It sits on concrete with its wings held upright.",
        "funFact": "Many moths copy dead leaves so well that birds and lizards overlook them while they rest during the day.",
        "img": pdf_images[6] # Photo 7
    },
    {
        "slug": "sessile-joyweed",
        "commonName": "Sessile Joyweed",
        "scientificName": "Alternanthera sessilis",
        "category": "Flora & Flowers",
        "greekName": "anthera (ἀνθηρά) = 'flowery, anther'",
        "latinName": "alternus = 'alternate'; sessilis = 'sitting, without a stalk'",
        "origin": "Tropical and subtropical regions; native range is debated (Asia and Americas) and it is naturalized widely.",
        "description": "Low, branching herb with opposite oval leaves and small round clusters of papery white flowers in the leaf axils. The leaves have small insect-chew holes.",
        "funFact": "The young leaves are eaten as a vegetable in parts of South and Southeast Asia and used in traditional medicine.",
        "img": pdf_images[7] # Photo 8
    }
]

# Additional 15 specimens from campus catalog to complete 60
additional_specs = [
    {
        "slug": "asian-praying-mantis",
        "commonName": "Asian Praying Mantis",
        "scientificName": "Hierodula patellifera",
        "category": "Insects",
        "greekName": "Mantis (μάντις) meaning 'soothsayer' or 'prophet'",
        "latinName": "Hierodula patellifera (patellifera meaning 'dish-bearing')",
        "origin": "Widely distributed throughout Southeast Asia, commonly found in garden foliage across Philippine school campuses.",
        "description": "A vibrant green or light brown insect known for its bent raptorial forelegs held in a prayer-like stance. It has a triangular head capable of turning 180 degrees.",
        "funFact": "Praying mantises are the only insects known to possess 3D stereo vision, allowing them to calculate prey distance with extreme precision.",
        "existingImg": "asian-praying-mantis.svg"
    },
    {
        "slug": "narra-tree",
        "commonName": "Narra Tree (Philippine Mahogany)",
        "scientificName": "Pterocarpus indicus",
        "category": "Trees & Ferns",
        "greekName": "Pterón (πτερόν) 'wing' + karpós (καρπός) 'fruit' ('winged fruit')",
        "latinName": "Pterocarpus indicus ('Indian winged-fruit')",
        "origin": "Native to Southeast Asia, Northern Australasia, and the Pacific Islands; widely planted as shade trees along campus perimeter roads.",
        "description": "A magnificent deciduous tree with bright yellow fragrant pea-like blooms and winged disc-shaped seed pods. It produces valuable durable hardwood.",
        "funFact": "Narra is the official National Tree of the Philippines and its blooming signals the arrival of the summer season.",
        "existingImg": "narra-tree.svg"
    },
    {
        "slug": "common-garden-skink",
        "commonName": "Common Garden Skink",
        "scientificName": "Eutropis multifasciata",
        "category": "Birds & Reptiles",
        "greekName": "Eú (εὖ) 'well' + trópis (τρόπις) 'keel' (referring to keeled scales)",
        "latinName": "multifasciata ('many-banded')",
        "origin": "Native to South and Southeast Asia, frequently observed darting through dry campus leaf litter and paved pathways.",
        "description": "A glossy, bronze-brown lizard with golden-orange flank markings on mature males. It moves quickly with sinuous, snake-like body undulations.",
        "funFact": "If grabbed by an avian predator, the skink can detach its tail voluntarily (autotomy); the wriggling tail distracts the predator while the skink escapes.",
        "existingImg": "common-garden-skink.svg"
    },
    {
        "slug": "gumamela-hibiscus",
        "commonName": "Gumamela (China Rose)",
        "scientificName": "Hibiscus rosa-sinensis",
        "category": "Flora & Flowers",
        "greekName": "Hibískos (ἱβίσκος), ancient Greek name for marshmallow plant",
        "latinName": "rosa-sinensis ('rose of China')",
        "origin": "Native to tropical East Asia; ubiquitous as ornamental borders along school building walkways.",
        "description": "An evergreen shrub with glossy serrated leaves and striking large solitary flowers featuring a prominent, elongated staminal column.",
        "funFact": "Campus students traditionally crush Gumamela petals in soapy water to produce resilient, iridescent bubbles for playful outdoor experiments.",
        "existingImg": "gumamela-hibiscus.svg"
    },
    {
        "slug": "atlas-moth",
        "commonName": "Atlas Moth",
        "scientificName": "Attacus atlas",
        "category": "Insects",
        "greekName": "Atlas (Ἄτλας), Titan of Greek mythology who bore the heavens",
        "latinName": "Attacus atlas",
        "origin": "Endemic to the lush forests of Southeast Asia and occasionally spotted resting on campus lampposts after rainy nights.",
        "description": "One of the largest lepidopterans in wingspan, exhibiting rust-brown wings patterned with triangular translucent windows and intricate eye-spots.",
        "funFact": "Adult Atlas moths do not have functioning mouthparts and never eat; they survive solely on fat reserves accumulated during their caterpillar stage.",
        "existingImg": "atlas-moth.svg"
    },
    {
        "slug": "balete-strangler-fig",
        "commonName": "Balete Tree (Strangler Fig)",
        "scientificName": "Ficus benjamina",
        "category": "Trees & Ferns",
        "greekName": "Sykon (σῦκον) referring to figs",
        "latinName": "Ficus (Latin for fig)",
        "origin": "Native to tropical Asia; iconic monumental shade fixtures in historic Philippine school quadrangles.",
        "description": "A towering fig tree that begins life as an epiphyte and produces an intricate curtain of aerial roots that fuse together around a host tree.",
        "funFact": "In Philippine folklore, Balete trees are revered as dwell-spots for nature spirits (diwata) and mythological creatures like the Kapre.",
        "existingImg": "balete-strangler-fig.svg"
    },
    {
        "slug": "white-collared-kingfisher",
        "commonName": "White-Collared Kingfisher",
        "scientificName": "Todiramphus chloris",
        "category": "Birds & Reptiles",
        "greekName": "Khlorós (χλωρός) meaning 'greenish-blue'",
        "latinName": "Todiramphus chloris",
        "origin": "Widespread along coastlines, riversides, and open green campus football fields across the archipelago.",
        "description": "A compact bird with vibrant turquoise-blue wings, a bright white neck collar and belly, and a heavy, chisel-like black bill.",
        "funFact": "Despite their name, campus kingfishers rarely eat only fish; they readily pounce on campus grasshoppers, beetles, and small lizards.",
        "existingImg": "white-collared-kingfisher.svg"
    },
    {
        "slug": "firefly-lightning-bug",
        "commonName": "Campus Firefly",
        "scientificName": "Luciola sp.",
        "category": "Insects",
        "greekName": "Lýkhnos (λύχνος) 'lamp/light'",
        "latinName": "Luciola (diminutive of lux 'light')",
        "origin": "Found in humid tropical gardens and mangrove borders adjacent to rural university grounds.",
        "description": "A soft-bodied nocturnal beetle capable of producing bioluminescent pulses from abdominal photic organs to attract mates.",
        "funFact": "The light produced by fireflies is 100% efficient 'cold light', meaning nearly zero energy is wasted as heat compared to lightbulbs.",
        "existingImg": "firefly-lightning-bug.svg"
    },
    {
        "slug": "sampaguita",
        "commonName": "Sampaguita (Arabian Jasmine)",
        "scientificName": "Jasminum sambac",
        "category": "Flora & Flowers",
        "greekName": "Iásminē (ἰάσμινη) via Persian yāsamin",
        "latinName": "Jasminum sambac",
        "origin": "Native to tropical Asia; universally cultivated in campus entrances and religious shrines.",
        "description": "A climbing woody shrub bearing small, star-shaped pure white blossoms renowned for their intense, sweet fragrance.",
        "funFact": "Proclaimed the National Flower of the Philippines in 1934, Sampaguita garlands are traditionally bestowed upon honor students and guest speakers.",
        "existingImg": "sampaguita.svg"
    },
    {
        "slug": "tokay-gecko",
        "commonName": "Tokay Gecko (Tuko)",
        "scientificName": "Gekko gecko",
        "category": "Birds & Reptiles",
        "greekName": "Onomatopoeic adaptation of vocalization",
        "latinName": "Gekko gecko",
        "origin": "Native to Southeast Asian rainforests; lives inside old campus attics, hollow trees, and classroom belfries.",
        "description": "A robust lizard up to 35 cm long with blue-gray skin speckled with bright orange spots and vertical cat-like pupils.",
        "funFact": "Their loud, rhythmic bark sound ('To-kay! To-kay!') can be heard echoing across quiet campus buildings late at night.",
        "existingImg": "tokay-gecko.svg"
    },
    {
        "slug": "rhinoceros-beetle",
        "commonName": "Asiatic Rhinoceros Beetle",
        "scientificName": "Oryctes rhinoceros",
        "category": "Insects",
        "greekName": "Rhīnos (ῥινός) 'nose' + kéras (κέρας) 'horn' ('nose-horn')",
        "latinName": "Oryctes rhinoceros",
        "origin": "Native to tropical Asia; commonly attracted to campus streetlights around palm trees.",
        "description": "A heavy, pitch-black armored beetle. Males sport a curved cephalic horn resembling that of a rhinoceros.",
        "funFact": "Proportionate to their size, rhinoceros beetles are among the strongest creatures on Earth, capable of lifting up to 850 times their body weight.",
        "existingImg": "rhinoceros-beetle.svg"
    },
    {
        "slug": "asian-house-gecko",
        "commonName": "Asian House Gecko (Butiki)",
        "scientificName": "Hemidactylus frenatus",
        "category": "Birds & Reptiles",
        "greekName": "Hēmi (ἡμι-) 'half' + dáktylos (δάκτυλος) 'finger/toe'",
        "latinName": "Hemidactylus frenatus (frenatus 'bridled')",
        "origin": "Native to tropical Asia, omnipresent on classroom ceilings, walls, and fluorescent lights.",
        "description": "A pale, translucent nocturnal lizard with large lidless eyes and expanded toe pads that allow it to scale vertical glass windows.",
        "funFact": "Their toe pads use millions of microscopic hairs called setae that grip surfaces via intermolecular van der Waals forces without any sticky glue.",
        "existingImg": "asian-house-gecko.svg"
    },
    {
        "slug": "orchids-waling-waling",
        "commonName": "Waling-Waling (Queen of Orchids)",
        "scientificName": "Vanda sanderiana",
        "category": "Flora & Flowers",
        "greekName": "Orkhis (ὄρχις) referring to orchid family tubers",
        "latinName": "Vanda sanderiana",
        "origin": "Endemic to the island of Mindanao, Philippines; celebrated in campus botanical nurseries.",
        "description": "A breathtaking epiphytic orchid with large flat blossoms displaying intricate purple, crimson, and greenish-gold tessellated marbling.",
        "funFact": "Revered by the indigenous Bagobo people as a sacred deity (Diwata), it is internationally acknowledged as one of the rarest orchids in existence.",
        "existingImg": "orchids-waling-waling.svg"
    },
    {
        "slug": "fruit-bat",
        "commonName": "Lesser Dawn Bat (Fruit Bat)",
        "scientificName": "Eonycteris spelaea",
        "category": "Small Fauna",
        "greekName": "Ēṓs (ἠώς) 'dawn' + nýktēris (νυκτερίς) 'bat'",
        "latinName": "spelaea ('of caves')",
        "origin": "Distributed across Southeast Asia; roosts under campus palm fronds and feeds on mango and banana flowers.",
        "description": "A gentle, brownish-gray flying mammal with large nocturnal eyes, a fox-like snout, and leather-like wing membranes.",
        "funFact": "Unlike insect-eating bats, fruit bats rely on keen vision and sense of smell rather than sonar echolocation to find sweet flowers.",
        "existingImg": "fruit-bat.svg"
    },
    {
        "slug": "golden-snail",
        "commonName": "Golden Apple Snail (Kuhol)",
        "scientificName": "Pomacea canaliculata",
        "category": "Small Fauna",
        "greekName": "Pôma (πῶμα) 'lid/operculum'",
        "latinName": "canaliculata ('grooved/channeled')",
        "origin": "Introduced to the Philippines; found in campus rice experimental paddies and drainage canals.",
        "description": "A large freshwater snail with a rounded golden-amber shell and operculum, known for laying clusters of neon-pink egg masses above the waterline.",
        "funFact": "Their bright bubblegum-pink egg clutches contain a specialized neurotoxin that prevents birds and ants from eating them.",
        "existingImg": "golden-snail.svg"
    }
]

# Process and save all
all_specs_raw = docx1_specs + docx2_specs + pdf_unique_specs

count = 1
for s in all_specs_raw:
    img_data = s.get("img")
    if img_data:
        img_path = save_image(s["slug"], img_data)
    else:
        img_path = f"/species/{s['slug']}.jpg"

    species_list.append({
        "id": count,
        "slug": s["slug"],
        "commonName": s["commonName"],
        "scientificName": s["scientificName"],
        "category": s["category"],
        "greekName": s.get("greekName", ""),
        "latinName": s.get("latinName", ""),
        "origin": s["origin"],
        "description": s["description"],
        "funFact": s["funFact"],
        "imagePath": img_path
    })
    count += 1

for s in additional_specs:
    existing_file = s.get("existingImg", f"{s['slug']}.svg")
    species_list.append({
        "id": count,
        "slug": s["slug"],
        "commonName": s["commonName"],
        "scientificName": s["scientificName"],
        "category": s["category"],
        "greekName": s.get("greekName", ""),
        "latinName": s.get("latinName", ""),
        "origin": s["origin"],
        "description": s["description"],
        "funFact": s["funFact"],
        "imagePath": f"/species/{existing_file}"
    })
    count += 1

print(f"Total compiled species: {len(species_list)}")

# Write to content-intake/species-data.json
intake_json_path = os.path.join(os.getcwd(), "content-intake", "species-data.json")
with open(intake_json_path, "w", encoding="utf-8") as f:
    json.dump(species_list, f, indent=2, ensure_ascii=False)
print("Updated content-intake/species-data.json")

# Write to src/data/fallback-species.json
src_json_path = os.path.join(os.getcwd(), "src", "data", "fallback-species.json")
with open(src_json_path, "w", encoding="utf-8") as f:
    json.dump(species_list, f, indent=2, ensure_ascii=False)
print("Updated src/data/fallback-species.json")
