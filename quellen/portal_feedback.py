"""Web-App-Teil: Umfrage „Eure Meinung“ (anonym), Versand per Web3Forms an die Autoren-Adresse.

Der Access Key ist öffentlich unbedenklich (verrät die Ziel-Adresse nicht). Neue Adresse = neuer Key.
Die Mail enthält oben einen Block „FEEDBACK-BLOCK“, der sich 1:1 an Claude weitergeben lässt.
"""
import html, json
from portal_akt2 import card

E = html.escape
ACCESS_KEY = "409a44e8-9ba8-4a85-ba09-abd66c10947c"    # von Harry, siehe web3forms.com
BAND = "Band 1 · Ausverkauf am Kiefernsee"
ENDPOINT = "https://api.web3forms.com/submit"

PARTS = ["Übungsfall", "Akt 1", "Akt 2", "Akt 3", "Verhör im Finale", "Wertung und Beförderung"]
PUZZLES = ["keins, alles war machbar", "Übungsfall", "Akt 1 lösen", "UV-Lampe (R-8)", "Alte Karte (R-10)", "Mailbox (B-8)",
           "Akt 2 lösen", "Van-Kamera (B-13)", "Spurenscanner (R-14)", "Kassenjournal (R-15)", "Handy-PIN (B-15)",
           "Akt 3 lösen", "Anklage", "Verhör", "Bonus: Schloss-Nummer"]
LIKES = ["zwei getrennte Akten", "Web-App auf dem Handy", "Zeugenstimmen und Verhör", "echte Fotos", "Rätsel mit dem Handy",
         "die Geschichte", "Punkte und Beförderung"]


def _radio(name, opts, cls="opt"):
    return '<div class="opts">' + "".join(
        f'<label class="{cls}"><input type="radio" name="{name}" value="{E(o)}"><span>{E(o)}</span></label>' for o in opts) + "</div>"


def _check(name, opts):
    return '<div class="opts">' + "".join(
        f'<label class="opt"><input type="checkbox" name="{name}" value="{E(o)}"><span>{E(o)}</span></label>' for o in opts) + "</div>"


def _q(n, title, body, note=""):
    return (f'<fieldset class="fq"><legend><span class="fn">{n}</span> {E(title)}</legend>'
            + (f'<p class="small">{E(note)}</p>' if note else "") + body + "</fieldset>")


stars = '<div class="fstars" role="radiogroup" aria-label="Sterne">' + "".join(
    f'<label><input type="radio" name="note" value="{i}"><span aria-label="{i} Sterne">★</span></label>' for i in range(5, 0, -1)) + "</div>"

S = {}
S["feedback"] = card(
    "feedback", "Für beide · anonym", "Eure Meinung zum Fall",
    '<div id="fbForm">'
    "<p>Wendland will wissen, wie der Fall für euch war – und ich auch. Jeder füllt den Bogen auf seinem eigenen Handy aus. "
    "Das dauert etwa zwei Minuten. Eure Antworten helfen direkt beim nächsten Band.</p>"
    + _q(1, "Wie hat euch der Fall insgesamt gefallen?", stars)
    + _q(2, "Wie schwer war der Fall?", _radio("schwer", ["viel zu leicht", "eher leicht", "genau richtig", "eher schwer", "viel zu schwer"]))
    + _q(3, "Was hat euch am besten gefallen?", _check("gut", LIKES), "Mehrere Antworten möglich.")
    + _q(4, "Welcher Teil war euer Highlight?", _radio("highlight", PARTS))
    + _q(5, "Wo habt ihr am längsten festgesteckt?", f'<select name="raetsel"><option value="">bitte wählen</option>'
         + "".join(f'<option>{E(p)}</option>' for p in PUZZLES) + "</select>")
    + _q(6, "Hat etwas nicht funktioniert?", _radio("problem", ["nein, alles lief", "ja"])
         + '<textarea name="problem_text" rows="3" maxlength="1500" placeholder="Was genau? Welcher Akt, welche Akte, welches Handy?" hidden></textarea>')
    + _q(7, "Wie lange habt ihr insgesamt gespielt?", _radio("dauer", ["unter 2 Stunden", "2 bis 3 Stunden", "3 bis 4 Stunden", "über 4 Stunden"]))
    + _q(8, "An wie vielen Abenden?", _radio("abende", ["an einem Stück", "2 Abende", "3 oder mehr"]))
    + _q(9, "Wer hat gespielt?", _radio("wer", ["als Paar", "mit Freunden", "in der Familie", "allein", "zu dritt oder mehr"]))
    + _q(10, "Würdet ihr einen weiteren Fall spielen?", _radio("band2", ["ja, auf jeden Fall", "vielleicht", "eher nicht"]))
    + _q(11, "Welchen Fall wünscht ihr euch als Nächstes?", '<textarea name="wunsch" rows="3" maxlength="1500" placeholder="Ort, Zeit, Thema, Verbrechen – alles ist erlaubt. Zum Beispiel: ein Fall auf einem Kreuzfahrtschiff, in einer Skihütte, in den 1920ern …"></textarea>')
    + _q(12, "Was sollen wir beim nächsten Fall besser machen?", '<textarea name="besser" rows="3" maxlength="1500" placeholder="Alles ist willkommen – auch Kritik."></textarea>')
    + _q(13, "Was soll unbedingt so bleiben?", '<textarea name="bleiben" rows="2" maxlength="1000"></textarea>')
    + '<label class="opt cons"><input type="checkbox" id="fbStand" checked><span>Unseren Spielstand mitschicken (Punkte, Hinweise, Sterne – ohne Namen)</span></label>'
    '<p class="small">Anonym: Wir fragen nicht nach Namen oder E-Mail-Adresse. Eure Antworten gehen über den Dienst Web3Forms per E-Mail an den Autor.</p>'
    '<button type="button" id="fbSend">Bogen abschicken</button><div id="fbMsg" class="msg" hidden></div></div>'
    '<div id="fbDone" hidden class="seal"><span class="sealIcon" aria-hidden="true">✉️</span><div><b>Danke! Euer Bogen ist angekommen.</b>'
    '<span class="small">Wendland legt ihn zu den Akten für den nächsten Fall.</span></div></div>', "alle")

NAV = [("feedback", "Eure Meinung", "2 Minuten · anonym")]

CSS = r"""
.fq{border:0;border-top:1px solid var(--line);margin:0;padding:14px 0 4px;display:flex;flex-direction:column;gap:8px}
.fq legend{font-weight:700;font-size:16px;padding:0 0 6px}
.fn{display:inline-flex;align-items:center;justify-content:center;width:24px;height:24px;border-radius:50%;background:var(--ink,#1b2329);color:#fff;font-size:12px;margin-right:4px}
.opts{display:flex;flex-wrap:wrap;gap:8px}
.opt{display:flex;align-items:center;gap:8px;border:1px solid var(--line);border-radius:20px;padding:7px 12px;background:var(--paper);font-size:15px;cursor:pointer}
.opt input{margin:0;accent-color:var(--stamp)}
.opt:has(input:checked){border-color:var(--stamp);background:#fbeeee}
.opt.cons{border-radius:6px;margin-top:10px}
.fstars{display:flex;gap:6px;flex-direction:row-reverse;justify-content:flex-end}
.fstars input{position:absolute;opacity:0;pointer-events:none}
.fstars span{font-size:40px;line-height:1;color:#cfc8b8;cursor:pointer;transition:color .15s}
.fstars label:hover span,.fstars label:hover~label span,.fstars label:has(input:checked) span,.fstars label:has(input:checked)~label span{color:#c9a24a}
#v-feedback textarea,#v-feedback select{width:100%;box-sizing:border-box;font:inherit;font-size:15px;padding:10px;border:1px solid var(--line);border-radius:6px;background:#fff}
"""


def js():
    return r'''<script>
(function(){
  var $=function(id){return document.getElementById(id)}, KEY=''' + json.dumps(ACCESS_KEY) + r''', URL=''' + json.dumps(ENDPOINT) + r''', BAND=''' + json.dumps(BAND) + r''';
  var SFX=((location.search.match(/[?&]slot=(\w+)/)||[])[1]||""); SFX=SFX?"-"+SFX:"";
  var DKEY="kiefernsee-feedback"+SFX, RKEY="kiefernsee-rolle"+SFX, FKEY="kiefernsee-finale"+SFX;
  var box=$("v-feedback");
  function val(n){ var e=box.querySelector('[name="'+n+'"]:checked')||box.querySelector('select[name="'+n+'"],textarea[name="'+n+'"]'); return e?(e.value||"").trim():"" }
  function vals(n){ return Array.prototype.map.call(box.querySelectorAll('[name="'+n+'"]:checked'),function(e){return e.value}) }
  box.querySelectorAll('[name="problem"]').forEach(function(r){ r.addEventListener("change",function(){ var t=box.querySelector('[name="problem_text"]'); t.hidden=val("problem")!=="ja"; if(!t.hidden) t.focus() }) });
  box.querySelectorAll('[name="note"]').forEach(function(r){ r.addEventListener("change",function(){ $("fbMsg").hidden=true }) });
  function done(){ $("fbForm").hidden=true; $("fbDone").hidden=false }
  try{ if(localStorage.getItem(DKEY)) done() }catch(e){}
  function stand(){
    var g=window.__kgame, out={rolle:"", akte:[], verhoer:"", sterne:""};
    try{ out.rolle=localStorage.getItem(RKEY)||"" }catch(e){}
    if(!g) return out; var s=g.state();
    for(var a=1;a<=3;a++){ var d=s.ded[a]||{c:0,h:0}; out.akte.push("Akt "+a+": "+(s.solved[a]?"gelöst":"offen")+", Fehlversuche "+d.c+", Hinweise/Rätselfehler "+d.h+(s.seal[a]?", versiegelt "+s.seal[a].t:"")) }
    try{ var f=JSON.parse(localStorage.getItem(FKEY)||"null"); if(f) out.verhoer=(f.done?"Geständnis erreicht":"Runde "+(f.round+1)+" von 5")+", Fehler "+f.bad+", Tipps "+Object.keys(f.tips||{}).length }catch(e){}
    var w=document.getElementById("wtOut"); if(w&&!w.hidden){ var m=w.textContent.match(/Schnitt\s*([\d,]+)/); if(m) out.sterne="Punkteschnitt "+m[1] }
    return out }
  function device(){ var u=navigator.userAgent, os=/iPhone|iPad/.test(u)?"iOS":/Android/.test(u)?"Android":/Mac/.test(u)?"Mac":/Windows/.test(u)?"Windows":"anderes";
    var br=/CriOS|Chrome/.test(u)&&!/Edg/.test(u)?"Chrome":/Edg/.test(u)?"Edge":/Firefox|FxiOS/.test(u)?"Firefox":/Safari/.test(u)?"Safari":"anderer";
    return os+" · "+br+" · "+screen.width+"×"+screen.height }
  $("fbSend").addEventListener("click",function(){
    var m=$("fbMsg"), b=this;
    if(!val("note")){ m.hidden=false; m.className="msg bad"; m.textContent="Bitte vergebt mindestens die Sterne bei Frage 1."; box.querySelector(".fstars").scrollIntoView({behavior:"smooth",block:"center"}); return }
    var st=$("fbStand").checked?stand():null, d=new Date(), dat=d.toLocaleDateString("de-DE")+" "+("0"+d.getHours()).slice(-2)+":"+("0"+d.getMinutes()).slice(-2);
    var F={note:val("note")+" von 5", schwer:val("schwer"), gut:vals("gut").join(", "), highlight:val("highlight"), raetsel:val("raetsel"),
      problem:val("problem")+(val("problem_text")?": "+val("problem_text"):""), dauer:val("dauer"), abende:val("abende"), wer:val("wer"), band2:val("band2"), wunsch:val("wunsch"),
      besser:val("besser"), bleiben:val("bleiben")};
    var L=["=== FEEDBACK-BLOCK · Ermittlungsfall Campingplatz · "+BAND+" ===","Datum: "+dat,"Gesamt: "+F.note,"Schwierigkeit: "+(F.schwer||"–"),
      "Gefallen: "+(F.gut||"–"),"Highlight: "+(F.highlight||"–"),"Festgesteckt: "+(F.raetsel||"–"),"Problem: "+(F.problem||"–"),"Spieldauer: "+(F.dauer||"–")+" · "+(F.abende||"–"),
      "Wer: "+(F.wer||"–"),"Weiterer Fall: "+(F.band2||"–"),"Wunschfall: "+(F.wunsch||"–"),"Besser machen: "+(F.besser||"–"),"So bleiben: "+(F.bleiben||"–")];
    if(st){ L.push("Spielstand ("+(st.rolle?"Akte "+st.rolle:"Rolle unbekannt")+"): "+st.akte.join(" | ")+(st.verhoer?" | Verhör: "+st.verhoer:"")+(st.sterne?" | "+st.sterne:"")) }
    L.push("Gerät: "+device(),"=== ENDE ===");
    var body={access_key:KEY, subject:"Feedback Kiefernsee · "+F.note+(F.problem.indexOf("ja")===0?" · PROBLEM gemeldet":""), from_name:"Ermittlerportal Kiefernsee",
      "01 Gesamt":F.note,"02 Schwierigkeit":F.schwer,"03 Gefallen":F.gut,"04 Highlight":F.highlight,"05 Festgesteckt":F.raetsel,"06 Problem":F.problem,
      "07 Dauer":F.dauer+" · "+F.abende,"08 Wer":F.wer,"09 Weiterer Fall":F.band2,"10 Wunschfall":F.wunsch,"11 Besser machen":F.besser,"12 So bleiben":F.bleiben,
      "13 Feedback-Block für Claude":L.join("\n")};
    b.disabled=true; m.hidden=false; m.className="msg"; m.textContent="Wird gesendet …";
    fetch(URL,{method:"POST",headers:{"Content-Type":"application/json","Accept":"application/json"},body:JSON.stringify(body)})
      .then(function(r){return r.json().catch(function(){return {success:r.ok}})})
      .then(function(j){ if(j&&j.success){ try{localStorage.setItem(DKEY,dat)}catch(e){} m.hidden=true; done(); box.scrollIntoView({behavior:"smooth",block:"start"}) }
        else { throw new Error(j&&j.message||"Fehler") } })
      .catch(function(){ b.disabled=false; m.className="msg bad"; m.textContent="Das Senden hat nicht geklappt. Prüft die Internetverbindung und versucht es noch einmal." });
  });
})();
</script>'''
