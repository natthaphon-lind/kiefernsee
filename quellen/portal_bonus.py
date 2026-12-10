"""Web-App-Teil für das Bonus-Rätsel „Der Umschlag“.

Spur: R-2 (Nachtrag: Gravur vorn auf dem Aktendeckel) + B-1 (Notiz: Rest hinten auf dem Aktendeckel).
Vorderseite: Gravur „473“ auf dem Vorhängeschloss. Rückseite: Bleistiftnotiz „…19“.
Belohnung: Jeder Spieler bekommt auf seinem Handy 1 Strafpunkt im laufenden Akt zurück.
"""
import html
from portal_akt2 import card

E = html.escape
CODE = "47319"

S = {}
S["umschlag"] = card(
    "umschlag", "Bonus · freiwillig", "Die Nummer vom Bootsschloss",
    "<p>Am Schloss der Bootskette (Asservat Nr. 8) ist eine Nummer eingraviert. Wer sie vollständig herausfindet, "
    "bekommt <b>1 Strafpunkt zurück</b> – jeder auf seinem eigenen Handy, im Akt, der gerade läuft. Der Fall lässt "
    "sich auch ohne diesen Bonus lösen.</p>"
    '<form id="bnForm" class="pinrow"><label for="bnIn">Schloss-Nummer (5 Ziffern)</label>'
    '<input id="bnIn" type="text" inputmode="numeric" maxlength="5" autocomplete="off" placeholder="_ _ _ _ _">'
    '<button type="submit">Prüfen</button></form><div id="bnMsg" class="msg" hidden></div>'
    '<button type="button" id="bnTip" class="ghost">Wo fange ich an? (kostet nichts)</button>'
    '<p id="bnTipTxt" class="small" hidden>Akte Rot: Schaut bei R-2 auf Asservat Nr. 8. Akte Blau: Schaut euch B-1 genau an. '
    "Und dann: Was ist der Deckel eurer Akte?</p>", "alle")

NAV = [("umschlag", "Bonus: Schloss-Nummer", "Freiwillig · 1 Punkt zurück")]

JS = r'''<script>
(function(){
  var $=function(id){return document.getElementById(id)}, G=window.__kgame;
  $("bnTip").addEventListener("click",function(){ $("bnTipTxt").hidden=false });
  $("bnForm").addEventListener("submit",function(e){ e.preventDefault(); var m=$("bnMsg"); m.hidden=false;
    var v=($("bnIn").value||"").replace(/\D/g,"");
    if(v.length!==5){ m.className="msg bad"; m.textContent="Die Nummer hat 5 Ziffern."; return }
    if(v.slice(0,3)==="473"&&v!=="''' + CODE + r'''"){ m.className="msg bad"; m.textContent="Der Anfang stimmt. Den Rest kennt die andere Akte."; return }
    if(v!=="''' + CODE + r'''"){ m.className="msg bad"; m.textContent="Der Hersteller kennt diese Nummer nicht. Kein Punktabzug – sucht weiter."; return }
    var r=G?G.bonus():null; m.className="msg ok";
    if(!r){ m.textContent="Richtig!"; return }
    if(r.already){ m.textContent="Richtig! Den Bonus habt ihr auf diesem Handy schon bekommen (Akt "+r.a+")."; return }
    if(r.late){ m.textContent="Richtig! Für die Gutschrift ist es leider zu spät – sie gilt nur bis zum Abschluss von Akt 3."; return }
    m.textContent="Richtig: Schloss Nr. 47319, Hersteller bestätigt. Auf diesem Handy wird in Akt "+r.a+" ein Strafpunkt gutgeschrieben"
      +(r.had?".":" – sobald ihr in diesem Akt einen Abzug bekommt.")+" Sagt der anderen Akte, dass sie die Nummer auch eingeben soll." });
})();
</script>'''
