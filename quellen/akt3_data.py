"""Akt 3 „Die Wahrheit am Steg“ – alle Inhalte an einer Stelle (Buch und Web-App lesen von hier).

WAHRHEIT (Ergänzung zu akt2_data):
- 23:47 Angelika im Chat „Hubert suchen“, 23:48 läuft sie am Badestrand Richtung Steg (Kamera zeigt 22:48).
- 23:52–0:06 Sven: Schranke 23:52, Rezeption 23:58 (sieht Böttcher im Büro), Zeltwiese 0:06. Nicht am Steg.
- Böttcher: Seeklause bezahlt 23:14, dann allein im Büro der Rezeption. Bucht sich selbst Korn: 23:47, 0:04, 0:31.
- ca. 23:55–0:05 Streit am Steg, Stoß mit beiden Händen, Kopf auf die Stegkante, Wasser. Angelika nimmt die Mappe,
  schließt die Kette mit dem Schlüssel auf, stößt die „Chantal“ ab. Brandner hatte die Bugleine ums Handgelenk.
- 0:03 Nachricht versehentlich in die Gruppe statt an Herberts alte Nummer, sofort gelöscht.
- 0:11 läuft sie mit der roten Mappe unter dem Arm zurück (Kamera zeigt 23:11). Mappe + Schlüsselring kommen in Hubert
  (Gartenzwerg mit Geheimfach). Samstag früh steht Hubert „wieder“ im Beet. Sonntag bringt sie ihn auf Herberts Grab.
- Novas Kamera geht 1 Stunde nach (nie auf Sommerzeit umgestellt).
AKT-3-ANTWORTEN: Angelika Wohlfahrt · im Gartenzwerg Hubert auf Herberts Grab · Böttcher saß allein im Büro der Rezeption.
"""

TITLE = "Die Wahrheit am Steg"
DATE_LINE = "Montag, 28. September"

LAGEBERICHT = (
    "Liebe Kollegin, lieber Kollege,\n"
    "zwei Männer haben uns angelogen, und beide haben gestern Abend nachgegeben – ein bisschen. Marco Lenz gibt zu, "
    "dass er bei Frau Sommer im Van war. Beweisen kann er es nicht. Mark Böttcher sagt nur noch: „Ohne Anwalt sag ich nichts.“\n"
    "Heute früh haben wir zwei Parzellen durchsucht, am Vormittag hat die Rechtsmedizin geliefert, Frau Sommer hat uns ihre Van-Kamera "
    "gegeben, und die Kasse im Kiosk hat ein Gedächtnis. Diesmal reicht es nicht, einzelne Spuren zu finden. "
    "Ihr müsst die Nacht Minute für Minute zusammensetzen. Nutzt dafür den Zeitstrahl hinten in diesem Akt.\n"
    "Prüft für jede Person: Wo war sie zwischen 23:50 und 0:10 Uhr – und welche Spuren führen von ihr zum Steg?\n"
    "Ich verlasse mich auf euch.")

Q = [("Frage 1", "Wer war zwischen 23:50 und 0:10 Uhr am Steg?",
      ["Marco Lenz", "Angelika Wohlfahrt", "Mark Böttcher", "Rita Schäfer"]),
     ("Frage 2", "Wo steckt die rote Mappe vermutlich?",
      ["im Altkleidercontainer an der Schranke", "im Gartenzwerg Hubert in Angelikas Beet", "in Novas Van unter der Sitzbank", "im Gartenzwerg Hubert auf Herberts Grab"]),
     ("Frage 3", "Wo war Mark Böttcher um Mitternacht wirklich?",
      ["allein im Büro der Rezeption, rund um Mitternacht", "nur kurz im Büro (23:58), davor und danach am Steg", "noch in der Seeklause", "bei Marco Lenz in Novas Van"])]
RIGHT = (2, 4, 1)
WRONG = ["Frage 1 passt noch nicht. Tragt jede Person in den Zeitstrahl ein. Wer hat zwischen 23:50 und 0:10 Uhr einen Beleg, "
         "dass er woanders war – und wer nicht?",
         "Frage 1 stimmt. Frage 2 passt noch nicht. Was trägt die Person auf der Van-Kamera unter dem Arm, wohin läuft sie – "
         "und wo steht Hubert heute? Das zeigt nur ihr Handy (B-15).",
         "Frage 1 und 2 stimmen. Frage 3 passt noch nicht. Sven sah ihn um 23:58 Uhr. Aber war er vorher und nachher auch dort? Das verrät nur die Kiosk-Kasse."]
RIGHT_MSG = ("Richtig! Angelika Wohlfahrt war am Steg. Alle anderen sind für 23:50 bis 0:10 Uhr entlastet – durch Kamera, Kontrollgerät, Kasse, Zeugen oder ihre Schuhe. "
             "Die Mappe hat sie in Hubert versteckt, und Hubert steht jetzt auf dem Grab ihres Mannes. "
             "Und Böttcher? Er saß im Büro und hat sich selbst Korn verkauft. Gelogen hat er aus Scham. "
             "Lest jetzt die Auflösung von Akt 3 im Buch.")
HINTS = [
    ("Frage 1 · Am Steg",
     "Füllt den Zeitstrahl (Seite 72). Für jede Person gibt es mindestens einen Beleg mit Uhrzeit: Kamera, Kontrollgerät, Kasse, Chat.",
     "Marco und Nova: Van-Kamera (B-13). Sven: Kontrollgerät (R-13). Böttcher: Sven um 23:58 und die Kasse (R-15). Rita: ihre Clogs (B-14) und ihr Armband (B-17, Nachtrag 2). Wer bleibt übrig?",
     "Antwort 2: Angelika Wohlfahrt. Sie ist um 23:48 Uhr Richtung Steg gelaufen und um 0:11 Uhr zurück. In ihren Clogs steckt graue Lasur vom Steg."),
    ("Frage 2 · Die Mappe",
     "Auf einem Kameraclip trägt jemand etwas Rotes unter dem Arm. Wohin läuft die Person – und wer hat zu Hause ein Versteck?",
     "Hubert war „verschwunden“ und stand am Samstag früh „wieder im Beet“. In Angelikas Vorzelt liegt ein Karton (B-14). Und ihr Handy (B-15) zeigt, wo Hubert jetzt ist.",
     "Antwort 4: im Gartenzwerg Hubert. Er hat ein Geheimfach, und Angelika hat ihn am Sonntag auf Herberts Grab gestellt."),
    ("Frage 3 · Böttcher",
     "Böttcher sagt nichts mehr. Aber andere haben ihn gesehen – oder eine Maschine hat ihn gebucht.",
     "Sven Ruppert war um 23:58 Uhr an der Rezeption (R-13). Die Kiosk-Kasse öffnet ihr mit der Artikelnummer vom Bon (R-15) und der Preisliste (B-16).",
     "Antwort 1: allein im Büro der Rezeption. Die Kasse bucht um 23:47 und 0:04 Uhr Korn auf „Chef“, dazwischen sieht Sven ihn um 23:58 Uhr (später noch einmal 0:31). Für den Steg blieb keine Zeit."),
]

# ---------------- AKTE ROT ----------------
WAECHTER_INTRO = ("Sven Ruppert trägt bei jedem Rundgang ein Kontrollgerät. An festen Punkten auf dem Platz hält er es an einen "
                  "Chip, das Gerät speichert Ort und Uhrzeit auf die Minute. Ausgelesen am Montag, 28.09., 7:50 Uhr. (Im Rundgangsprotokoll R-3 hat Sven die Zeiten nur ungefähr notiert.)")
WAECHTER = [
    ("22:00", "KP 1 · Schranke", ""),
    ("22:46", "KP 5 · Parzelle 14", ""),
    ("23:29", "KP 7 · Bootssteg", ""),
    ("23:34", "KP 4 · Sanitär 1", ""),
    ("23:52", "KP 1 · Schranke", ""),
    ("23:58", "KP 3 · Rezeption", "Notiz: Licht im Büro. Chef sitzt am Schreibtisch, Flasche vor sich. Hab gewinkt, er hat zurückgewinkt."),
    ("0:06", "KP 6 · Zeltwiese", ""),
    ("0:14", "KP 4 · Sanitär 1", ""),
    ("0:29", "KP 7 · Bootssteg", "Notiz: „Chantal“ fehlt, Kette offen."),
    ("0:41", "KP 3 · Rezeption", "Notiz: Büro noch Licht."),
    ("1:15", "KP 8 · Sanitär 2", ""),
    ("2:00", "KP 1 · Schranke", ""),
]
WAECHTER_WEGE = ("Gehzeiten laut Platzplan, zügig: Schranke – Rezeption 2 Min. · Rezeption – Steg 5 Min. · "
                 "Zeltwiese – Steg 4 Min. · Sanitär 1 – Steg 3 Min.")
SVEN_HEAD = "Montag, 28.09., 8:05 Uhr, Rezeption. Befragung durch KK Brüggemann"
SVEN = [
    ("F", "Warum haben Sie nicht früher gesagt, dass Herr Böttcher im Büro saß?"),
    ("A", "Hat ja keiner gefragt. Und der Chef ist mein Auftraggeber. Ich red nicht über seine Flaschen."),
    ("F", "Haben Sie zwischen 23:30 und 0:30 Uhr jemanden auf dem Weg zum Steg gesehen?"),
    ("A", "Nee. Ich war ja an der Schranke und auf der Zeltwiese. Von dort sieht man den Weg zum Steg nicht."),
]

BLOCK_INTRO = ("Asservat 14: Notizblock der Interessengemeinschaft, sichergestellt bei den Durchsuchungen am Montag (wo genau, steht im Protokoll von Akte Blau). Kariert, "
               "grüner Kopf. Die oberen Blätter sind abgerissen, das oberste übrige Blatt ist leer.")
BLOCK_KT = ("Kriminaltechnik: Wer fest schreibt, drückt die Schrift ins Blatt darunter. Wir haben das Blatt mit rotem Kontrastpulver "
            "bestäubt. Mit bloßem Auge erkennt ihr kaum mehr als Flecken. Der Spurenscanner in der Web-App filtert das Rot heraus.")
BLOCK_HIDDEN = ["HERR BRANDNER,", "HEUTE 23:45 AM STEG.", "ICH ZEIGE IHNEN, WAS", "IHR GUTACHTER NICHT WEISS.", "KOMMEN SIE ALLEIN."]
BLOCK_HOWTO = ("So geht's: Öffnet R-14 in der Web-App und tippt auf „Scanner starten“. Haltet das Handy ruhig etwa 20 cm über "
               "das Blatt unten, bis es den Bildschirm füllt. Gutes Licht hilft. Klappt die Kamera nicht, macht ein Foto und "
               "ladet es im Scanner hoch.")

BON_INTRO = ("Durchsuchung des Büros in der Rezeption, Montag, 28.09., mit Zustimmung von Herrn Böttcher. Im Papierkorb unter dem "
             "Schreibtisch liegen drei leere Kornflaschen (2 cl) und dieser Bon.")
BON = [("KIOSK AM KIEFERNSEE", "c"), ("in der Rezeption", "c"), ("", ""),
       ("Bon-Nr. 0391", "l"), ("Sa 26.09.   ??:??", "l"), ("", ""),
       ("1 x Art. 31??", "l"), ("    Korn 2 cl        2,00", "l"), ("", ""),
       ("SUMME EUR           2,00", "b"), ("Bar", "l"), ("Bediener: CHEF", "b")]
BON_NOTE = ("Thermopapier, im feuchten Papierkorb verblasst. Uhrzeit und zwei Ziffern der Artikelnummer sind nicht mehr zu lesen.")
KASSE_INTRO = ("Die Kiosk-Kasse speichert jede Buchung. Das Kassenjournal lässt sich nach Artikelnummer durchsuchen. "
               "Die vollständige Nummer steht auf der Preisliste im Kiosk – die hat Akte Blau.")
ARTIKEL = [  # Nr, Bezeichnung, Preis  (Preisliste B-16)
    ("1001", "Brötchen", "0,45"), ("1002", "Croissant", "1,20"), ("2001", "Tageszeitung", "2,50"),
    ("3102", "Korn 2 cl", "2,00"), ("3105", "Kräuterlikör 2 cl", "2,50"), ("3108", "Pfefferminzlikör 2 cl", "2,00"),
    ("3201", "Pils 0,5 l (Flasche)", "1,80"), ("3202", "Radler 0,5 l", "1,80"), ("4001", "Eis am Stiel", "1,50"),
    ("5001", "Grillkohle 3 kg", "4,90"), ("5003", "Mückenspray", "6,50"),
]
JOURNAL = {  # Buchungen 25./26.09. je Artikelnummer: (Tag, Zeit, Menge, Bediener)
    "3102": [("Fr 25.09.", "18:20", "2", "RITA"), ("Fr 25.09.", "23:47", "1", "CHEF"),
             ("Sa 26.09.", "00:04", "1", "CHEF"), ("Sa 26.09.", "00:31", "1", "CHEF")],
    "3105": [("Fr 25.09.", "16:10", "1", "RITA")],
    "3108": [("Fr 25.09.", "17:02", "3", "RITA")],
    "3201": [("Fr 25.09.", "17:55", "4", "RITA"), ("Fr 25.09.", "18:31", "2", "RITA")],
    "1001": [("Fr 25.09.", "07:00", "86", "RITA"), ("Sa 26.09.", "06:20", "91", "RITA")],
    "4001": [("Fr 25.09.", "15:40", "6", "RITA")],
}
JOURNAL_NOTE = "Bediener CHEF = Anmeldung mit der Karte der Platzleitung. Die Kasse steht im Büro neben dem Schreibtisch."

ANGELIKA_HEAD = ("Montag, 28.09., 9:30 Uhr, Parzelle 7. Vernehmung durch EKHK'in Wendland. Personalien: Angelika Wohlfahrt, 67, "
                 "Rentnerin, 1,58 m, Schuhgröße 38")
ANGELIKA = [
    ("F", "Frau Wohlfahrt, wo waren Sie in der Nacht von Freitag auf Samstag?"),
    ("A", "Jo mei, im Bett, wo soi i denn sonst gwesn sei? Kurz vor zwölfe war i no amoi draußn, mein Hubert suacha. "
          "Den hot ma doch oana weggnumma."),
    ("F", "Wie lange waren Sie draußen?"),
    ("A", "Zehn Minutn vielleicht. Ums Vorzelt umadum, bis zu de Mülltonna. Ned weiter. Mit mei'm Knie lauf i nachts koane Rundn mehr."),
    ("F", "Waren Sie am Steg?"),
    ("A", "Am Steg? Mittn in da Nacht? Na. Do war doch ois frisch gstricha."),
    ("F", "Um 0:03 Uhr haben Sie eine Nachricht in die Gruppe geschickt und gleich gelöscht. Was stand darin?"),
    ("A", "Ach Gott, de war verkehrt tippt. De hätt an mei Schwester geh soin."),
    ("F", "Dürfen wir Ihr Handy auswerten?"),
    ("A", "Mochan S' doch. Do findn S' nix. De PIN is unser Hochzeitstag, vom Herbert und mir. Tag, Monat, Joahr, "
          "oiwei zwoa Ziffern. Den vergiss i ned."),
    ("F", "Und wo ist Hubert jetzt?"),
    ("A", "(lange Pause) Der is in guadn Händ."),
    ("F", "Herr Brandner wollte den Platz kaufen und die Dauercamper loswerden."),
    ("A", "Der war doch erst zwoa Tog do. Aber deswegn duat ma doch koam wos. Mir san do ned so."),
]

OBDUKTION_HEAD = "Institut für Rechtsmedizin · Vorläufiges Gutachten · Montag, 28.09., 11:20 Uhr"
OBDUKTION = [
    ("Todesursache", "Ertrinken. Vorher bewusstlos durch einen Schlag auf den Hinterkopf (Schädelprellung, Platzwunde)."),
    ("Kopfwunde", "Gerade Kante, passt zur Stegkante. In der Wunde: Holzsplitter mit grauer Lasur."),
    ("Brust", "Zwei frische, handtellergroße Blutergüsse, 28 cm auseinander, 1,22 m über der Fußsohle. "
              "Typisch für einen Stoß mit beiden Händen von vorn. Die stoßende Person war deutlich kleiner als das Opfer "
              "(1,86 m), geschätzt 1,55 bis 1,65 m."),
    ("Hände", "Unter den Fingernägeln rechts: dunkelrote Wollfasern. Bugleine zweimal um das rechte Handgelenk geschlungen "
              "(lose Schlinge ohne Knoten, vermutlich selbst umgewickelt)."),
    ("Todeszeit", "Zwischen 23:50 und 0:10 Uhr (Abgleich mit Wassertemperatur und Mageninhalt)."),
    ("Alkohol", "0,4 Promille."),
    ("Bewertung", "Keine Abwehrverletzungen, keine Würgemale. Spricht eher gegen einen geplanten Angriff, eher für einen "
                  "Streit mit einem Stoß. Ob die Person Hilfe hätte holen können, ist rechtlich zu prüfen."),
]

# ---------------- AKTE BLAU ----------------
CAM_INTRO = ("Nova Sommer hat am Van eine kleine Kamera mit Bewegungsmelder und Nachtsicht. Sie filmt vom Stellplatz G2 aus "
             "den beleuchteten Weg hinauf zum Badestrand und zum Steg. Bei jeder Bewegung speichert sie einen kurzen Clip mit Uhrzeit.")
CAM_NOVA = "„Die Kamera hab ich gebraucht gekauft. Die Uhr hab ich nie eingestellt. Keine Ahnung, ob die stimmt.“ – Nova Sommer"
CAM_HOWTO = ("Öffnet B-13 in der Web-App und schaut euch die Clips der Nacht an. Findet heraus, ob die Uhr der Kamera stimmt. "
             "Dann tragt ein, wann die Person mit dem roten Gegenstand wirklich vorbeigelaufen ist.")
CAM_CLIPS = [  # Kamerazeit, Kurztext, Bildtyp
    ("22:01", "Großer Mann mit Werkzeugtasche klopft an die Hintertür des Vans. Wird hereingelassen.", "man_in"),
    ("22:29", "Person mit Taschenlampe und Uniformjacke läuft Richtung Steg.", "guard"),
    ("22:48", "Kleine Person mit Taschenlampe läuft Richtung Steg.", "small_to"),
    ("23:11", "Kleine Person läuft schnell vom Steg zurück Richtung Parzellen. Unter dem Arm etwas Rotes.", "small_back"),
    ("23:28", "Person mit Taschenlampe und Uniformjacke läuft Richtung Steg.", "guard"),
    ("00:28", "Frau mit Hund läuft zum Steg. Der Hund springt vom Steg ins Wasser.", "dog"),
    ("00:40", "Großer Mann verlässt den Van durch die Hintertür.", "man_out"),
]
CAM_ANSWER = "0:11"
CAM_ENHANCED = ("Kriminaltechnik, Standbild vergrößert: Person ca. 1,55–1,65 m groß, dunkle Strickjacke (bei Restlicht wirkt dunkelrote Wolle grau, glänzendes Leder dagegen rot), Clogs. "
                "Unter dem linken Arm eine rote Ledermappe mit Reißverschluss. Laufrichtung: Parzellen 1–9.")

DURCHSUCHUNG_HEAD = "Durchsuchungsprotokolle, Montag, 28.09., 7:30–9:15 Uhr. Beschluss des Amtsgerichts Seebrück."
DURCHSUCHUNG = [
    ("Parzelle 3 · Rita Schäfer", [
        "Gartenclogs der IG, grün, Gr. 38. Trocken, Sohle staubig. Keine Lasurreste im Profil.",
        "Hörgeräte auf dem Nachttisch. Frau Schäfer: „Nachts trag ich die nie.“",
        "Körpergröße laut Ausweis: 1,74 m.",
    ]),
    ("Parzelle 7 · Angelika Wohlfahrt", [
        "Gartenclogs der IG, grün, Gr. 38. Frisch abgespült. Im Profil Reste grauer Lasur (Asservat 21).",
        "Rote Strickjacke, Wolle, frisch gewaschen, hängt an der Wäscheleine (Asservat 22).",
        "Notizblock der IG, oberstes Blatt leer (Asservat 14, an die Kriminaltechnik).",
        "Taschenlampe, Batterien fast leer.",
        "Ehering in der Schmuckdose. Gravur innen: „H. W. 14.06.1980“.",
        "Im Vorzelt ein leerer Karton: „Gartenzwerg mit Geheimfach – für Schlüssel und Wertsachen“.",
        "Gartenzwerg Hubert: nicht auf der Parzelle. Im Beet ein runder Abdruck, 20 cm.",
        "Kein Bootsschlüssel. Keine rote Mappe. Handy sichergestellt (B-15).",
    ]),
]

HANDY_INTRO = ("Das Handy von Angelika Wohlfahrt, sichergestellt am Montag. Gesperrt mit einer sechsstelligen PIN. "
               "Die Kriminaltechnik kann gelöschte Nachrichten wiederherstellen, sobald das Handy entsperrt ist.")
HANDY_PIN = "140680"
HANDY_DELETED = ("Sa 26.09., 00:03 · an „Kiefernsee Dauercamper“ · gelöscht 00:03",
                 "Er hat gelacht. Herbert, er hat einfach gelacht.")
HANDY_DRAFT = ("Entwurf, nicht gesendet · an „Herbert ❤“ · Sa 26.09., 00:02",
               "Herbert, er hat gelacht. Ich wollte doch nur")
HANDY_PHOTO = ("Galerie · zuletzt aufgenommen · So 27.09., 16:40 · Friedhof Seebrück",
               "Bildunterschrift: „Hubert passt jetzt auf dich auf. Und auf alles andere auch.“")

PREISLISTE_HEAD = "Fotografiert am Montag im Kiosk der Rezeption. Laminiert, von Rita Schäfer von Hand geschrieben."
PREISLISTE_NOTE = "Kasse immer mit Artikel-Nr. buchen!! Abends zahlt der Chef selbst in die Kasse. – Rita"

NOVA2_HEAD = "Montag, 28.09., 10:40 Uhr, Stellplatz G2. Befragung durch KK Brüggemann. Nova Sommer, 26, 1,66 m, Schuhgröße 37"
NOVA2 = [
    ("F", "Frau Sommer, war Marco Lenz die ganze Nacht bei Ihnen?"),
    ("A", "Ja. Von kurz nach elf bis ungefähr Viertel vor zwei. Er ist kein einziges Mal raus. Die Kamera hat das doch drauf."),
    ("F", "Und Sie?"),
    ("A", "Ich war nur einmal draußen, mit Pepper. Das ist in meiner Story. Da war das Boot schon weg, glaub ich. Gesehen hab ich nichts, es war stockdunkel."),
]
RITA2_HEAD = "Montag, 28.09., 9:15 Uhr, Parzelle 3. Befragung durch KK Brüggemann. Rita Schäfer, 59"
RITA2 = [
    ("F", "Frau Schäfer, Sie wohnen gleich oberhalb vom Steg. Haben Sie Freitagnacht nichts gehört?"),
    ("A", "Ohne meine Hörgeräte hör ich nur, was richtig laut ist. Der Wecker ist am Armband, der vibriert. Ich lag um halb elf im Bett. Um fünf kommt der Bäcker."),
    ("F", "Ihre Clogs?"),
    ("A", "Die hab ich seit Mittwoch nicht angehabt. Gucken Sie doch nach, die sind voller Staub."),
]

SOLUTION = [
    ("Frage 1: Angelika Wohlfahrt war am Steg.",
     "Im Tatfenster 23:50 bis 0:10 Uhr bleibt nur eine Person. Spur C am Steg hat Größe 37/38 (R-12), das schließt alle Männer aus. "
     "Marco Lenz und Nova Sommer waren im Van (Kamera, B-13). "
     "Sven Ruppert war an der Schranke, an der Rezeption und auf der Zeltwiese (R-13). Mark Böttcher saß im Büro (R-13, R-15). "
     "Rita Schäfers Clogs sind staubig, sie ist 1,74 m groß (B-14), und ihr Armband zeigt: Sie lag die ganze Nacht im Bett (B-17). "
     "Ihre rote Jacke im Altkleidercontainer ist Acryl, nicht die Wolle unter Brandners Nägeln (R-17, Nachtrag 2). Angelika dagegen lief um 23:48 Uhr Richtung Steg und um "
     "0:11 Uhr zurück – die Kamera geht eine Stunde nach (Peppers Sprung 0:28 statt 1:28). In ihren Clogs steckt graue Lasur, "
     "ihre rote Strickjacke wurde gewaschen, unter Brandners Fingernägeln fanden sich rote Wollfasern, und der Stoß kam von "
     "einer Person um 1,60 m (R-17). Der Zettel stammt aus ihrem Block (R-14)."),
    ("Frage 2: Im Gartenzwerg Hubert auf Herberts Grab.",
     "Um 0:11 Uhr trägt Angelika die rote Mappe Richtung Parzellen (B-13). Hubert war angeblich seit Freitagabend verschwunden "
     "(Aushang, Chat) und stand am Samstag früh „wieder im Beet“. In ihrem Vorzelt liegt der Karton eines Gartenzwergs mit "
     "Geheimfach (B-14). Am Sonntag hat sie Hubert auf Herberts Grab gestellt (Foto auf ihrem Handy, B-15)."),
    ("Frage 3: Mark Böttcher saß im Büro der Rezeption.",
     "Sven Ruppert hat ihn um 23:58 Uhr dort gesehen (R-13). Die Kiosk-Kasse bucht um 23:47, 0:04 und 0:31 Uhr je einen Korn auf "
     "„Chef“ (R-15). Er hat gelogen, weil niemand wissen sollte, dass er pleite ist und allein trinkt. Ein Mörder ist er nicht."),
]
WENDLAND_END = (
    "„Morgen früh holen die Kollegen Hubert vom Friedhof. Wenn in ihm die Mappe steckt, holen wir Angelika Wohlfahrt "
    "ins Präsidium. Aber eine Frage lässt mich nicht los: Warum lockt eine 67-Jährige einen Mann nachts an den Steg, um ihm "
    "ausgerechnet das zu zeigen, was ihren Platz billiger macht? Und warum hat er gelacht? Bereitet euch gut vor. "
    "Im Verhör zählt jedes Beweisstück.“")
