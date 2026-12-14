"""Zusatzinhalte (Ausbau auf 100 Seiten): Übungsfall, Nebenspur Rita (Akt 3), Asservatenkammer, Epilog-Seiten,
Lösungswege, Nochmal spielen, Vorschau. Buch und Web-App lesen von hier.

ÜBUNGSFALL (Wahrheit): Mia Krüger (11, Enkelin von Paul Krüger, Klasse 5b, Projektwoche „Unser Gartenzwerg auf Weltreise“)
hat Gustav in der Nacht zum Mittwoch nach dem Regen mit dem Bollerwagen geholt und morgens zum Bahnhof gebracht.
Ernst Haller (Skat bis nach Mitternacht, Schuhgröße 46) und Doris Pahl (in Hamburg) waren es nicht.

NEBENSPUR RITA (Akt 3): Rita wirft Samstag 5:10 Uhr eine rote Jacke in den Altkleidercontainer. Die Jacke hat am Donnerstag
am Backofen Feuer gefangen. Faservergleich: Acryl, nicht die Schurwolle unter Brandners Nägeln. Ihr Fitnessarmband zeigt
Schlaf von 22:41 bis 4:52 Uhr ohne einen Schritt. Rita ist raus.
"""

# ---------------- Übungsfall ----------------
UE_TITLE = "Der Fall Gartenzwerg"
UE_WENDLAND = ("„Bevor ich euch an den Kiefernsee schicke, will ich sehen, wie ihr zusammenarbeitet. Hier ein Fall aus der "
               "Polizeischule. Klein, harmlos, zehn Minuten. Er zählt nicht für eure Punkte. Aber er zeigt euch, wie das hier läuft: "
               "Keiner von euch hat alles. Erst wenn ihr redet, seht ihr das ganze Bild.“")
UE_STEPS = [
    "Lest zusammen Seite 7: den Fall und die Personen.",
    "Dann blättert ihr um. Akte Rot liest nur Seite 8, Akte Blau nur Seite 9 – die steht für Rot auf dem Kopf.",
    "Jeder scannt den QR-Code auf seiner Seite. Rot öffnet ein Foto und vergrößert es mit zwei Fingern. "
    "Blau öffnet einen Blog, der mit einem Passwort gesperrt ist – das Passwort steht in der Akte von Rot.",
    "Erzählt euch, was ihr gefunden habt. Erst zusammen ergibt es ein Bild.",
    "Auf Seite 10 kreuzt ihr gemeinsam an. Dann prüft ihr in der Web-App unter „Übungsfall“.",
]
UE_LAGE = ("Kleingartenverein „Am Mühlbach“, Seebrück. Am Mittwochmorgen, 16. September, ruft Paul Krüger (72) von Parzelle 12 "
           "bei der Polizei an: Sein Gartenzwerg Gustav ist weg. 60 Zentimeter, 9 Kilo, rote Mütze, seit 1985 im Vorgarten. "
           "Am Dienstagabend um 20 Uhr stand er noch auf seinem Sockel. Am Abend hat es bis 21 Uhr geregnet.")
UE_CAST = [
    ("Paul Krüger", "72", "Besitzer von Gustav, Parzelle 12."),
    ("Ernst Haller", "69", "Nachbar auf Parzelle 11. Findet Gustav „Kitsch“ und sagt das laut."),
    ("Doris Pahl", "58", "Vorsitzende des Vereins. Achtet streng auf die Satzung."),
    ("Mia Krüger", "11", "Pauls Enkelin. Wohnt diese Woche bei Opa in der Laube."),
    ("Ben Haller", "10", "Ernsts Enkel. Ist diese Woche bei Opa zu Besuch, Parzelle 11."),
]
UE_ROT_HEAD = "Mittwoch, 16.09., 9:30 Uhr, Parzelle 12. Spurensicherung durch Polizeianwärterin Kühn"
UE_ROT = [
    ("Sockel", "Leer, frische Erde am Rand. Keine Werkzeugspuren. Gustav wurde nicht abgebrochen, sondern hochgehoben."),
    ("Spur A", "Abdrücke von Kinder-Gummistiefeln im nassen Beet, Größe 32. Im Profil ist ein Motiv zu sehen. Sie führen "
               "vom Sockel zum Gartentor und weiter Richtung Bahnhofsweg. Das Foto der Sohle (Lichtbild Ü-2) liegt in der Web-App."),
    ("Spur B", "Zwei schmale Radspuren, 40 cm auseinander, neben den Abdrücken. Typisch für einen Bollerwagen."),
    ("Zeitpunkt", "Die Abdrücke sind scharf und nicht verwaschen. Sie sind nach dem Regen entstanden, also nach 21 Uhr."),
    ("Parzelle 11", "Vor der Laube von Ernst Haller stehen seine Gartenschuhe, Größe 46. Trocken, Spinnweben am Schaft."),
    ("Briefkasten", "Brief von Doris Pahl an Paul Krüger, Montag: „Zwerge über 50 cm sind laut Satzung verboten. "
                    "Gustav muss bis Samstag weg!“"),
    ("Laube 12", "An der Pinnwand ein Zettel in Kinderschrift: „Klassenblog · Passwort: SEEHUND“."),
]
UE_ROT_QR = ("Scannt den Code oder öffnet in der Web-App „Übungsfall“ und tippt auf „Foto Spur A“. Tippt auf das Foto und "
             "vergrößert es mit zwei Fingern. Was ist im Profil?")
UE_BLAU_HEAD = "Mittwoch, 16.09., 10:00–11:30 Uhr. Befragungen durch Polizeianwärter Brandt"
UE_BLAU = [
    ("Paul Krüger", [
        ("F", "Wer war heute Nacht bei Ihnen?"),
        ("A", "Nur meine Enkelin Mia. Die schläft diese Woche bei mir in der Laube. "
              "Heute früh war sie schon um sieben weg. Ganz aufgeregt war die."),
    ]),
    ("Ernst Haller", [
        ("F", "Sie mögen Gustav nicht?"),
        ("A", "Den Kitsch fass ich nicht mal mit der Zange an. Dienstag war Skat im Vereinsheim, bis nach Mitternacht. "
              "Fragen Sie den Wirt."),
        ("F", "Und Ihr Enkel Ben?"),
        ("A", "Der hat drüben bei mir geschlafen, meine Frau war die ganze Nacht bei ihm. Gummistiefel hat der gar nicht dabei, nur seine Turnschuhe."),
    ]),
    ("Doris Pahl", [
        ("F", "Sie haben Herrn Krüger einen Brief geschrieben."),
        ("A", "Das ist mein gutes Recht. Satzung ist Satzung. Ich war seit Montag bei meiner Schwester in Hamburg. "
              "Ich bin erst heute früh mit dem ersten Zug zurückgekommen."),
    ]),
]
UE_BLAU_QR = ("Die Kollegen haben den Klassenblog der 5b gefunden, neuer Beitrag heute um 7:40 Uhr. Er ist mit einem Passwort "
              "gesperrt. Scannt den Code oder öffnet in der Web-App „Übungsfall“ › „Klassenblog“ und gebt das Passwort ein. "
              "Fragt Akte Rot danach.")
UE_BLOG_HEAD = "Klassenblog der Grundschule Seebrück · Klasse 5b · Mittwoch, 16.09., 7:40 Uhr"
UE_BLOG = ("Projektwoche „Auf großer Reise“ – Tag 1: Unser Reisender ist am Bahnhof Seebrück angekommen! "
           "Heute früh vor der Schule kam er im Bollerwagen. Ganz schön schwer war er. Sein Besitzer weiß noch nichts. Überraschung! – Eure 5b")
UE_BLOG_PW = "SEEHUND"
UE_BLOG_FOTO = ("Foto zum Beitrag: Ein Gartenzwerg mit roter Mütze sitzt auf einer Bank am Bahnsteig. Daneben stehen zwei gelbe "
                "Kinder-Gummistiefel. Auf der Spitze jedes Stiefels: ein Entenkopf.")
UE_Q = [("Frage 1", "Wer hat Gustav mitgenommen?", ["Ernst Haller", "Doris Pahl", "Mia Krüger", "Ben Haller"]),
        ("Frage 2", "Warum?", ["aus Ärger über den Kitsch", "wegen der Vereinssatzung", "für ein Schulprojekt",
                                "um ihn zu verkaufen"])]
UE_Q.append(("Frage 3", "Welches Motiv hat die Sohle von Spur A?", ["ein Stern", "ein Entenkopf", "ein Fußball", "eine Blume"]))
UE_RIGHT = (3, 3, 2)
UE_WRONG = ["Frage 1 passt noch nicht. Welches Motiv hat die Sohle auf dem Foto von Rot – und welche Stiefel stehen auf dem "
            "Blogfoto von Blau? Wer hat überhaupt Gummistiefel dabei?",
            "Frage 1 stimmt. Frage 2 passt noch nicht. Lest den Blog-Beitrag in der Web-App noch einmal genau.",
            "Frage 1 und 2 stimmen. Frage 3 passt noch nicht. Akte Rot: Öffnet „Foto Spur A“ und vergrößert die Sohle mit zwei Fingern."]
UE_RIGHT_MSG = ("Richtig! Mia hat Gustav nach dem Regen mit dem Bollerwagen zum Bahnhof gebracht. Rot hat auf dem Foto den "
                "Entenkopf in der Sohle gefunden, Blau hat mit Rots Passwort den Blog geöffnet: Gustav am Bahnhof, daneben "
                "gelbe Entenstiefel, Projektwoche der 5b. Ben hat nur Turnschuhe dabei, Ernst Haller trägt Größe 46 und war "
                "beim Skat, Doris Pahl war in Hamburg. Keiner von euch hatte alles – genau so läuft der echte Fall. "
                "Weiter im Buch auf Seite 11.")
UE_LEARN = [
    ("Redet über alles", "Rot hatte die Stiefelspur und das Passwort, Blau den Blog und die Aussagen. Allein hätte keiner "
                         "den Fall gelöst."),
    ("Die Web-App gehört dazu", "Rot hat ein Foto vergrößert, Blau hat ein Passwort eingegeben. Genauso öffnet ihr im echten "
                                "Fall Fotos, Tonaufnahmen, Videos, Codes und einen Spurenscanner. Der QR-Code auf einer Akte "
                                "führt direkt dorthin."),
    ("Achtet auf Fallen", "Haller hatte ein Motiv, Pahl einen Grund. Ein Motiv ist noch kein Beweis. Prüft, wer wann wo war."),
    ("Im echten Fall zählt jeder Versuch", "Ab Akt 1 kosten Fehlversuche und Hinweise Punkte – und eure Sterne hängen davon ab, "
                                           "wie früh ihr richtig liegt."),
]

# ---------------- Nebenspur Rita (Akt 3) ----------------
CONT_HEAD = ("Samstag, 26.09., 5:10 Uhr, Schranke. Aussage des Lieferfahrers Jens Ott, 44, Bäckerei Hansen, "
             "aufgenommen am Montag, 28.09., 13:20 Uhr")
CONT_AUSSAGE = [
    ("F", "Was haben Sie am Samstagmorgen gesehen?"),
    ("A", "Ich bring jeden Morgen um fünf die Brötchen für den Kiosk. Da stand die Rita am Altkleidercontainer an der "
          "Schranke und hat einen blauen Müllsack reingestopft. Oben guckte was Rotes raus. Und sie hat sich umgeguckt, "
          "als sollte sie keiner sehen."),
    ("F", "Sicher, dass es Frau Schäfer war?"),
    ("A", "Klar. Die nimmt mir doch jeden Morgen die Kisten ab. An dem Tag hat sie kaum guten Morgen gesagt."),
]
CONT_FUND = [
    ("Sicherstellung", "Montag, 28.09., 14:00 Uhr. Altkleidercontainer an der Schranke, blauer Müllsack (Asservat 23)."),
    ("Inhalt", "Rote Strickjacke, Größe 44, rechter Ärmel angesengt. Ein verbrannter Topflappen. Ein Geschirrtuch."),
    ("Weiter", "Fasern aus der Jacke gehen an die Kriminaltechnik zum Vergleich mit den Fasern unter Brandners Fingernägeln (R-17)."),
]
RITA3_HEAD = "Montag, 28.09., 15:30 Uhr, Kiosk. Zweite Befragung durch KK Brüggemann. Rita Schäfer, 59"
RITA3 = [
    ("F", "Frau Schäfer, was haben Sie am Samstag um fünf in den Altkleidercontainer geworfen?"),
    ("A", "Ach, das! Meine alte Strickjacke. Am Donnerstag hat mir der Ärmel am Backofen Feuer gefangen. Die stinkt nach "
          "verbranntem Plastik. In meinen Restmüll kommt die nicht, da meckert der Chef."),
    ("F", "Warum haben Sie sich umgeschaut?"),
    ("A", "Um fünf laufen da Wildschweine rum. Da guck ich mich immer um. Sie können ja den Siggi fragen, der hat mich "
          "am Donnerstag noch ausgelacht."),
]
RITA3_CHAT_HEAD = "Vom Handy von Siggi Kowalski, Privatchat mit Rita, Donnerstag, 24.09."
RITA3_CHAT = [("Siggi", "19:12", "Na, Feuerwehrfrau? 😂 Schon wieder alles heil?"),
              ("Rita", "19:20", "Arm ist ok. Jacke ist hin. Und der ganze Kiosk riecht nach Grillanzünder."),
              ("Siggi", "19:21", "Hauptsache dir ist nix passiert 👍")]
FASER_HEAD = "Kriminaltechnik Seebrück · Faservergleich · Montag, 28.09., 18:30 Uhr"
FASER = [
    ("Spur", "Fasern unter Brandners Fingernägeln, rechte Hand (aus R-17)."),
    ("Befund Spur", "Schurwolle, dunkelrot, Naturfaser mit Schuppen. Kein Waschmittel nachweisbar."),
    ("Asservat 23", "Jacke aus dem Altkleidercontainer (Rita Schäfer): 100 % Acryl, maschinengestrickt, hellrot. "
                    "Ärmel mit Brandspuren, passend zu einem Backofen."),
    ("Ergebnis", "Keine Übereinstimmung. Die Fasern unter den Fingernägeln stammen NICHT von Asservat 23."),
    ("Asservat 22", "Strickjacke von Parzelle 7, frisch gewaschen. Untersuchung läuft, Ergebnis am Dienstag."),
]
ARMBAND_HEAD = ("Fitnessarmband von Rita Schäfer, freiwillig herausgegeben am Montag. Auswertung der Kriminaltechnik, "
                "Nacht von Freitag auf Samstag")
ARMBAND = [
    ("22:41", "eingeschlafen"),
    ("23:20 – 1:10", "überwiegend Tiefschlaf, keine Wachphase, Puls 52–56"),
    ("22:41 – 4:52", "0 Schritte"),
    ("4:52", "aufgewacht, Wecker"),
    ("4:58 – 5:20", "786 Schritte"),
]
ARMBAND_NOTE = ("Kriminaltechnik: Der Hautsensor war die ganze Nacht aktiv. Das Armband lag also nicht auf dem Nachttisch, "
                "sondern war am Handgelenk.")
ARMBAND_RITA = "„Das Ding hat mir meine Tochter geschenkt. Wegen dem Herz. Ich hab's nie abgemacht.“ – Rita Schäfer"

# ---------------- Epilog ----------------
ZEITUNG_DATE = "Samstag, 3. Oktober · Seite 3 · Lokales"
ZEITUNG_TITLE = "Tod am Kiefernsee: Dauercamperin gesteht"
ZEITUNG_LEAD = ("Eine Woche nach dem Tod des Investors Holger Brandner (58) hat die Polizei den Fall aufgeklärt. "
                "Eine 67 Jahre alte Dauercamperin hat gestanden.")
ZEITUNG_TEXT = (
    "Seebrück. Es sollte das Ende des Campingplatzes am Kiefernsee werden: Ein Resort mit Glamping-Zelten statt der "
    "Dauercamper, die zum Teil seit Jahrzehnten am See leben. Dann wurde Holger Brandner am Samstag vor einer Woche tot "
    "im Schilf gefunden.\n"
    "Nach Angaben der Kriminalpolizei hat eine 67-jährige Dauercamperin den Investor in der Nacht an den Bootssteg bestellt. "
    "Bei einem Streit stieß sie ihn, er schlug mit dem Kopf auf die Stegkante und ertrank. Statt Hilfe zu holen, ließ sie "
    "das Tretboot treiben, damit es wie ein Unfall aussah. Die Staatsanwaltschaft hat Anklage erhoben.\n"
    "„Den Fall hat ein junges Ermittlerteam gelöst, das Akten verglichen hat, die einzeln nichts bedeutet haben“, sagte "
    "Erste Kriminalhauptkommissarin Jutta Wendland. Die beiden seien für eine Beförderung vorgeschlagen. Namen nannte sie nicht.")
ZEITUNG_BOX_TITLE = "Altöl im Schilf: Betreiber unter Verdacht"
ZEITUNG_BOX = ("Bei den Ermittlungen fanden Taucher alte Ölfässer im Schilf. Gegen den Platzbetreiber ermittelt das "
               "Betrugsdezernat: Er soll von den Fässern gewusst und es dem Investor verschwiegen haben. Auf dem Platz "
               "atmen die Dauercamper erst einmal auf, auch wenn der Grund dafür ein trauriger ist.")
ZEITUNG_KURZ = [("Wetter", "Sonntag sonnig, 17 Grad, schwacher Wind aus Südwest."),
                ("Kleingärten", "Gartenzwerg Gustav ist von seiner Weltreise zurück. Die Klasse 5b sagt Danke."),
                ("Seeklause", "Ab Montag Winterpause. Wirt Kalle Strunk: „Bis April, Leute!“")]

DIENSTBUCH_INTRO = ("Ein Buch, viele Ermittler: Tragt hier ein, wer den Fall gelöst hat. Gebt das Buch danach weiter – die "
                    "Web-App startet mit „Neues Spiel“ von vorn, euer Dienstgrad bleibt auf eurem Handy.")

# ---------------- So hättet ihr es lösen können ----------------
# (Frage, Kette der Spuren, Schluss, Falle)
LOESUNG = [
    ("AKT 1", "Was ist in dieser Nacht passiert?", [
        ("Wo?", [("R-1", "graue Lärchensplitter in der Kopfwunde"), ("B-5", "Holzbank am Strand abgebaut, Boot aus Kunststoff"),
                 ("B-2", "Marco streicht am Donnerstag den Steg grau")],
         "am Bootssteg", "Das Tretboot im Schilf lässt an einen Sturz aus dem Boot denken."),
        ("Wann?", [("B-3", "23:41 Sprachnachricht: er lebt noch"), ("R-3", "0:30 „Chantal“ weg")],
         "zwischen 23:41 und 0:30 Uhr", "Das Platschen um 1:30 Uhr (R-4) war Novas Hund Pepper (B-4)."),
        ("Was fehlt?", [("B-1", "Brandner hat die rote Mappe bei der Versammlung"), ("R-2", "auf der Fundliste fehlt sie")],
         "die rote Ledermappe", "Auf der Fundliste fehlen zwei Antworten: Kamera und Mappe. Nur Blau weiß, was er wirklich dabeihatte."),
    ]),
    ("AKT 2", "Wer lügt?", [
        ("Der Schlüssel", [("R-8", "Fach 3 um 23:09 Uhr mit Code 1996 geöffnet"), ("B-10", "1996 hat Mark Böttcher übernommen"),
                           ("B-4", "23:12 Uhr Person mit Taschenlampe vor der Rezeption")],
         "aus dem Schlüsselkasten, mit dem Code", "1969 ist das Jahr, in dem der Vater eröffnet hat – nicht der Code."),
        ("Das Geheimnis", [("B-6", "Gutachten 1996: rund 12 Fässer Altöl"), ("B-7", "Karte zeigt die Stelle"),
                           ("R-10", "Taucher bergen ein Fass"), ("R-9", "Zettel: „was Ihr Gutachter nicht weiß“")],
         "Ölfässer im Schilf drücken den Preis", "Ritas Benzingeruch aus Akt 1 (R-4) war schon ein Hinweis."),
        ("Die Lügner", [("R-6 + B-9", "Lenz „im Bett“, schreibt aber um 23:02 „Bin da“"),
                        ("R-7 + B-12", "Böttcher „bis halb eins in der Seeklause“, zahlt aber um 23:14")],
         "Marco Lenz und Mark Böttcher", "Sven wirkt verdächtig, aber seine Abdrücke passen zu seinen Runden (R-11)."),
    ]),
    ("AKT 3", "Die Wahrheit am Steg", [
        ("Wer war am Steg?", [("B-13", "Van-Kamera geht 1 Stunde nach: 23:48 hin, 0:11 zurück"),
                              ("R-13 + R-15", "Sven auf Runde, Böttcher im Büro"),
                              ("B-14 + B-17", "Ritas Clogs staubig, Armband: die ganze Nacht im Bett"),
                              ("R-17 + R-14", "Stoß von einer Person um 1,60 m, Zettel aus Angelikas Block")],
         "Angelika Wohlfahrt", "Die Kamerazeit 22:48 wirkt wie „vor der Tat“. Und Ritas Jacke im Container ist Acryl, nicht Wolle."),
        ("Wo ist die Mappe?", [("B-13", "0:11 Uhr: rote Mappe unter dem Arm"), ("B-14", "Karton: Gartenzwerg mit Geheimfach"),
                               ("B-14 + R-16", "Ehering 14.06.1980 = PIN 140680"), ("B-15", "Foto: Hubert auf Herberts Grab")],
         "in Hubert auf dem Friedhof", "„Hubert ist wieder da!“ klingt harmlos – genau deshalb ist es wichtig."),
        ("Wo war Böttcher?", [("R-13", "Sven sieht ihn um 23:58 im Büro"), ("R-15 + B-16", "Kasse bucht Korn 23:47, 0:04, 0:31")],
         "im Büro der Rezeption", "Gelogen hat er aus Scham, nicht wegen der Tat."),
    ]),
    ("FINALE", "Die Anklage", [
        ("Das Verhör", [("B-13 / B-14 / R-18", "Runde 1: Sie war doch am Steg"), ("R-14", "Runde 2: der Zettel aus ihrem Block"),
                        ("R-17 / R-18", "Runde 3: Stoß mit beiden Händen, Wollfasern"), ("B-15", "Runde 4: die gelöschte Nachricht"),
                        ("R-18 / B-15 / B-13", "Runde 5: Mappe in Hubert")],
         "fünf Lügen, fünf Beweise", "Wer zu früh das stärkste Beweisstück spielt, verliert Punkte."),
        ("Der Hergang", [("R-17", "keine Abwehrverletzungen, ein Stoß"), ("R-9 + R-14", "Zettel: Treffen am Steg, um etwas zu zeigen"),
                        ("B-18", "Brandner: „Wer hier wen abschreckt, entscheide ich.“")],
         "ein Stoß im Streit, dann vertuscht", "„Geplanter Mord“ passt zum Zettel – aber nicht zur Rechtsmedizin."),
        ("Der Bonus", [("R-19", "Klebezettel: „Erst NACH dem Verkauf melden“, März 2026"),
                       ("B-19", "Mail im Juli: „Altlasten gibt es keine“"), ("B-18", "Brandner: „Böttcher hat gelogen“")],
         "Böttcher hat Brandner betrogen", "Lenz hat gelogen, aber nicht betrogen."),
    ]),
]

# ---------------- Nochmal spielen ----------------
NOCHMAL = [
    ("Das Buch weitergeben", "Schreibt eure Notizen mit Bleistift oder auf ein eigenes Blatt. Dann bleibt das Buch frisch für die "
                             "Nächsten. In der Web-App startet „Neues Spiel“ den Fall von vorn. Euer Dienstgrad bleibt."),
    ("Als Spielleitung", "Ihr kennt die Lösung schon? Spielt mit Freunden, die sie nicht kennen, als Spielleitung: "
                                "Ihr lest nichts vor, gebt nur Hinweise, wenn jemand festhängt, und achtet auf die goldene Regel."),
    ("Der Krimiabend", "Eine Person, die den Fall kennt, spielt Hauptkommissarin Wendland: Sie liest die Lageberichte laut vor, "
                       "gibt die Hinweise und spricht im Finale Angelika. Dazu ein Glas Wein und Licht aus."),
]
VARIANTEN = [
    ("Zu dritt oder zu viert", "Bildet zwei Teams, Rot und Blau. Verteilt Rollen: Eine Person liest vor, eine schreibt mit, "
                               "eine bedient das Handy. Wechselt nach jedem Akt."),
    ("Allein ermitteln", "Lest innerhalb jedes Akts zuerst alle Seiten von Akte Rot, dann alle von Akte Blau. Macht euch für jede Farbe einen eigenen "
                         "Zettel. Die Web-App spielt ihr mit einem Handy auf Akte Rot."),
    ("Profi-Modus", "Keine Hinweise, 45 Minuten pro Akt. Stellt einen Wecker. Wer es schafft, trägt sich mit „Profi“ ins Dienstbuch ein."),
    ("Ohne Kamera", "Jeder QR-Code hat ein Ziel im Menü der Web-App. Und jedes Aktenzeichen lässt sich im Verhör auch eintippen."),
]

# ---------------- Vorschau ----------------
VORSCHAU = ("„Montag, 8:10 Uhr. Ein Hotelzimmer, von innen abgeschlossen. Ein Gast, der nie eingecheckt hat. Ein Zimmermädchen, "
            "das schwört, sie habe nichts gesehen. Und ein Schlüssel, der in einer Schublade liegt, in die er nicht gehört.\n"
            "Ich habe euch angefordert. Packt eure Ausweise ein.“")
VORSCHAU_NOTE = ("Euer nächster Fall wartet. Euer Dienstgrad, eure Sterne und eure Dienstnummer laufen weiter. Notiert eure "
                 "Dienstnummer hier, falls ihr das Handy wechselt.")

# Epilog an die Leser (Buch S. 101) und Kontakt/Rezension (S. 102)
LESER_HEAD = ("EPILOG", "Liebe Ermittlerinnen, liebe Ermittler,", "ein paar Zeilen zum Schluss")
LESER_TEXT = (
    "ihr habt es geschafft. Zwei Akten, drei Akte, ein Verhör – und am Ende eine Wahrheit, die keiner von euch allein "
    "hätte finden können. Akte Rot wusste, was Akte Blau fehlte, und umgekehrt. Genau dafür ist dieses Spiel gemacht: "
    "dass ihr euch gegenübersitzt, einander zuhört, zweifelt, streitet und am Ende gemeinsam sicher seid.\n"
    "Holger Brandner ist nicht durch einen geplanten Mord gestorben, sondern durch einen Streit, der zu weit ging – und "
    "durch ein Geheimnis, das seit Jahrzehnten im Schilf lag. Manchmal ist die Wahrheit kleiner und trauriger, als man "
    "denkt. Herauszufinden, warum etwas geschehen ist, ist die eigentliche Arbeit.\n"
    "Danke, dass ihr am Kiefernsee ermittelt habt. Wenn euch der Fall gefallen hat, freue ich mich sehr über eine ehrliche "
    "Rezension. Sie hilft anderen Ermittlerteams, diesen Fall zu finden. Den Code dafür findet ihr auf der nächsten Seite.")
LESER_NAME = "Natthaphon Lind"
BAND2_TEXT = (
    "Kriminalpolizei Seebrück, ein Montagmorgen. Wendland stellt einen verstaubten Karton auf den Tisch: ein ungelöster "
    "Fall aus dem Herbst 1989, wenige Wochen bevor die Mauer fiel.\n"
    "Dazu gibt es zwei Akten. Eine stammt aus dem Westen, die andere aus dem Archiv der Stasi. Jede erzählt nur die halbe "
    "Geschichte – und jede lügt an einer anderen Stelle.\n"
    "„Ihr kennt das Prinzip“, sagt Wendland. „Rot und Blau. Diesmal ist die Spur nur ein bisschen kälter.“")
KONTAKT_MAIL = "ermittlungsfall@icloud.com"
DIENSTBUCH_PFAD = "dienstbuch.html"     # Weiterleitung auf dienstbuch.pdf (Ausdruck)
REZENSION_PFAD = "rezension.html"       # Weiterleitung auf GitHub Pages, Ziel nach Veröffentlichung eintragen
