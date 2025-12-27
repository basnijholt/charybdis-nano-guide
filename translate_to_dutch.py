#!/usr/bin/env python3
"""
Translate the Charybdis Nano documentation to Dutch.

This script extracts text content, translates it, and preserves formatting.
"""

# Dutch translations for the build guide
# Key terms and phrases translated for the keyboard build guide context

TRANSLATIONS = {
    # Title and introduction
    "Charybdis Nano Build Guide": "Charybdis Nano Bouwhandleiding",
    "Bastard Keyboards": "Bastard Keyboards",
    "Introduction": "Introductie",
    "In this online guide you will find how to build your Charybdis Nano keyboard.":
        "In deze online handleiding vindt u hoe u uw Charybdis Nano toetsenbord kunt bouwen.",
    "We recommend you start by reading the **required tools** section.":
        "We raden aan om te beginnen met het lezen van de sectie **benodigde gereedschappen**.",
    "There are written guides, and there are also video guides in the **video guides** section.":
        "Er zijn geschreven handleidingen, en er zijn ook videohandleidingen in de sectie **videohandleidingen**.",
    "The Charybdis keyboard is amongst the hardest keyboards to build out there, so we recommend carefully reading the instructions before building it.":
        "Het Charybdis toetsenbord is een van de moeilijkst te bouwen toetsenborden, dus we raden aan de instructies zorgvuldig te lezen voordat u begint met bouwen.",
    "If you have any issues or questions during the build, you can create a thread in the [discord][discord]'s #help forum.":
        "Als u problemen of vragen heeft tijdens het bouwen, kunt u een thread aanmaken in het #help forum op [discord][discord].",

    # Required tools
    "Required tools": "Benodigde gereedschappen",
    "Before starting the build, check that you have all the required tools:":
        "Controleer voordat u begint met bouwen of u alle benodigde gereedschappen heeft:",
    "Soldering iron": "Soldeerbout",
    "Soldering tin with rosin core": "Soldeertin met harskern",
    "TX10 (M3) Torx screw driver (a flat head will also work)*": "TX10 (M3) Torx schroevendraaier (een platkop werkt ook)*",
    "TX20 (M4) Torx screw driver (a flat head will also work)": "TX20 (M4) Torx schroevendraaier (een platkop werkt ook)",
    "Cutting pliers": "Kniptang",
    "Tweezers (normally closed recommended)": "Pincet (normaal gesloten aanbevolen)",
    "*A TX10 screwdriver is not required for the Scylla, TBK Mini, Skeletyl.":
        "*Een TX10 schroevendraaier is niet nodig voor de Scylla, TBK Mini, Skeletyl.",
    "We also recommend the following tools:": "We raden ook de volgende gereedschappen aan:",
    "multimeter": "multimeter",
    "desoldering pump and/or solder wick (mistakes happen)": "soldeerpomp en/of soldeerlit (fouten gebeuren)",
    "spare flux": "extra flux",
    "Also make sure to check the contents of the package carefully to make sure that everything is there.":
        "Controleer ook zorgvuldig de inhoud van het pakket om er zeker van te zijn dat alles aanwezig is.",

    # Video guides
    "Video build guides": "Video bouwhandleidingen",
    "If following a video guide is more convenient for you, you will find build guides on the youtube channel.":
        "Als het volgen van een videohandleiding handiger voor u is, vindt u bouwhandleidingen op het YouTube-kanaal.",
    "Please note, the hardware from the kit changes with time, so some details might not fit exactly.":
        "Let op: de hardware uit de kit verandert met de tijd, dus sommige details kunnen niet exact overeenkomen.",
    "If you are building a Skeletyl, Scylla or Dilemma, the process is overall the same. Just adjust number of keys and skip the trackball sensor installation.":
        "Als u een Skeletyl, Scylla of Dilemma bouwt, is het proces over het algemeen hetzelfde. Pas gewoon het aantal toetsen aan en sla de installatie van de trackball-sensor over.",

    # Common terms
    "Required parts": "Benodigde onderdelen",
    "For the following step, please prepare:": "Bereid voor de volgende stap het volgende voor:",
    "For the following step, please prepare": "Bereid voor de volgende stap het volgende voor",
    "Use the picture below for reference": "Gebruik de afbeelding hieronder als referentie",
    "Use the pictures below for reference": "Gebruik de afbeeldingen hieronder als referentie",

    # Tips, warnings, notes
    "**Tip:**": "**Tip:**",
    "**Warning:**": "**Waarschuwing:**",
    "**Note:**": "**Opmerking:**",

    # Screw inserts
    "Installing the screw inserts": "Installeren van de schroefinzetstukken",
    "M4 screw insert": "M4 schroefinzetstuk",
    "M3 screw insert": "M3 schroefinzetstuk",
    "3d printed case": "3D-geprinte behuizing",
    "left": "links",
    "right": "rechts",
    "There are smaller screws and screw inserts (M3) in your kit. You can set those aside, we will use them later.":
        "Er zitten kleinere schroeven en schroefinzetstukken (M3) in uw kit. U kunt die opzij leggen, we gebruiken ze later.",
    "There are other 3d parts in your kit like plates, tents, 3d holders. You can set those aside, we will use them later.":
        "Er zitten andere 3D-onderdelen in uw kit zoals platen, tenten, 3D-houders. U kunt die opzij leggen, we gebruiken ze later.",
    "Screw inserts - outer": "Schroefinzetstukken - buitenkant",
    "Screw inserts - inner": "Schroefinzetstukken - binnenkant",
    "First, we will install the screw inserts on the outer edges of the case. There are 4 on each side. Use the below pictures to identify them.":
        "Eerst installeren we de schroefinzetstukken aan de buitenranden van de behuizing. Er zijn er 4 aan elke kant. Gebruik de onderstaande afbeeldingen om ze te identificeren.",
    "Be careful when installing the screw inserts, you can damage the case. Read all the instructions first, then proceed to the installation.":
        "Wees voorzichtig bij het installeren van de schroefinzetstukken, u kunt de behuizing beschadigen. Lees eerst alle instructies en ga dan verder met de installatie.",
    "Set your soldering iron temperature to 250 degrees Celsius":
        "Stel de temperatuur van uw soldeerbout in op 250 graden Celsius",
    "Using the soldering iron, place the heated insert inside the hole":
        "Plaats met de soldeerbout het verwarmde inzetstuk in het gat",
    "Place the smaller side of the insert towards the case. This helps guide the insert in":
        "Plaats de kleinere kant van het inzetstuk naar de behuizing toe. Dit helpt het inzetstuk te geleiden",
    "*Apply little to no pressure, let the gravity do the work*. Otherwise, you might push them too far":
        "*Oefen weinig tot geen druk uit, laat de zwaartekracht het werk doen*. Anders drukt u ze mogelijk te ver",
    "If the insert doesn't fall into place, you can slowly increase the temperature, but don't go over 350 degrees":
        "Als het inzetstuk niet op zijn plaats valt, kunt u de temperatuur langzaam verhogen, maar ga niet boven de 350 graden",
    "Once the insert is 2/3 of the way in, stop":
        "Stop wanneer het inzetstuk 2/3 naar binnen is",
    "Flip over the case and gradually push it against a flat surface, to make the insert flush with the case":
        "Draai de behuizing om en duw deze geleidelijk tegen een vlak oppervlak, om het inzetstuk gelijk te maken met de behuizing",
    "We will now install the screw inserts that will later hold the controller. There are **2 on each side.** Use the below pictures to identify them (in red).":
        "We installeren nu de schroefinzetstukken die later de controller vasthouden. Er zijn **2 aan elke kant.** Gebruik de onderstaande afbeeldingen om ze te identificeren (in rood).",
    "Follow the same procedure as previously, except:":
        "Volg dezelfde procedure als eerder, behalve:",
    "with the soldering iron, push the insert all the way in":
        "duw met de soldeerbout het inzetstuk helemaal naar binnen",
    "**be careful not to push the insert too far!**":
        "**wees voorzichtig dat u het inzetstuk niet te ver duwt!**",
    "this time, you don't need to flip the case.":
        "deze keer hoeft u de behuizing niet om te draaien.",

    # Diodes section
    "Installing the diodes": "Installeren van de diodes",
    "For the keyboard to work, we need to install some components on the PCBs.":
        "Om het toetsenbord te laten werken, moeten we enkele componenten op de PCB's installeren.",
    "We will start by installing the diodes. If you have per-key RGB the components for that came in a separate bag - you can set them aside, we will install them in the next section.":
        "We beginnen met het installeren van de diodes. Als u per-toets RGB heeft, kwamen de componenten daarvoor in een aparte zak - u kunt die opzij leggen, we installeren ze in de volgende sectie.",
    "There are 2 sides of the keyboard: left, and right. **All the PCBs are reversible, so make sure to follow the steps carefully** to make sure you're installing the components correctly.":
        "Er zijn 2 kanten van het toetsenbord: links en rechts. **Alle PCB's zijn omkeerbaar, dus zorg ervoor dat u de stappen zorgvuldig volgt** om ervoor te zorgen dat u de componenten correct installeert.",
    "Right side - Plate": "Rechterkant - Plaat",
    "Left side - Plate": "Linkerkant - Plaat",
    "Right side - thumb cluster": "Rechterkant - duimcluster",
    "Left side - thumb cluster": "Linkerkant - duimcluster",
    "Plate PCB": "Plaat-PCB",
    "diode": "diode",
    "Your PCBs might look slightly different than the pictures, depending on when you ordered your kit. The installation procedure is the same.":
        "Uw PCB's kunnen er iets anders uitzien dan de afbeeldingen, afhankelijk van wanneer u uw kit heeft besteld. De installatieprocedure is hetzelfde.",
    "All the PCBs are reversible, so first let's make sure we install the components on the correct side":
        "Alle PCB's zijn omkeerbaar, dus laten we eerst zorgen dat we de componenten aan de juiste kant installeren",
    "Place the plate PCB on your working surface, and make sure the \"RIGHT\" label is visible.":
        "Plaats de plaat-PCB op uw werkoppervlak en zorg ervoor dat het \"RIGHT\" label zichtbaar is.",
    "Place the plate PCB on your working surface, and make sure the \"LEFT\" label is visible":
        "Plaats de plaat-PCB op uw werkoppervlak en zorg ervoor dat het \"LEFT\" label zichtbaar is",
    "From now on, we will refer to this plate as the \"Right PCB\".":
        "Vanaf nu noemen we deze plaat de \"Rechter PCB\".",
    "From now on, we will refer to this plate as the \"Left PCB\".":
        "Vanaf nu noemen we deze plaat de \"Linker PCB\".",
    "On the plate PCB, we need to install a total of 15 diodes. They go on the footprints with 2 pads (see pictures below).":
        "Op de plaat-PCB moeten we in totaal 15 diodes installeren. Ze gaan op de voetafdrukken met 2 pads (zie afbeeldingen hieronder).",
    "These diodes need to be installed in a specific way, or they will not work! **Read the following carefully.**":
        "Deze diodes moeten op een specifieke manier worden geïnstalleerd, anders werken ze niet! **Lees het volgende zorgvuldig.**",
    "Inspect the 2-legged diodes: there is a horizontal line on them":
        "Inspecteer de 2-potige diodes: er zit een horizontale lijn op",
    "This line needs to be aligned with the white markers on the PCBs":
        "Deze lijn moet worden uitgelijnd met de witte markeringen op de PCB's",
    "**If you do not align them, the keys will not work**":
        "**Als u ze niet uitlijnt, werken de toetsen niet**",
    "In the following section, we detail some tips on how to install diodes. You can also use this technique to install capacitors and resistors. If you are familiar with it, feel free to install the diodes and skip ahead to the next section.":
        "In de volgende sectie geven we enkele tips over hoe u diodes installeert. U kunt deze techniek ook gebruiken om condensatoren en weerstanden te installeren. Als u hier bekend mee bent, kunt u de diodes installeren en doorgaan naar de volgende sectie.",
    "Using a soldering iron, put some soldering tin on one pad":
        "Breng met een soldeerbout wat soldeertin aan op één pad",
    "Using tweezers, install the diode, with one of its pins on top of the pad you just tinned":
        "Installeer met een pincet de diode, met één van de pinnen bovenop de pad die u zojuist hebt vertind",
    "Melt the soldering tin, while still holding the diode in place. The soldering tin will \"melt around\" the diode's pin":
        "Smelt het soldeertin terwijl u de diode nog steeds op zijn plaats houdt. Het soldeertin zal \"smelten rond\" de pin van de diode",
    "Once the solder melted, remove the soldering iron":
        "Verwijder de soldeerbout zodra het soldeer is gesmolten",
    "**Do not let go of the diode until the soldering tin is solid again**":
        "**Laat de diode niet los totdat het soldeertin weer vast is**",
    "After the soldering tin has solidified, you can let go of the diode":
        "Nadat het soldeertin is gestold, kunt u de diode loslaten",
    "The diode should now not move at all":
        "De diode zou nu helemaal niet mogen bewegen",
    "Solder the other pad": "Soldeer de andere pad",
    "Do the same for the 15 diodes.": "Doe hetzelfde voor de 15 diodes.",
    "3-key thumb PCB": "3-toetsen duim-PCB",
    "2-leg diode": "2-potige diode",
    "If you are preparing a left-handed Charybdis Nano, use the other 3-key thumb cluster PCB in this step instead.":
        "Als u een linkshandige Charybdis Nano voorbereidt, gebruik dan in deze stap de andere 3-toetsen duimcluster-PCB.",
    "Because the Charybdis Nano has only 2 thumb keys, we need to cut the PCB.":
        "Omdat de Charybdis Nano slechts 2 duimtoetsen heeft, moeten we de PCB knippen.",
    "locate the while line on the PCB": "zoek de witte lijn op de PCB",
    "cut the PCB along the line": "knip de PCB langs de lijn",
    "also remove the outer part of the PCB, by cutting the mouse bites":
        "verwijder ook het buitenste deel van de PCB door de mouse bites te knippen",
    "On the thumb cluster PCB, we need to install a total of 2 diodes. They go on the footprints with 2 pads (see pictures below).":
        "Op de duimcluster-PCB moeten we in totaal 2 diodes installeren. Ze gaan op de voetafdrukken met 2 pads (zie afbeeldingen hieronder).",
    "Use the same method as previously to install the diodes":
        "Gebruik dezelfde methode als eerder om de diodes te installeren",
    "Take care to align the line with the marks on the PCB":
        "Zorg ervoor dat u de lijn uitlijnt met de markeringen op de PCB",
    "Now that we finished preparing the right side, we will continue and prepare the **left side**.":
        "Nu we klaar zijn met het voorbereiden van de rechterkant, gaan we verder met het voorbereiden van de **linkerkant**.",
    "Just like previously, install the diodes.":
        "Installeer de diodes net zoals eerder.",
    "If you are preparing a left-handed Charybdis, use the other 3-key thumb cluster PCB in this step instead.":
        "Als u een linkshandige Charybdis voorbereidt, gebruik dan in deze stap de andere 3-toetsen duimcluster-PCB.",

    # RGB Components
    "Installing the RGB components": "Installeren van de RGB-componenten",
    "In this section, we will install the per-key RGB components. If you don't have any in your kit, skip this section.":
        "In deze sectie installeren we de per-toets RGB-componenten. Als u deze niet in uw kit heeft, sla deze sectie over.",
    "The pictures in this section are for illustration, and may not match your PCB entirely. Read the instructions carefully.":
        "De afbeeldingen in deze sectie zijn ter illustratie en komen mogelijk niet volledig overeen met uw PCB. Lees de instructies zorgvuldig.",
    "RGB Components - capacitors and resistors": "RGB-componenten - condensatoren en weerstanden",
    "RGB Components - LEDs": "RGB-componenten - LED's",
    "**Resistor**": "**Weerstand**",
    "**Capacitor**": "**Condensator**",
    "Flexible PCBs": "Flexibele PCB's",
    "The resistors and capacitors need to be installed on the 4 PCBs in the same way as we did the diodes previously.":
        "De weerstanden en condensatoren moeten op de 4 PCB's worden geïnstalleerd op dezelfde manier als we eerder de diodes deden.",
    "The resistors and capacitors can be installed in any orientation.":
        "De weerstanden en condensatoren kunnen in elke richting worden geïnstalleerd.",
    "On each PCB, there is:": "Op elke PCB is er:",
    "one **Resistor**": "één **Weerstand**",
    "one **Capacitor**": "één **Condensator**",
    "On each PCB, install the resistor and capacitor, **on the same side as the diodes.**":
        "Installeer op elke PCB de weerstand en condensator, **aan dezelfde kant als de diodes.**",
    "You can use the same soldering technique as we used for the diodes earlier.":
        "U kunt dezelfde soldeertechniek gebruiken als we eerder voor de diodes gebruikten.",
    "Use the below pictures for guidance - note **the resistors and capacitors are installed on the same side as the diodes.**":
        "Gebruik de onderstaande afbeeldingen als leidraad - let op **de weerstanden en condensatoren worden aan dezelfde kant als de diodes geïnstalleerd.**",
    "LED": "LED",
    "The LEDs need to be installed in a very specific way. Read the following instructions carefully **first**, and then install them. **If you don't, they will not work!**":
        "De LED's moeten op een zeer specifieke manier worden geïnstalleerd. Lees de volgende instructies **eerst** zorgvuldig en installeer ze dan. **Als u dit niet doet, werken ze niet!**",
    "Inspect the LED: there is one of the pins that has a slight chamfer in it. The plastic casing also has an indent. This is the GROUND pin.":
        "Inspecteer de LED: er is één pin met een lichte afschuining. De plastic behuizing heeft ook een inkeping. Dit is de GROUND-pin.",
    "Inspect the PCBs: for each LED footprint, there is one pin that has a white line next to it.":
        "Inspecteer de PCB's: voor elke LED-voetafdruk is er één pin met een witte lijn ernaast.",
    "**We need to match the chamfered pin of the LED, with the marked pin on the PCB.**":
        "**We moeten de afgeschuinde pin van de LED afstemmen met de gemarkeerde pin op de PCB.**",
    "The LEDs are sensitive to heat. Stay at most 2 seconds on each pad. If that doesn't work, try slowly increasing the temperature of your soldering iron.":
        "De LED's zijn gevoelig voor warmte. Blijf maximaal 2 seconden op elke pad. Als dat niet werkt, probeer dan langzaam de temperatuur van uw soldeerbout te verhogen.",
    "Install the LEDs on the same side as the other SMD components":
        "Installeer de LED's aan dezelfde kant als de andere SMD-componenten",
    "Solder them pad by pad": "Soldeer ze pad voor pad",
    "Go through the LEDs one by one": "Ga de LED's één voor één door",

    # Ribbon cables
    "Installing the Ribbon Cables": "Installeren van de lintkabels",
    "In this section, we will connect the PCB plates to the Splinky shields using the flexible ribbon cables. This connects the switches to the \"brain\" of the keyboard, which can then read what you type.":
        "In deze sectie verbinden we de PCB-platen met de Splinky-shields met behulp van de flexibele lintkabels. Dit verbindt de schakelaars met het \"brein\" van het toetsenbord, dat vervolgens kan lezen wat u typt.",
    "There is the right side and left side, with plate and thumb cluster PCBs. It can get a bit confusing, but not to worry! We detailed everything, so just read the instructions carefully.":
        "Er is de rechterkant en linkerkant, met plaat- en duimcluster-PCB's. Het kan een beetje verwarrend worden, maar geen zorgen! We hebben alles gedetailleerd, dus lees gewoon de instructies zorgvuldig.",
    "If you are building with per-key RGB, there are some additional cables that came with your build. They are longer (100mm instead of 75mm). You can set them aside for now, we will install them later in this build guide.":
        "Als u bouwt met per-toets RGB, zijn er enkele extra kabels bij uw bouwpakket. Ze zijn langer (100mm in plaats van 75mm). U kunt ze voorlopig opzij leggen, we installeren ze later in deze bouwhandleiding.",
    "Cutting the cables": "Knippen van de kabels",
    "Before we can connect everything together, we need to cut the cables to the right width.":
        "Voordat we alles kunnen verbinden, moeten we de kabels op de juiste breedte knippen.",
    "30-wire Ribbon cables": "30-draads lintkabels",
    "If your kit came with 3 pieces of 12-wire ribbon cable, cut the pieces to match the picture and instructions below.":
        "Als uw kit met 3 stuks 12-draads lintkabel kwam, knip de stukken dan passend bij de afbeelding en instructies hieronder.",
    "Cut the ribbon cable into:": "Knip de lintkabel in:",
    "5-ribbon cable": "5-draads kabel",
    "6-ribbon cable": "6-draads kabel",
    "4-ribbon cable": "4-draads kabel",
    "use the picture below for reference": "gebruik de afbeelding hieronder als referentie",
    "Left side - plate PCB": "Linkerkant - plaat-PCB",
    "We will start by installing the left side.": "We beginnen met het installeren van de linkerkant.",
    "Left Plate PCB": "Linker plaat-PCB",
    "Right Plate PCB": "Rechter plaat-PCB",
    "6-wires ribbon cable": "6-draads lintkabel",
    "5-wires ribbon cable": "5-draads lintkabel",
    "4-wires ribbon cable": "4-draads lintkabel",
    "Remember: by \"left plate\", we mean the one with the diodes visible when the \"left\" label is visible.":
        "Onthoud: met \"linker plaat\" bedoelen we degene waarbij de diodes zichtbaar zijn wanneer het \"left\" label zichtbaar is.",
    "Remember: by \"right plate\", we mean the one with the diodes visible when the \"right\" label is visible.":
        "Onthoud: met \"rechter plaat\" bedoelen we degene waarbij de diodes zichtbaar zijn wanneer het \"right\" label zichtbaar is.",
    "Install the cables on the main ribbon cable cluster":
        "Installeer de kabels op de hoofdlintkabelcluster",
    "Flip the PCB, and solder on the other side":
        "Draai de PCB om en soldeer aan de andere kant",
    "Left side - thumb cluster PCB": "Linkerkant - duimcluster-PCB",
    "Right side - plate PCB": "Rechterkant - plaat-PCB",
    "Right side - thumb cluster PCB": "Rechterkant - duimcluster-PCB",
    "Left Plate PCB with ribbon cables": "Linker plaat-PCB met lintkabels",
    "Right Plate PCB with ribbon cables": "Rechter plaat-PCB met lintkabels",
    "Identify the bottom ribbon cable: it has 4 cables, that's the one we will connect to the thumb cluster.":
        "Identificeer de onderste lintkabel: deze heeft 4 kabels, dat is degene die we met de duimcluster verbinden.",
    "Solder the bottom ribbon cable to the thumb cluster PCB just like previously":
        "Soldeer de onderste lintkabel aan de duimcluster-PCB net zoals eerder",
    "Now that the left side is done, we'll go ahead and prepare the right side in the same way.":
        "Nu de linkerkant klaar is, gaan we verder en bereiden de rechterkant op dezelfde manier voor.",
    "The connector on the thumb cluster PCB has 6 pins - we will be using only 4 of them. Inspect the pictures carefully.":
        "De connector op de duimcluster-PCB heeft 6 pinnen - we gebruiken er slechts 4. Inspecteer de afbeeldingen zorgvuldig.",
    "Installing the RGB cables (optional)": "Installeren van de RGB-kabels (optioneel)",
    "This step is optional, if you have per-key RGB.":
        "Deze stap is optioneel als u per-toets RGB heeft.",
    "In this section, we will use pictures without the LEDs, **for illustration purposes**. **Make sure you installed the LEDs before going forward!**":
        "In deze sectie gebruiken we afbeeldingen zonder de LED's, **ter illustratie**. **Zorg ervoor dat u de LED's hebt geïnstalleerd voordat u verdergaat!**",
    "Preparing the cables": "Voorbereiden van de kabels",
    "6-wires long ribbon cable": "6-draads lange lintkabel",
    "Cut the ribbon cables into pieces of 3-wires:":
        "Knip de lintkabels in stukken van 3 draden:",
    "Soldering the thumb cluster cables - Left side": "Solderen van de duimcluster-kabels - Linkerkant",
    "Soldering the plate cables - Left side": "Solderen van de plaat-kabels - Linkerkant",
    "Soldering the thumb cluster cables - Right side": "Solderen van de duimcluster-kabels - Rechterkant",
    "Soldering the plate cables - Right side": "Solderen van de plaat-kabels - Rechterkant",
    "3-wires short ribbon cable": "3-draads korte lintkabel",
    "3-wires long ribbon cable": "3-draads lange lintkabel",
    "Left-side PCB assembly": "Linkerzijde PCB-assemblage",
    "Right-side PCB assembly": "Rechterzijde PCB-assemblage",
    "Use the **short** cable for this step.": "Gebruik de **korte** kabel voor deze stap.",
    "Use the **long** cable for this step.": "Gebruik de **lange** kabel voor deze stap.",
    "On the left side PCB assembly, identify the 3-pin connectors, there are:":
        "Identificeer op de linkerzijde PCB-assemblage de 3-pins connectoren, er zijn:",
    "one at the bottom of the plate": "één aan de onderkant van de plaat",
    "one on the thumb cluster PCB": "één op de duimcluster-PCB",
    "they are labeled VCC, GND, and Din/Dout": "ze zijn gelabeld VCC, GND en Din/Dout",
    "Solder the **short** ribbon cable to those 2 connectors, just like we did with the previous ones. Match **Din with Dout**.":
        "Soldeer de **korte** lintkabel aan die 2 connectoren, net zoals we met de vorige deden. Match **Din met Dout**.",
    "identify the 3-pin connector at the top": "identificeer de 3-pins connector aan de bovenkant",
    "Solder the **long** ribbon cable to this connectors, just like we did with the previous ones.":
        "Soldeer de **lange** lintkabel aan deze connectoren, net zoals we met de vorige deden.",
    "Use the **short** cables for this step.": "Gebruik de **korte** kabels voor deze stap.",
    "Solder the **short** ribbon cable to those 2 connectors, just like we did with the previous ones. **Match Vcc with Vcc**.":
        "Soldeer de **korte** lintkabel aan die 2 connectoren, net zoals we met de vorige deden. **Match Vcc met Vcc**.",
    "Trim the cables": "Trim de kabels",
    "Locate the other side of the PCB (the one opposite of the components)":
        "Zoek de andere kant van de PCB (de kant tegenover de componenten)",
    "Locate the ribbon cables going out, they are protruding a bit":
        "Zoek de lintkabels die uitsteken, ze steken een beetje uit",
    "Trim them to make sure they're as flush as possible with the surface of the PCB":
        "Trim ze zodat ze zo vlak mogelijk zijn met het oppervlak van de PCB",

    # Splinktegrated
    "Preparing the Splinktegrated": "Voorbereiden van de Splinktegrated",
    "In this section we will prepare the Splinktegrated. The Splinktegrated is an open-source board based on the RP2040 controller, which acts as the \"brains\" of your keyboard.":
        "In deze sectie bereiden we de Splinktegrated voor. De Splinktegrated is een open-source board gebaseerd op de RP2040-controller, die fungeert als het \"brein\" van uw toetsenbord.",
    "In your kit, you might get either a Splinky with shield PCB, or a Splinktegrated. If you have a Splinky, refer to the Splinky guide.":
        "In uw kit krijgt u mogelijk een Splinky met shield-PCB of een Splinktegrated. Als u een Splinky heeft, raadpleeg dan de Splinky-handleiding.",
    "**Please read all the instructions first, and then follow them carefully using the pictures.**":
        "**Lees eerst alle instructies en volg ze dan zorgvuldig met behulp van de afbeeldingen.**",
    "Headers": "Headers",
    "Headers - Required parts": "Headers - Benodigde onderdelen",
    "12-pin header": "12-pins header",
    "Using pliers, cut the headers into pieces of **4 pins**:":
        "Knip met een tang de headers in stukken van **4 pinnen**:",
    "You only need 4 pieces, you can set the other ones aside.":
        "U heeft slechts 4 stukken nodig, de andere kunt u opzij leggen.",
    "Left side - Required parts": "Linkerkant - Benodigde onderdelen",
    "Right side - Required parts": "Rechterkant - Benodigde onderdelen",
    "4-pin header": "4-pins header",
    "Splinktegrated main board": "Splinktegrated hoofdbord",
    "Splinktegrated daughter board": "Splinktegrated dochterbord",
    "In the next section, we will prepare the first Splinktegrated by installing the daughterboard onto the motherboard. **It is very important to install it on the correct side**, otherwise it will not work. Make sure to look at the pictures carefully!":
        "In de volgende sectie bereiden we de eerste Splinktegrated voor door het dochterbord op het moederbord te installeren. **Het is zeer belangrijk om het aan de juiste kant te installeren**, anders werkt het niet. Zorg ervoor dat u de afbeeldingen zorgvuldig bekijkt!",
    "Left side - Installing the daughterboard": "Linkerkant - Installeren van het dochterbord",
    "Right side - Installing the daughterboard": "Rechterkant - Installeren van het dochterbord",
    "In this section, we will solder headers to the PCB. **They will be close to some of the components, so be careful not to damage or add solder to them!**":
        "In deze sectie solderen we headers aan de PCB. **Ze zullen dicht bij sommige componenten zijn, dus wees voorzichtig om ze niet te beschadigen of er soldeer aan toe te voegen!**",
    "Install the headers onto the motherboard": "Installeer de headers op het moederbord",
    "Install the daughterboard on top": "Installeer het dochterbord bovenop",
    "**Double check against the picture that it is on the correct side**":
        "**Controleer met de afbeelding of het aan de juiste kant zit**",
    "Use normally-closed pliers to hold it": "Gebruik normaal gesloten tangen om het vast te houden",
    "**At all times, make sure the daughterboard is pressed against the motherboard**":
        "**Zorg er altijd voor dat het dochterbord tegen het moederbord wordt gedrukt**",
    "There should be no gap between the daughterboard, the header pins, and the motherboard":
        "Er mag geen opening zijn tussen het dochterbord, de header-pinnen en het moederbord",
    "Inspect the front of the assembly:": "Inspecteer de voorkant van de assemblage:",
    "Make sure that the headers are flush with the motherboard and daughterboard":
        "Zorg ervoor dat de headers gelijk zijn met het moederbord en dochterbord",
    "Solder the top headers, then the bottom headers":
        "Soldeer de bovenste headers en dan de onderste headers",
    "Finally, cut the headers to make them flush using pliers":
        "Knip ten slotte de headers bij om ze gelijk te maken met een tang",
    "Left side - Reset button": "Linkerkant - Resetknop",
    "Right side - Reset button": "Rechterkant - Resetknop",
    "The reset button needs to be installed on a specific side. Read the instructions and inspect the pictures carefully first, then proceed with the soldering.":
        "De resetknop moet aan een specifieke kant worden geïnstalleerd. Lees de instructies en inspecteer de afbeeldingen eerst zorgvuldig en ga dan verder met solderen.",
    "Splinktegrated assembly": "Splinktegrated-assemblage",
    "Reset button": "Resetknop",
    "Flip the assembly": "Draai de assemblage om",
    "Solder the reset button": "Soldeer de resetknop",
    "Use the same technique as the diodes (pre-tin one pad)":
        "Gebruik dezelfde techniek als bij de diodes (voorvertin één pad)",
    "Left side - Jumper": "Linkerkant - Jumper",
    "Right side - Jumper": "Rechterkant - Jumper",
    "The jumper needs to be installed on a specific side. Read the instructions and inspect the pictures carefully first, then proceed with the soldering.":
        "De jumper moet aan een specifieke kant worden geïnstalleerd. Lees de instructies en inspecteer de afbeeldingen eerst zorgvuldig en ga dan verder met solderen.",
    "Use the picture to identify the jumper.":
        "Gebruik de afbeelding om de jumper te identificeren.",
    "Solder the jumper, so that the 2 pads are bridged together.":
        "Soldeer de jumper zodat de 2 pads met elkaar zijn verbonden.",
    "Left side - Audio jack": "Linkerkant - Audio-aansluiting",
    "Right side - Audio jack": "Rechterkant - Audio-aansluiting",
    "In this step, we will solder the audio jack. At this point, we will only solder one pad (the 5V). This is so that later we can adjust its exact position once it's inserted into the 3d case. The audio jack needs to be installed on a specific side. Read the instructions and inspect the pictures carefully first, then proceed with the soldering.":
        "In deze stap solderen we de audio-aansluiting. Op dit moment solderen we slechts één pad (de 5V). Dit is zodat we later de exacte positie kunnen aanpassen wanneer deze in de 3D-behuizing is geplaatst. De audio-aansluiting moet aan een specifieke kant worden geïnstalleerd. Lees de instructies en inspecteer de afbeeldingen eerst zorgvuldig en ga dan verder met solderen.",
    "Audio jack": "Audio-aansluiting",
    "Install the audio jack": "Installeer de audio-aansluiting",
    "**Solder only the bottom left pin . We will align the audio jack in the case and solder the other pins later**":
        "**Soldeer alleen de linker onderste pin. We zullen de audio-aansluiting in de behuizing uitlijnen en de andere pinnen later solderen**",
    "Checkup": "Controle",
    "You now have 2 Splinktegrated assemblies. Make sure they match with the pictures below. **Pay close attention to the audio jack, reset button, and jumper**.":
        "U heeft nu 2 Splinktegrated-assemblages. Zorg ervoor dat ze overeenkomen met de onderstaande afbeeldingen. **Let goed op de audio-aansluiting, resetknop en jumper**.",

    # Cables to Splinky
    "Connecting the ribbon cables to the Splinky": "Verbinden van de lintkabels met de Splinky",
    "Now that we finished preparing the Splinky and the flexible PCBs, it's time to connect all of them together.":
        "Nu we klaar zijn met het voorbereiden van de Splinky en de flexibele PCB's, is het tijd om ze allemaal met elkaar te verbinden.",
    "Be careful, because the Splinky shield assemblies are not reversible! We will start with the left side, and then proceed to the right side.":
        "Wees voorzichtig, want de Splinky-shield-assemblages zijn niet omkeerbaar! We beginnen met de linkerkant en gaan dan verder met de rechterkant.",
    "Left side": "Linkerkant",
    "Right side": "Rechterkant",
    "Splinky shield assembly": "Splinky-shield-assemblage",
    "flexible plates assembly": "flexibele platen-assemblage",
    "Inspect the shield assembly: there is a `MATRIX` label, with a 5-pin and a 6-pin connector. We will connect it to the cables of the flexible PCB assembly.":
        "Inspecteer de shield-assemblage: er is een `MATRIX`-label, met een 5-pins en een 6-pins connector. We verbinden deze met de kabels van de flexibele PCB-assemblage.",
    "The row labels will not match between the splinktegrated and the plate PCB and be offset by one. Make sure that the column labels match.":
        "De rijlabels komen niet overeen tussen de splinktegrated en de plaat-PCB en zijn met één verschoven. Zorg ervoor dat de kolomlabels overeenkomen.",
    "The cables need to be soldered on a specific side of the shield - otherwise, they will be difficult to route properly. Make sure to inspect the pictures carefully before soldering!":
        "De kabels moeten aan een specifieke kant van de shield worden gesoldeerd - anders zijn ze moeilijk correct te routeren. Zorg ervoor dat u de afbeeldingen zorgvuldig inspecteert voordat u soldeert!",
    "Install the cables coming out of the flexible PCB assembly into those connectors, and solder them:":
        "Installeer de kabels die uit de flexibele PCB-assemblage komen in die connectoren en soldeer ze:",
    "Left side - RGB (optional)": "Linkerkant - RGB (optioneel)",
    "Right side - RGB (optional)": "Rechterkant - RGB (optioneel)",
    "This step is optional, if you have per-key RGB.": "Deze stap is optioneel als u per-toets RGB heeft.",
    "Solder the long ribbon cable coming from the plate to the `RGB` header on the Shield PCB. Use the picture below for reference.":
        "Soldeer de lange lintkabel die van de plaat komt aan de `RGB`-header op de Shield-PCB. Gebruik de onderstaande afbeelding als referentie.",

    # Install switches
    "Installing the switches": "Installeren van de schakelaars",
    "Testing the PCBs": "Testen van de PCB's",
    "Now is a great time to function test the assembled PCBs, as any troubleshooting steps you might need to complete will be much easier to do while the plates are still outside of the case.":
        "Dit is een goed moment om de geassembleerde PCB's functioneel te testen, omdat eventuele probleemoplossing veel gemakkelijker is terwijl de platen nog buiten de behuizing zijn.",
    "The TRRS connection will not work yet, as only ony one leg of the jack is connected. You can test this part later.":
        "De TRRS-verbinding werkt nog niet, omdat slechts één poot van de aansluiting is verbonden. U kunt dit deel later testen.",
    "**For the following step, please prepare** a pair of tweezers that are conductive. If you don't have any, you can also use a piece of wire, or a single switch.":
        "**Bereid voor de volgende stap** een geleidend pincet voor. Als u er geen heeft, kunt u ook een stukje draad of een enkele schakelaar gebruiken.",
    "Testing the LEDs": "Testen van de LED's",
    "If you have installed per-key LEDs, let's start with testing those.":
        "Als u per-toets LED's heeft geïnstalleerd, laten we beginnen met het testen daarvan.",
    "If you don't have any per-key RGB installed, you can skip to the next section.":
        "Als u geen per-toets RGB geïnstalleerd heeft, kunt u doorgaan naar de volgende sectie.",
    "connect one half to your PC via USB, and observe the LEDs:":
        "sluit één helft aan op uw PC via USB en observeer de LED's:",
    "do they all light up?": "lichten ze allemaal op?",
    "are the colors correct?": "zijn de kleuren correct?",
    "can you see a rainbow animation play?": "kunt u een regenbooganimatie zien afspelen?",
    "Does everything look fine? Great, go ahead with testing the switches.":
        "Ziet alles er goed uit? Geweldig, ga verder met het testen van de schakelaars.",
    "If not, reflowing the pads of the LEDs not working should do the trick. Please see [Troubleshooting]({{site.baseurl}}/help/troubleshooting.html#one-or-more-leds-dont-work) for details.":
        "Zo niet, dan zou het herstellen van de pads van de niet-werkende LED's moeten helpen. Zie [Probleemoplossing](https://docs.bastardkb.com/help/troubleshooting.html#one-or-more-leds-dont-work) voor details.",
    "Testing the switches": "Testen van de schakelaars",
    "To test the switches, we are going to use the VIA interface. All Bastard Keyboards come pre-flashed with VIA, so you don't have to flash anything.":
        "Om de schakelaars te testen, gebruiken we de VIA-interface. Alle Bastard Keyboards komen voorgeflasht met VIA, dus u hoeft niets te flashen.",
    "The default firmware requires the USB cable be connected to the right side of the keyboard. This means that when testing the left side, the keys will be reversed and 1 key (Charybdis Nano) or 2 keys (Charybdis) of the thumb cluster will not work.":
        "De standaard firmware vereist dat de USB-kabel aan de rechterkant van het toetsenbord is aangesloten. Dit betekent dat bij het testen van de linkerkant de toetsen omgekeerd zijn en 1 toets (Charybdis Nano) of 2 toetsen (Charybdis) van de duimcluster niet zullen werken.",
    "Open [VIA](https://usevia.app/) - please note this only works on chromium-based browsers like chromium, edge, chrome.":
        "Open [VIA](https://usevia.app/) - let op: dit werkt alleen op chromium-gebaseerde browsers zoals chromium, edge, chrome.",
    "If you are on linux, make sure to have your udev rules set up. [Setting up udev]({{site.baseurl}}/help/troubleshooting.html#custom-udev-rules)":
        "Als u Linux gebruikt, zorg ervoor dat uw udev-regels zijn ingesteld. [Udev instellen](https://docs.bastardkb.com/help/troubleshooting.html#custom-udev-rules)",
    "After connecting to your device, switch to the key tester page using the stethoscope pictogram, then activate the \"Test Matrix\" option. Now, you can connect each pair of switch pads in turn, using your tweezers, a wire, or a switch inclined enough.":
        "Na het verbinden met uw apparaat, schakel naar de toetsentestpagina met het stethoscooppictogram en activeer vervolgens de \"Test Matrix\" optie. Nu kunt u elk paar schakelaar-pads om de beurt verbinden met uw pincet, een draad of een schakelaar die schuin genoeg staat.",
    "Did all the keys light up in VIA? Great, proceed to case installation! Not quite perfect yet? Don't worry, proceed to the [Troubleshooting]({{site.baseurl}}/help/troubleshooting.html) section!":
        "Lichtten alle toetsen op in VIA? Geweldig, ga verder met de behuizingsinstallatie! Nog niet helemaal perfect? Geen zorgen, ga naar de [Probleemoplossing](https://docs.bastardkb.com/help/troubleshooting.html) sectie!",
    "Now that everything is connected together, the next step is to install the switches and the PCBs into the case.":
        "Nu alles met elkaar is verbonden, is de volgende stap het installeren van de schakelaars en de PCB's in de behuizing.",
    "You may have noticed that we still haven't done anything with the sensor PCB. This is normal, we will connect it after installing the switches. This is so that it doesn't get in the way when soldering the switches.":
        "U heeft misschien gemerkt dat we nog niets met de sensor-PCB hebben gedaan. Dit is normaal, we verbinden deze na het installeren van de schakelaars. Dit is zodat deze niet in de weg zit bij het solderen van de schakelaars.",
    "We will detail only the left side, as the right side is the same, but symmetric.":
        "We detailleren alleen de linkerkant, aangezien de rechterkant hetzelfde is, maar symmetrisch.",
    "While in theory you can install the switches in any order you like, we outline below what we found out works best.":
        "Hoewel u in theorie de schakelaars in elke gewenste volgorde kunt installeren, beschrijven we hieronder wat volgens ons het beste werkt.",
    "The case is made of plastic, and will melt if you touch it with your soldering iron. Be careful!":
        "De behuizing is gemaakt van plastic en zal smelten als u deze aanraakt met uw soldeerbout. Wees voorzichtig!",
    "When installing the switches, use the following technique:":
        "Gebruik bij het installeren van de schakelaars de volgende techniek:",
    "press the PCB against the case, and try to align it as much as possible":
        "druk de PCB tegen de behuizing en probeer deze zoveel mogelijk uit te lijnen",
    "from the other side, push the switch into the case hole":
        "duw vanaf de andere kant de schakelaar in het gat van de behuizing",
    "make sure the pins align into the PCB's holes":
        "zorg ervoor dat de pinnen in de gaten van de PCB passen",
    "make sure the PCB is flush against the switch. If your switch has side pins, you may have to push it a bit harder":
        "zorg ervoor dat de PCB vlak tegen de schakelaar zit. Als uw schakelaar zijpinnen heeft, moet u misschien iets harder duwen",
    "solder the two pins of the switch": "soldeer de twee pinnen van de schakelaar",
    "Make sure to install the left-side PCB assembly (5 keys on the thumb cluster) into the left case, and the right-side assembly (3 keys on the thumb cluster) into the right case.":
        "Zorg ervoor dat u de linkerzijde PCB-assemblage (5 toetsen op de duimcluster) in de linker behuizing installeert, en de rechterzijde-assemblage (3 toetsen op de duimcluster) in de rechter behuizing.",
    "start with the top row": "begin met de bovenste rij",
    "continue with the bottom row": "ga verder met de onderste rij",
    "finally, install the rest of the switches": "installeer ten slotte de rest van de schakelaars",

    # Sensor assembly
    "Installing the sensor assembly": "Installeren van de sensor-assemblage",
    "Preparing the 3d holder assembly": "Voorbereiden van de 3D-houder-assemblage",
    "Top housing - screw inserts": "Bovenbehuizing - schroefinzetstukken",
    "Bottom housing - screw inserts": "Onderbehuizing - schroefinzetstukken",
    "Bottom housing - bearings": "Onderbehuizing - lagers",
    "3d printed top housing": "3D-geprinte bovenbehuizing",
    "3d printed bottom housing": "3D-geprinte onderbehuizing",
    "There are 2 sizes of screw inserts in your kit. In this step, we will use the small ones.":
        "Er zijn 2 maten schroefinzetstukken in uw kit. In deze stap gebruiken we de kleine.",
    "Install the 3 screw inserts": "Installeer de 3 schroefinzetstukken",
    "**Use the same method as for the case**": "**Gebruik dezelfde methode als voor de behuizing**",
    "Let gravity do the work": "Laat de zwaartekracht het werk doen",
    "Push it 2/3 of the way in, then flip it and push flush against a flat surface":
        "Duw het 2/3 naar binnen, draai het dan om en duw vlak tegen een plat oppervlak",
    "Depending on your kit, the bottom housing might look slightly different. The process to prepare it and install it is the same.":
        "Afhankelijk van uw kit kan de onderbehuizing er iets anders uitzien. Het proces om deze voor te bereiden en te installeren is hetzelfde.",
    "Inspect the bottom housing: there are 3 holes with a chamfer, and 2 holes without.":
        "Inspecteer de onderbehuizing: er zijn 3 gaten met een afschuining en 2 gaten zonder.",
    "For the screw inserts, **we will use the 2 holes without chamfers**":
        "Voor de schroefinzetstukken **gebruiken we de 2 gaten zonder afschuiningen**",
    "Install the 2 screw inserts": "Installeer de 2 schroefinzetstukken",
    "Use the same method as for the case": "Gebruik dezelfde methode als voor de behuizing",
    "M3 screw": "M3 schroef",
    "M3 bearing": "M3 lager",
    "**For each of the 3 bearings:**": "**Voor elk van de 3 lagers:**",
    "Install the bearing in its spot": "Installeer het lager op zijn plek",
    "Screw in the M3 torx screw": "Schroef de M3 torx-schroef in",
    "Make sure it can rotate freely. If not, unscrew by half a turn and check again":
        "Zorg ervoor dat het vrij kan draaien. Zo niet, draai een halve slag los en controleer opnieuw",
    "Spin the ball": "Draai de bal",
    "If you printed the case yourself, the bearings might scratch a bit against the 3d print and not roll correctly":
        "Als u de behuizing zelf heeft geprint, kunnen de lagers een beetje krassen tegen de 3D-print en niet correct rollen",
    "Rest the trackball on top of the 3 bearings": "Leg de trackball bovenop de 3 lagers",
    "Place your palm on top of the trackball": "Plaats uw handpalm bovenop de trackball",
    "Applying gentle pressure, make a circle movement, make sure you can hear the bearings rotating":
        "Maak met zachte druk een cirkelvormige beweging, zorg ervoor dat u de lagers kunt horen draaien",
    "Do this for around 30 seconds, or until the trackball feels smooth":
        "Doe dit ongeveer 30 seconden, of totdat de trackball soepel aanvoelt",
    "Soldering the sensor PCB to the Splinky Shield": "Solderen van de sensor-PCB aan de Splinky Shield",
    "keyboard assembly": "toetsenbord-assemblage",
    "sensor PCB assembly": "sensor-PCB-assemblage",
    "Inspect the Splinky shield: there is a `SPI` header, that we need to connect to the sensor PCB.":
        "Inspecteer de Splinky-shield: er is een `SPI`-header die we moeten verbinden met de sensor-PCB.",
    "match the 3v3 with the 5V": "match de 3v3 met de 5V",
    "the rest of the pins will align": "de rest van de pinnen zullen uitlijnen",
    "Install the cable and solder it just like the other ones. Make sure to match the labels.":
        "Installeer de kabel en soldeer deze net zoals de andere. Zorg ervoor dat de labels overeenkomen.",
    "Placing the sensor PCB": "Plaatsen van de sensor-PCB",
    "Remove the lens:": "Verwijder de lens:",
    "You may choose to remove the Kapton tape, or leave it on. It doesn't make a difference during use of the trackball.":
        "U kunt ervoor kiezen om de Kapton-tape te verwijderen of te laten zitten. Het maakt geen verschil tijdens het gebruik van de trackball.",
    "Guide the sensor through the hole in the 3d print:":
        "Geleid de sensor door het gat in de 3D-print:",
    "Reinstall the lens:": "Installeer de lens opnieuw:",
    "Installing the 3d holder assembly": "Installeren van de 3D-houder-assemblage",
    "Top part": "Bovendeel",
    "Bottom part": "Onderdeel",
    "top sensor assembly": "bovenste sensor-assemblage",
    "Slide the left side of the top sensor assembly into the case:":
        "Schuif de linkerkant van de bovenste sensor-assemblage in de behuizing:",
    "Push in the right part:": "Duw het rechterdeel naar binnen:",
    "Depending on your kit, the bottom housing might look slightly different. Install the screws to match the picture below.":
        "Afhankelijk van uw kit kan de onderbehuizing er iets anders uitzien. Installeer de schroeven volgens de onderstaande afbeelding.",
    "right keyboard assembly": "rechter toetsenbord-assemblage",
    "bottom sensor assembly": "onderste sensor-assemblage",
    "m3 screw": "m3 schroef",
    "Install the bottom sensor assembly:": "Installeer de onderste sensor-assemblage:",
    "Screw in the 3 screws": "Schroef de 3 schroeven in",
    "**Make sure the the part is oriented towards the keyboard.** Use the picture below for reference":
        "**Zorg ervoor dat het onderdeel naar het toetsenbord is gericht.** Gebruik de onderstaande afbeelding als referentie",
    "Make sure it's tight, but do not overtighten - you might damage the print":
        "Zorg ervoor dat het strak zit, maar draai niet te strak aan - u kunt de print beschadigen",
    "The whole assembly should not move at all":
        "De hele assemblage mag helemaal niet bewegen",
    "Installing the sensor PCB and protective cover":
        "Installeren van de sensor-PCB en beschermkap",
    "In this final step, we will screw in the sensor PCB and its protective cover.":
        "In deze laatste stap schroeven we de sensor-PCB en de beschermkap vast.",
    "sensor cover": "sensorkap",
    "Install the sensor PCB and cover:": "Installeer de sensor-PCB en kap:",
    "Install the sensor PCB on top of the holder, aligning the two holes of the PCB with the two holes of the holder":
        "Installeer de sensor-PCB bovenop de houder, lijn de twee gaten van de PCB uit met de twee gaten van de houder",
    "Screw in the sensor PCB using 2 M3 torx screws":
        "Schroef de sensor-PCB vast met 2 M3 torx-schroeven",

    # Final screws
    "Closing up the case": "Sluiten van de behuizing",
    "Installing the splinky shield": "Installeren van de splinky-shield",
    "M4 screw": "M4 schroef",
    "On the pictures, we use a Splinktegrated - those come with premium kits. The Splinky + Shield works exactly the same, so inspect the pictures carefully.":
        "Op de afbeeldingen gebruiken we een Splinktegrated - deze worden geleverd met premium kits. De Splinky + Shield werkt precies hetzelfde, dus inspecteer de afbeeldingen zorgvuldig.",
    "Screw in the splinky shield assembly:": "Schroef de splinky-shield-assemblage vast:",
    "Solder the audio jack:": "Soldeer de audio-aansluiting:",
    "Do this for both sides.": "Doe dit voor beide kanten.",
    "Installing the plates": "Installeren van de platen",
    "If you have tents, skip to the next section \"Installing the tents\".":
        "Als u tenten heeft, ga dan naar de volgende sectie \"Installeren van de tenten\".",
    "Screws": "Schroeven",
    "plates": "platen",
    "Secure the plates on the keyboard using the screws:":
        "Bevestig de platen op het toetsenbord met de schroeven:",
    "Anti-slip pads": "Antislippads",
    "anti-slip pads": "antislippads",
    "Install the anti-slip pads:": "Installeer de antislippads:",
    "Installing the tents": "Installeren van de tenten",
    "This step is optional, if you have tents.": "Deze stap is optioneel als u tenten heeft.",
    "tents": "tenten",
    "Secure the plates on the keyboard using one screw at the bottom:":
        "Bevestig de platen op het toetsenbord met één schroef aan de onderkant:",
    "Install the tents with the rest of the screws:":
        "Installeer de tenten met de rest van de schroeven:",

    # Using your keyboard
    "Using your keyboard": "Uw toetsenbord gebruiken",
    "Congratulations on successfully building your keyboard!":
        "Gefeliciteerd met het succesvol bouwen van uw toetsenbord!",
    "The Bastard Keyboards come with a range of features, and it's also easy to customize them. On this page you will find additional information on how to use them and make them your own.":
        "De Bastard Keyboards worden geleverd met een reeks functies en ze zijn ook gemakkelijk aan te passen. Op deze pagina vindt u aanvullende informatie over hoe u ze kunt gebruiken en uw eigen kunt maken.",
    "The default firmware requires the USB cable be connected to the right side of the keyboard.":
        "De standaard firmware vereist dat de USB-kabel aan de rechterkant van het toetsenbord is aangesloten.",
    "Daily use": "Dagelijks gebruik",
    "Default keymap": "Standaard toetsindeling",
    "You can find pictures of the default keymaps on the [default keymaps page][keymaps].":
        "U kunt afbeeldingen van de standaard toetsindelingen vinden op de [standaard toetsindelingen pagina][keymaps].",
    "Alternatively, you can also plug in your keyboard and visualize the keymap using VIA (see VIA section).":
        "U kunt ook uw toetsenbord aansluiten en de toetsindeling visualiseren met VIA (zie VIA-sectie).",
    "Using the trackball / trackpad": "De trackball / trackpad gebruiken",
    "If you prefer a video, how to use your trackball/trackpad keyboard is detailed here: [video](https://www.youtube.com/watch?v=XjFAvW-78bE).":
        "Als u de voorkeur geeft aan een video, wordt hier uitgelegd hoe u uw trackball/trackpad-toetsenbord gebruikt: [video](https://www.youtube.com/watch?v=XjFAvW-78bE).",
    "Holding down the `MOUSE` key (lower left, see picture) activates the mouse layer.":
        "Het ingedrukt houden van de `MOUSE`-toets (linksonder, zie afbeelding) activeert de muislaag.",
    "On it, you will find a lot of useful features.":
        "Hierop vindt u veel nuttige functies.",
    "The most important ones are on the thumb cluster - it transforms into mouse buttons!":
        "De belangrijkste zijn op de duimcluster - deze verandert in muisknoppen!",
    "`mouse + BTN1`: Left click": "`mouse + BTN1`: Linkermuisklik",
    "`mouse + BTN2`: Right click": "`mouse + BTN2`: Rechtermuisklik",
    "`mouse + BNT3`: Middle click": "`mouse + BNT3`: Middelste muisklik",
    "Sniping": "Precisie",
    "Sniping **slows down the trackball/trackpad**. This way, you can move the cursor more precisely.":
        "Precisie **vertraagt de trackball/trackpad**. Op deze manier kunt u de cursor nauwkeuriger bewegen.",
    "By default, Sniping mode is activated when you hold the `MOUSE + SNIP` keys at the same time.":
        "Standaard wordt de precisiemodus geactiveerd wanneer u de `MOUSE + SNIP` toetsen tegelijkertijd ingedrukt houdt.",
    "You can also configure qmk to have it activated automatically.":
        "U kunt QMK ook configureren om het automatisch te activeren.",
    "Customization": "Aanpassing",
    "For customizing your keyboard, you can:": "Voor het aanpassen van uw toetsenbord kunt u:",
    "use VIA": "VIA gebruiken",
    "use QMK": "QMK gebruiken",
    "Using VIA": "VIA gebruiken",
    "All Bastard Keyboards come flashed with VIA. VIA is an additional layer that comes on top of QMK, and comes with a handy graphical interface. While it's limited in features, it removes the need to manage a git repository, the console and a QMK installation.":
        "Alle Bastard Keyboards komen geflasht met VIA. VIA is een extra laag die bovenop QMK komt en wordt geleverd met een handige grafische interface. Hoewel het beperkt is in functies, verwijdert het de noodzaak om een git-repository, de console en een QMK-installatie te beheren.",
    "You can open the [VIA Web Interface through usevia.app](https://usevia.app/). At the moment, only WebHID-enabled browsers work (eg. Chrome and Chromium-based).":
        "U kunt de [VIA Web Interface openen via usevia.app](https://usevia.app/). Op dit moment werken alleen WebHID-enabled browsers (bijv. Chrome en Chromium-gebaseerd).",
    "You can check the following tutorial on how to use it:":
        "U kunt de volgende tutorial bekijken over hoe u het kunt gebruiken:",
    "Through VIA, you can customize:": "Via VIA kunt u aanpassen:",
    "the keymap": "de toetsindeling",
    "macros, layers": "macro's, lagen",
    "RGB": "RGB",
    "Using QMK": "QMK gebruiken",
    "This is for advanced users.": "Dit is voor gevorderde gebruikers.",
    "how to compile a custom hardware for your keyboard: [how to compile your own firmware][compile-firmware].":
        "hoe u aangepaste hardware voor uw toetsenbord compileert: [hoe u uw eigen firmware compileert][compile-firmware].",
    "advanced customization of the Charybdis (and smaller variants): [customize your Charybdis][customize-chary].":
        "geavanceerde aanpassing van de Charybdis (en kleinere varianten): [pas uw Charybdis aan][customize-chary].",
    "advanced customization of the Dilemma (and smaller variants): [customize your Dilemma][customize-dilemma].":
        "geavanceerde aanpassing van de Dilemma (en kleinere varianten): [pas uw Dilemma aan][customize-dilemma].",

    # General translations
    "Table of contents": "Inhoudsopgave",
    "[Video - see online version]": "[Video - zie online versie]",
}


def translate_text(text: str) -> str:
    """Translate text from English to Dutch using the translation dictionary."""
    result = text

    # Sort by length (longest first) to avoid partial replacements
    sorted_translations = sorted(TRANSLATIONS.items(), key=lambda x: len(x[0]), reverse=True)

    for english, dutch in sorted_translations:
        result = result.replace(english, dutch)

    return result


def main():
    """Main function to create Dutch translation."""
    from pathlib import Path

    output_dir = Path("output")

    # Read the English markdown
    en_md = (output_dir / "charybdis_nano_build_guide_EN.md").read_text()

    # Translate
    nl_md = translate_text(en_md)

    # Update title
    nl_md = nl_md.replace("# Charybdis Nano Build Guide", "# Charybdis Nano Bouwhandleiding")

    # Save Dutch markdown
    (output_dir / "charybdis_nano_build_guide_NL.md").write_text(nl_md)
    print(f"Saved: {output_dir / 'charybdis_nano_build_guide_NL.md'}")

    # Convert to HTML
    import markdown2

    html_nl = markdown2.markdown(
        nl_md,
        extras=[
            "fenced-code-blocks",
            "tables",
            "header-ids",
            "strike",
            "task_list",
        ]
    )

    # Create HTML with Dutch language tag
    css = """
        @page {
            size: A4;
            margin: 2cm;
        }

        @media print {
            body {
                font-size: 10pt;
            }
            h1 {
                page-break-before: always;
            }
            h1:first-of-type {
                page-break-before: avoid;
            }
            h2, h3 {
                page-break-after: avoid;
            }
            img {
                page-break-inside: avoid;
                max-height: 400px;
            }
            .no-print {
                display: none;
            }
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            font-size: 11pt;
            line-height: 1.6;
            color: #333;
            max-width: 900px;
            margin: 0 auto;
            padding: 2em;
        }

        h1 {
            color: #1a1a1a;
            border-bottom: 2px solid #333;
            padding-bottom: 0.3em;
            font-size: 24pt;
            margin-top: 1.5em;
        }

        h2 {
            color: #2c2c2c;
            border-bottom: 1px solid #ddd;
            padding-bottom: 0.2em;
            font-size: 18pt;
            margin-top: 1.5em;
        }

        h3 {
            color: #3c3c3c;
            font-size: 14pt;
            margin-top: 1em;
        }

        img {
            max-width: 100%;
            height: auto;
            display: block;
            margin: 1em auto;
            border: 1px solid #ddd;
            border-radius: 4px;
        }

        blockquote {
            border-left: 4px solid #4a90d9;
            padding-left: 1em;
            margin-left: 0;
            background-color: #f8f9fa;
            padding: 0.5em 1em;
            border-radius: 0 4px 4px 0;
        }

        blockquote strong {
            color: #4a90d9;
        }

        code {
            background-color: #f5f5f5;
            padding: 0.2em 0.4em;
            border-radius: 3px;
            font-size: 90%;
        }

        pre {
            background-color: #f5f5f5;
            padding: 1em;
            border-radius: 4px;
            overflow-x: auto;
        }

        ul, ol {
            padding-left: 2em;
        }

        li {
            margin-bottom: 0.3em;
        }

        hr {
            border: none;
            border-top: 1px solid #ddd;
            margin: 2em 0;
        }

        a {
            color: #4a90d9;
            text-decoration: none;
        }

        table {
            border-collapse: collapse;
            width: 100%;
            margin: 1em 0;
        }

        th, td {
            border: 1px solid #ddd;
            padding: 0.5em;
            text-align: left;
        }

        th {
            background-color: #f5f5f5;
        }

        .print-button {
            position: fixed;
            top: 20px;
            right: 20px;
            padding: 10px 20px;
            background: #4a90d9;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 14pt;
        }

        .print-button:hover {
            background: #357abd;
        }
    """

    full_html = f"""<!DOCTYPE html>
<html lang="nl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Charybdis Nano Bouwhandleiding</title>
    <style>
{css}
    </style>
</head>
<body>
    <button class="print-button no-print" onclick="window.print()">Afdrukken / Opslaan als PDF</button>
    {html_nl}
</body>
</html>
"""

    (output_dir / "charybdis_nano_build_guide_NL.html").write_text(full_html)
    print(f"Saved: {output_dir / 'charybdis_nano_build_guide_NL.html'}")

    print("\n" + "=" * 60)
    print("Dutch translation generated successfully!")
    print("=" * 60)
    print(f"\nTo create a PDF:")
    print(f"1. Open the HTML file in your browser:")
    print(f"   {(output_dir / 'charybdis_nano_build_guide_NL.html').absolute()}")
    print(f"2. Click the 'Afdrukken / Opslaan als PDF' button or press Ctrl+P")
    print(f"3. Select 'Save as PDF' as the destination")
    print("=" * 60)


if __name__ == "__main__":
    main()
