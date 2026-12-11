"""Finale „Die Anklage“ – Inhalte für Buch und Web-App.

WAHRHEIT (vollständig):
Angelika wollte den Platz retten. Sie dachte, wenn Brandner von den Ölfässern erfährt, springt er ab. Sie lockte ihn mit dem
Zettel an den Steg, holte vorher den Bootsschlüssel (Code 1996 bei Marco abgeschaut), um ihm vom Boot aus die Stelle zu zeigen.
Brandner lachte: Mit den Fässern drücke er den Preis um die Hälfte, Böttcher müsse ja verkaufen, und „Ihr Mann hat's mir eingebrockt“.
Sie stieß ihn mit beiden Händen weg, er schlug mit dem Hinterkopf auf die Stegkante und fiel ins Wasser (Bugleine ums Handgelenk).
Sie bekam Panik, nahm die Mappe, schloss die Kette auf und stieß das Boot ab, damit es nach einem Unfall aussieht. 0:03 Nachricht an
Herbert (versehentlich in die Gruppe), gelöscht. Mappe + Schlüsselring in Hubert, Sonntag auf Herberts Grab.
Zweite Wendung: Böttcher kannte das Gutachten seit März 2026 und schrieb Brandner im Juli, es gebe keine Altlasten (Betrug).
"""

TITLE = "Die Anklage"
DATE_LINE = "Dienstag, 29. September"

LAGEBERICHT = (
    "Liebe Kollegin, lieber Kollege,\n"
    "heute früh um 7:40 Uhr haben die Kollegen Hubert vom Friedhof geholt. Er hat ein Geheimfach im Boden. Was darin lag, "
    "seht ihr in R-18 und B-18. Und es hat eine zweite Durchsuchung bei Mark Böttcher ausgelöst.\n"
    "Um 10 Uhr sitzt Angelika Wohlfahrt mit mir im Vernehmungsraum. Sie wird alles abstreiten. Ihr sitzt mit am Tisch. "
    "Jedes Mal, wenn sie lügt, legt ihr das passende Beweisstück vor – mit dem Aktenetikett oben rechts auf jeder Akte.\n"
    "Vorher schreibt ihr die Anklage: Wer, wie, warum. Und eine Frage ist noch offen: Wer hat in diesem Fall außerdem betrogen?\n"
    "Das ist euer Fall. Bringt ihn zu Ende.")

# Anklage (Team, auf dem Handy der Spielleitung)
ANKLAGE = [
    ("taeter", "Wer hat Holger Brandner getötet?",
     ["Marco Lenz", "Mark Böttcher", "Angelika Wohlfahrt", "Rita Schäfer", "Nova Sommer"], 3),
    ("hergang", "Wie ist es passiert?",
     ["Geplanter Mord: Sie hat ihn in eine Falle gelockt, um ihn zu töten.",
      "Ein Stoß im Streit. Töten wollte sie ihn nicht – aber sie ließ ihn im Wasser und vertuschte alles.",
      "Ein Unfall: Er ist auf der nassen Lasur ausgerutscht. Die Person war gar nicht am Steg.",
      "Notwehr: Brandner hat zuerst angegriffen."], 2),
    ("motiv", "Warum hat sie ihn an den Steg gelockt?",
     ["Sie wollte ihm die Fässer zeigen, damit er vom Kauf zurücktritt und der Platz bleibt.",
      "Brandner schuldete ihr Geld.",
      "Sie wollte den Platz selbst kaufen.",
      "Sie wollte Marco Lenz die Tat anhängen."], 1),
    ("bonus", "Bonus: Wer hat in diesem Fall außerdem betrogen – und wie?",
     ["Niemand. Alle anderen haben nur aus Scham gelogen.",
      "Mark Böttcher: Er kannte das Gutachten und hat Brandner die Fässer verschwiegen.",
      "Marco Lenz: Er hat die Bootsschlüssel weitergegeben.",
      "Nova Sommer: Ihre Kamera-Clips sind gefälscht."], 2),
]

# ---------------- Neue Akten ----------------
HUBERT_HEAD = "Dienstag, 29.09., 7:40 Uhr, Friedhof Seebrück, Grab Herbert Wohlfahrt. Sicherstellung durch die Spurensicherung"
HUBERT_INTRO = ("Gartenzwerg „Hubert“, 40 cm, Kunststein, rote Mütze. Im Boden ein Schraubdeckel, 12 cm. "
                "Das Geheimfach ist mit Erde verschmiert, aber trocken.")
HUBERT_FUND = [
    ("Asservat 31", "Rote Ledermappe mit Reißverschluss, Prägung „H. B.“ Darin: Vorvertrag Kiefernsee (nicht unterschrieben), "
                    "Notizbuch von Holger Brandner (B-18), ausgedruckte E-Mail (B-19)."),
    ("Asservat 32", "Schlüsselring mit zwei Bootsschlüsseln, Anhänger „Kevin“ und „Chantal“. Passt in das Kettenschloss am Steg."),
    ("Fingerspuren", "Auf dem Reißverschluss der Mappe und am Schlüsselring: Angelika Wohlfahrt. Auf der Mappe außerdem: Holger Brandner."),
    ("Am Deckel", "Graue Lasur, gleicher Farbton wie am Steg."),
]

NOTIZBUCH_HEAD = "Asservat 31b · Notizbuch von Holger Brandner, letzte Seiten (Abschrift der Kriminaltechnik)"
NOTIZBUCH = [
    ("12.07.", "Telefonat Böttcher. Frage nach Altlasten: „Nein, nichts. Sauberer Boden.“ Schriftlich bestätigen lassen! → Mail kam."),
    ("10.09.", "Sparkasse Seebrück drängt Böttcher. Der MUSS verkaufen. Gut für uns."),
    ("24.09.", "Dr. Kessler: Boden nur Sichtprüfung. Bohrungen erst nach Vertrag. Unschön, aber ok."),
    ("25.09., 22:35", "Zettel unter der Tür. „Was Ihr Gutachter nicht weiß.“ Grüner Briefkopf, Dauercamper. Wollen die mir drohen?"),
    ("25.09., 23:35", "Falls da wirklich was im Boden ist: Preis runter, mind. 40 %. Böttcher hat gelogen → hab seine Mail. "
                      "Er kann sich nicht wehren. Wer hier wen abschreckt, entscheide ich."),
]

BUERO_HEAD = "Dienstag, 29.09., 11:30 Uhr, Büro der Rezeption. Zweite Durchsuchung, Beschluss des Amtsgerichts Seebrück"
BUERO = [
    ("Fundort", "Ordner „Verkauf 2026“, Schreibtisch, unterste Schublade, abgeschlossen."),
    ("Inhalt", "Vollständige Kopie des Bodengutachtens Hartwig von 1996 mit Anlage 3 (Karte). Datumsstempel des Kopierers: 14.03.2026."),
    ("Klebezettel", "Auf Seite 1, Handschrift: „Fässer!! Erst NACH dem Verkauf melden. Kein Wort an B. – M. B.“"),
    ("Schriftvergleich", "Die Handschrift stimmt mit Mark Böttchers Unterschriften überein."),
    ("Bewertung", "Böttcher kannte die Altlast spätestens seit März 2026. Seine Aussage in R-7 („davon weiß ich nichts“) war gelogen."),
]

MAIL_HEAD = "Asservat 31c · Ausdruck aus der Mappe, mit Brandners Unterstreichungen"
MAIL = [
    ("Von", "Mark Böttcher"),
    ("An", "Holger Brandner, Brandner Freizeit & Resort GmbH"),
    ("Datum", "Sonntag, 12. Juli 2026, 22:14 Uhr"),
    ("Betreff", "AW: Kiefernsee – Fragen vor dem Vorvertrag"),
]
MAIL_TEXT = ("Sehr geehrter Herr Brandner,\n"
             "wie besprochen: Altlasten gibt es auf dem Gelände keine. Die alte Bootstankstelle wurde 2001 ordnungsgemäß "
             "zurückgebaut. Ein Gutachten dazu ist mir nicht bekannt.\n"
             "Mit freundlichen Grüßen\nMark Böttcher")
MAIL_NOTE = "Handschriftlich daneben (Brandner): „Schwarz auf weiß. Wenn das nicht stimmt, gehört der Platz uns – zu meinem Preis.“"

# ---------------- Das Verhör ----------------
VERHOER_INTRO = ("Vernehmungsraum 2, Kriminalpolizei Seebrück. Dienstag, 10:00 Uhr. Angelika Wohlfahrt sitzt aufrecht, die Hände "
                 "auf der Handtasche. Sie hat auf einen Anwalt verzichtet. Wendland nickt euch zu.")
# Runde: Aussage Angelika, akzeptierte Aktenzeichen, Reaktion bei richtigem Beweis, Tipp
VERHOER = [
    ("I war de ganze Nacht ned am Steg. Nur ums Vorzelt umadum, maximal bis zu de Mülltonna. I hob doch an Hubert gsuacht. Mehr ned.",
     ["B-13", "B-14"],
     "(Sie schaut auf das Bild. Ihre Hände rutschen von der Handtasche.) Des … des konn a jeder sei, do auf dem Film.",
     "Zeigt ihr, dass sie um Mitternacht unterwegs zum Steg war – oder dass der Steg an ihr klebt."),
    ("Und an Zettl? Den konn a jeder gschriem hom. De Blöck san doch bei der Versammlung auf alle Tisch gleng.",
     ["R-14"],
     "(Lange Pause.) Aus mein Block. Jo mei. I schreib hoit vui.",
     "Woher stammt der Zettel genau? Es gibt einen Block, in dem er noch steckt."),
    ("I hob den Mo ned ogfasst. Der is ausgrutscht, auf der nassn Farb. Des war doch ois no ned trucka.",
     ["R-17"],
     "(Sie greift an den Ärmel ihrer Strickjacke.) I woit doch nur, dass er weggeht vo mir.",
     "Was sagt die Rechtsmedizin über die Verletzungen an seiner Brust und unter seinen Fingernägeln?"),
    ("De Nachricht um drei nach zwölfe, de war für mei Schwester. Foisch tippt. Konn doch jedem passiern.",
     ["B-15"],
     "(Ganz leise.) Er hot glacht. Herbert, er hot oafach glacht.",
     "Was stand wirklich in der gelöschten Nachricht – und an wen sollte sie gehen?"),
    ("Und de Mappn vo dem Herrn? De hob i nia gseng. Nia.",
     ["R-18", "B-15"],
     "(Sie schließt die Augen.) Mei Hubert. Der hätt doch nur aufpassn soin.",
     "Wo war Hubert, und was steckte in ihm?"),
]
BLOCKS = [
    "Na und? Des beweist gor nix.",
    "Da schaung S' amoi genauer hi, Frau Kommissarin. Des hot mit mir nix zum doa.",
    "Sie woin mir wos ohenga, gö? Wei i a oide Frau bi.",
    "Des kenn i ned. Wos soi i denn dazua song?",
]
GESTAENDNIS = [
    ("Teil 1 · Warum",
     "I woit doch nur an Plotz rettn. Fast dreißg Joahr lem mir do. Mei Herbert hot mir 2019 aufm Sterbebett vo de Fässer dazeiht. "
     "Er hot si so gschamt. Und i hob ma denkt: Wenn der Brandner des siegt, nacha wui er an Plotz nimma. Nacha bleibt ois, wia's is."),
    ("Teil 2 · Am Steg",
     "De Zahln fürs Schlüsselkastl hob i beim Marco gseng, der tippt ja oiwei so langsam. I hob an Schlüssl ghoit, damit i eahm vom "
     "Boot aus de Stell zoang konn. Und nacha steh i do und dazeih eahm ois. Und er lacht. Er sogt: Perfekt, damit druck i an Preis "
     "um de Höift. Und Eahna Mo hot ma des eibrockt, sogt er. Mei Herbert. Do hob i eahm gstoßen. Mit boade Händ. I woit doch nur, "
     "dass er aufhört zum Lacha."),
    ("Teil 3 · Danach",
     "Es hot so knackst. Und nacha war er im Wossa und hot si nimma bewegt. I hob ned um Huif gruafa. I hob de Mappn gnumma und des "
     "Boot losgmocht, damit's ausschaut wia a Unfoi. Dahoam woit i am Herbert schreim, so wia oiwei. Und nacha is's in de Gruppn ganga. "
     "I hob's glei glöscht. Der Hubert hot nacha ois ghüat. I hätt's sowieso ned ausghoitn."),
]

# ---------------- Auflösung ----------------
ZEITLEISTE = [
    ("22:30", "Angelika schiebt den Zettel unter Brandners Tür (Chalet 3)."),
    ("22:41", "Marco schreibt Nova. Um 23:02 ist er im Van, bis 1:40 Uhr."),
    ("23:09", "Angelika holt mit dem Code 1996 den Bootsschlüssel. 23:12 Novas Foto vor der Rezeption."),
    ("23:14", "Böttcher zahlt in der Seeklause und setzt sich ins Büro. Korn um 23:47, 0:04, 0:31 Uhr."),
    ("23:29", "Sven am Steg: Boote angekettet."),
    ("23:41", "Brandners letzte Sprachnachricht. 23:35 notiert er: „Wer hier wen abschreckt, entscheide ich.“"),
    ("23:47", "Angelika im Chat: „Hubert suchen.“ 23:48 läuft sie an Novas Van vorbei zum Steg."),
    ("23:55", "Streit am Steg. Brandner lacht. Stoß mit beiden Händen, Kopf auf die Stegkante, Wasser."),
    ("23:58", "Sven sieht Böttcher im Büro. Kurz vor 0 Uhr hört Siggi Clogs."),
    ("0:02", "Angelika schließt die Kette auf, stößt die „Chantal“ ab. Brandner hängt an der Bugleine."),
    ("0:03", "Nachricht an Herbert landet in der Gruppe. Sofort gelöscht."),
    ("0:11", "Angelika läuft mit der Mappe zurück. Mappe und Schlüssel kommen in Hubert."),
    ("0:29", "Sven: „Chantal“ fehlt, Kette offen."),
    ("1:28", "Pepper springt vom Steg. Das Platschen um 1:30 Uhr."),
    ("6:44", "Rita findet Brandner im Schilf und ruft die Polizei."),
]
AUFLOESUNG = [
    ("Angelika Wohlfahrt",
     "Die Staatsanwaltschaft erhebt Anklage wegen Körperverletzung mit Todesfolge und weil sie Brandner im Wasser liegen ließ. "
     "Ob das als Totschlag gilt, entscheidet das Gericht. Gemordet hat sie nicht: Sie wollte Brandner abschrecken, nicht töten."),
    ("Mark Böttcher",
     "Er wusste seit März von den Fässern und hat Brandner schriftlich belogen. Gegen ihn ermitteln jetzt das Betrugsdezernat und die "
     "Untere Wasserbehörde. Der Verkauf ist geplatzt, der Platz kommt unter Zwangsverwaltung."),
    ("Marco Lenz",
     "Er hat gelogen, um seinen Job zu retten. Den Job hat er trotzdem verloren – und Nova Sommer gewonnen. Die beiden sind mit dem Van Richtung Ostsee."),
    ("Der Kiefernsee",
     "Im Frühjahr holt eine Fachfirma zwölf Fässer aus dem Schilf. Die Dauercamper bleiben. Hubert steht wieder auf Parzelle 7 – "
     "Rita gießt die Blumen."),
]
EPILOG = (
    "„Ihr habt nicht nur eine Täterin gefunden. Ihr habt verstanden, warum. Das ist der Unterschied zwischen einem Ermittler "
    "und einem guten Ermittler. Ich habe euch für eine Beförderung vorgeschlagen. Ruht euch aus. Am Montag liegt eine neue Akte "
    "auf meinem Schreibtisch. Und die hat es in sich.“")

# Sterne
STERNE = [
    ("Euer Verdacht stimmt schon nach Akt 1", "3 Sterne"),
    ("… erst nach Akt 2", "2 Sterne"),
    ("… erst nach Akt 3", "1 Stern"),
    ("Richtige Täterin in der Anklage (Fall gelöst)", "+1 Stern"),
    ("Richtiger Tathergang", "+1 Stern"),
    ("Bonus: Böttchers Betrug erkannt", "+1 Stern"),
    ("Im Schnitt mindestens 7 von 10 Punkten pro Akt (mit Verhör)", "+1 Stern"),
]

# Epilog für die Leser (Web-App, nach der Wertung)
LESER_GRUSS = "Liebe Ermittlerinnen, liebe Ermittler,"
LESER_TEXT = [
    "ihr habt es geschafft. Zwei Akten, drei Akte, ein Verhör – und am Ende eine Wahrheit, die keiner von euch allein "
    "hätte finden können. Akte Rot wusste, was Akte Blau fehlte, und umgekehrt. Genau dafür ist dieses Spiel gemacht: "
    "dass ihr euch gegenübersitzt, einander zuhört, zweifelt, streitet und am Ende gemeinsam sicher seid.",
    "Holger Brandner ist nicht durch einen geplanten Mord gestorben, sondern durch einen Streit, der zu weit ging – und "
    "durch ein Geheimnis, das seit Jahrzehnten im Schilf lag. Manchmal ist die Wahrheit kleiner und trauriger, als man denkt. "
    "Herauszufinden, warum etwas geschehen ist, ist die eigentliche Arbeit.",
    "Danke, dass ihr am Kiefernsee ermittelt habt. Wenn euch der Fall gefallen hat, freue ich mich sehr über eine ehrliche "
    "Rezension. Sie hilft anderen Ermittlerteams, diesen Fall zu finden.",
    "Euer Ausweis bleibt gültig: Sterne, Dienstgrad und Dienstnummer nehmt ihr mit in den nächsten Fall.",
]
LESER_NAME = "Natthaphon Lind"
BAND2_TEXT = [
    "Kriminalpolizei Seebrück, ein Montagmorgen. Wendland stellt einen verstaubten Karton auf den Tisch: ein ungelöster Fall "
    "aus dem Herbst 1989, wenige Wochen bevor die Mauer fiel.",
    "Dazu gibt es zwei Akten. Eine stammt aus dem Westen, die andere aus dem Archiv der Stasi. Jede erzählt nur die halbe "
    "Geschichte – und jede lügt an einer anderen Stelle.",
    "„Ihr kennt das Prinzip“, sagt Wendland. „Rot und Blau. Diesmal ist die Spur nur ein bisschen kälter.“",
]
