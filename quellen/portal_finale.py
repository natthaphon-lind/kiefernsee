"""Web-App-Teil für das Finale: neue Akten, Anklage, Verhör mit Aktenetiketten, Wertung mit Sternen und Beförderung."""
import html, json
import finale_data as F
from portal_akt2 import card, rows_table, photo

E = html.escape

S = {}
S["r18"] = card("r18", "R-18 · " + F.HUBERT_HEAD.split(". Sicher")[0], "Hubert und sein Geheimfach",
                f'<p>{E(F.HUBERT_INTRO)}</p>' + photo("hubert_fach.jpg", "Gartenzwerg Hubert mit geöffnetem Geheimfach, rote Mappe und Schlüsselring", "Lichtbild 8: Hubert, Geheimfach geöffnet (Asservate 31, 32)")
                + rows_table(F.HUBERT_FUND), "rot")
S["r19"] = card("r19", "R-19 · Büro der Rezeption, Dienstag, 29.09.", "Zweite Durchsuchung bei Böttcher",
                f'<p class="small mono">{E(F.BUERO_HEAD)}</p>' + rows_table(F.BUERO)
                + photo("klebezettel.jpg", "Gelber Klebezettel auf der Gutachten-Kopie: Fässer!! Erst NACH dem Verkauf melden. Kein Wort an B. – M. B.", "Lichtbild 9: Klebezettel auf Seite 1 der Gutachten-Kopie"), "rot")
S["b18"] = card("b18", "B-18 · Aus der roten Mappe", "Brandners Notizbuch",
                f'<p class="small">{E(F.NOTIZBUCH_HEAD)}</p><div class="paper hand">'
                + "".join(f'<p><b>{E(d)}</b> {E(t)}</p>' for d, t in F.NOTIZBUCH) + "</div>", "blau")
S["b19"] = card("b19", "B-19 · Ausdruck aus der roten Mappe", "E-Mail von Mark Böttcher",
                f'<p class="small">{E(F.MAIL_HEAD)}</p><div class="mail">'
                + "".join(f'<div><b>{E(k)}:</b> {E(v)}</div>' for k, v in F.MAIL) + "<hr>"
                + "".join(f"<p>{E(p)}</p>" for p in F.MAIL_TEXT.split("\n")) + f'</div><p class="pencil">{E(F.MAIL_NOTE)}</p>', "blau")

ank = "".join(f'<div class="q"><label for="an_{k}">{E(q)}</label><select id="an_{k}"><option value="">bitte wählen</option>'
              + "".join(f'<option value="{i}">{i} · {E(o)}</option>' for i, o in enumerate(opts, 1)) + "</select></div>"
              for k, q, opts, _r in F.ANKLAGE)
S["anklage"] = card("anklage", "Finale · Staatsanwaltschaft Seebrück", "Die Anklage",
                    '<p id="ankRole" class="msg" hidden>Die Anklage versiegelt Akte Rot (Spielleitung) – auf deren Handy. Besprecht sie gemeinsam.</p>'
                    f'<form id="ankForm" style="display:flex;flex-direction:column;gap:14px">{ank}'
                    '<button type="submit">Anklage versiegeln</button>'
                    '<div id="ankAsk" class="confirm" hidden><span><b>Sicher?</b> Die Anklage lässt sich danach nicht mehr ändern.</span>'
                    '<button id="ankYes" type="button">Ja, versiegeln</button><button id="ankNo" type="button" class="ghost">Abbrechen</button></div>'
                    '<div id="ankMsg" class="msg" hidden></div></form>'
                    '<div id="ankDone" hidden class="seal"><span class="sealIcon">🔒</span><div><b>Anklage versiegelt</b>'
                    '<span class="small">Jetzt beginnt das Verhör.</span></div></div>'
                    '<button type="button" id="ankGo" data-view="verhoer" hidden>Zum Verhör</button>', "alle")

S["verhoer"] = card("verhoer", "Finale · Vernehmungsraum 2", "Das Verhör",
                    f'<p><i>{E(F.VERHOER_INTRO)}</i></p>'
                    '<div id="vhWait" class="msg" hidden>Versiegelt zuerst die Anklage. <a href="#anklage">Zur Anklage</a></div>'
                    '<div id="vhRun" hidden style="display:flex;flex-direction:column;gap:12px">'
                    '<div class="vhhead"><span class="ava">AW</span><div><b>Angelika Wohlfahrt</b><span class="small" id="vhRound"></span></div></div>'
                    '<div id="vhSay" class="say"></div><button type="button" id="vhPlay" class="ghost">🔊 Angelika anhören</button><div id="vhResp" class="msg" hidden></div>'
                    '<div class="hrow"><button type="button" id="vhScan">📷 Aktenetikett scannen</button><button type="button" id="vhTip" class="ghost">Tipp · −1</button></div>'
                    '<div id="vhBox" hidden class="scanbox"><video id="vhVid" playsinline muted></video><button id="vhStop" type="button" class="ghost">Abbrechen</button></div>'
                    '<form id="vhForm" class="pinrow"><label for="vhIn">… oder Aktenzeichen eintippen (z. B. R-14)</label>'
                    '<input id="vhIn" type="text" autocomplete="off" autocapitalize="characters" maxlength="5" placeholder="R-14">'
                    '<button type="submit">Vorlegen</button></form></div>'
                    '<div id="vhEnd" hidden style="display:flex;flex-direction:column;gap:12px"><h3>Das Geständnis</h3>'
                    + "".join(f'<div class="say conf"><b>{E(h)}</b><p>{E(t)}</p><audio controls preload="none" src="audio/angelika-gestaendnis-{i}.mp3">Euer Browser kann die Aufnahme nicht abspielen.</audio></div>'
                              for i, (h, t) in enumerate(F.GESTAENDNIS, 1))
                    + '<p class="msg ok">Angelika Wohlfahrt hat gestanden. Lest jetzt die Auflösung ab Seite 87 im Buch.</p>'
                      '<button type="button" data-view="wertung">Zur Wertung</button></div>', "alle")

S["wertung"] = card("wertung", "Finale · Urteil und Beförderung", "Die Wertung",
                    '<div id="wtWait" class="msg">Die Wertung öffnet sich nach dem Geständnis – auf dem Handy von Akte Rot.</div>'
                    '<div id="wtOut" hidden style="display:flex;flex-direction:column;gap:12px"></div>'
                    '<div id="wtBlue" hidden style="display:flex;flex-direction:column;gap:10px;align-items:center;text-align:center">'
                    '<h3>Beförderung für Akte Blau</h3><p class="small">Akte Blau scannt diesen Code mit der Kamera-App des eigenen Handys.</p>'
                    '<div id="wtQr" class="qrbox"></div></div>'
                    '<div id="wtMsg" class="msg" hidden></div>'
                    '<button type="button" data-view="epilog" class="ghost">Zum Epilog</button>', "alle")

S["epilog"] = card("epilog", "Finale · Zum Schluss", "Fall abgeschlossen",
                   f'<div class="paper"><p><i>{E(F.EPILOG)}</i></p><p class="small">– J. Wendland, Kriminalpolizei Seebrück</p></div>'
                   f'<p><b>{E(F.LESER_GRUSS)}</b></p>' + "".join(f"<p>{E(t)}</p>" for t in F.LESER_TEXT)
                   + f'<p style="font-family:Georgia,serif;font-style:italic;font-size:20px;margin-top:4px">{E(F.LESER_NAME)}</p>'
                   '<div class="card" style="padding:14px;border-left:4px solid var(--stamp)">'
                   '<span class="lab">Vorschau · Band 2</span><h3>Der nächste Fall</h3>'
                   + "".join(f"<p>{E(t)}</p>" for t in F.BAND2_TEXT)
                   + '<p class="small">Erscheint demnächst. Bis dahin: Ausweis gut aufheben.</p></div>', "alle")

S["lock4"] = card("lock4", "Finale · Die Anklage", "Noch versiegelt",
                  '<p>Das Finale öffnet sich auf diesem Handy, sobald ihr Akt 3 gelöst und euren Verdacht unter „Akt abschließen“ versiegelt habt.</p>'
                  '<button type="button" data-view="akt">Zu „Akt abschließen“</button>', "alle")

ROT_NAV4 = [("r18", "R-18", "Hubert"), ("r19", "R-19", "Büro Böttcher")]
BLAU_NAV4 = [("b18", "B-18", "Brandners Notizbuch"), ("b19", "B-19", "E-Mail Böttcher")]
ALL_NAV4 = [("anklage", "Anklage", "Versiegeln"), ("verhoer", "Verhör", "Angelika gegenüber"), ("wertung", "Wertung", "Sterne und Beförderung"), ("epilog", "Epilog", "Zum Schluss")]
VIEWS4 = [k for k, _a, _b in ROT_NAV4 + BLAU_NAV4 + ALL_NAV4]

CSS = r"""
.sticky{background:#ffe873;color:#1a2a6c;font-family:Georgia,serif;font-style:italic;font-weight:700;padding:16px;transform:rotate(-2deg);box-shadow:0 3px 8px rgba(0,0,0,.2);align-self:flex-start}
.mail{background:#fff;color:#222;border:1px solid #ccc;border-radius:4px;padding:12px;font-size:14px;display:flex;flex-direction:column;gap:4px}
.vhhead{display:flex;gap:12px;align-items:center} .vhhead div{display:flex;flex-direction:column}
.ava{width:52px;height:52px;border-radius:50%;background:#7a5a8c;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:18px;flex:none}
.say{background:var(--paper);border:1px solid var(--line);border-left:4px solid #7a5a8c;border-radius:6px;padding:12px 14px;font-size:16px;line-height:1.5}
.say.conf{border-left-color:var(--stamp)} .say.conf p{margin:6px 0 0}
.stars{font-size:22px;color:#c9a24a;letter-spacing:2px}
.wt td,.wt th{padding:4px 6px;text-align:left;border-bottom:1px solid var(--line)}
"""


def js(suspects, portal):
    return r'''<script>
(function(){
  var $=function(id){return document.getElementById(id)}, G=window.__kgame;
  var SFX=((location.search.match(/[?&]slot=(\w+)/)||[])[1]||""); SFX=SFX?"-"+SFX:"";
  var FKEY="kiefernsee-finale"+SFX, RKEY="kiefernsee-rolle"+SFX, NKEY="kiefernsee-name"+SFX;
  var SUS=''' + json.dumps(suspects, ensure_ascii=False) + r''', ANG=SUS.indexOf("Angelika Wohlfahrt"), PORTAL=''' + json.dumps(portal) + r''';
  var ANK=''' + json.dumps([[k, r] for k, _q, _o, r in F.ANKLAGE]) + r''';
  var VH=''' + json.dumps(F.VERHOER, ensure_ascii=False) + r''', BL=''' + json.dumps(F.BLOCKS, ensure_ascii=False) + r''';
  function load(){try{var s=JSON.parse(localStorage.getItem(FKEY)||"null");if(s&&s.v===1)return s}catch(e){}return {v:1,ank:null,round:0,bad:0,tips:{},done:false,aw:null}}
  var S=load(); function save(){try{localStorage.setItem(FKEY,JSON.stringify(S))}catch(e){}}
  function role(){try{return localStorage.getItem(RKEY)}catch(e){return null}}
  function name(){try{return localStorage.getItem(NKEY)||""}catch(e){return ""}}
  function esc(t){return String(t).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
  function finPts(){ return Math.max(0,10-S.bad-Object.keys(S.tips).length) }

  // ---------- Anklage ----------
  function ankRender(){ var r=role()==="rot"; $("ankRole").hidden=r; $("ankForm").hidden=!r||!!S.ank; $("ankDone").hidden=!S.ank; $("ankGo").hidden=!S.ank }
  $("ankForm").addEventListener("submit",function(e){ e.preventDefault(); var miss=ANK.some(function(a){return !$("an_"+a[0]).value});
    var m=$("ankMsg"); if(miss){ m.hidden=false; m.className="msg bad"; m.textContent="Bitte alle vier Fragen beantworten."; return } m.hidden=true; $("ankAsk").hidden=false });
  $("ankNo").addEventListener("click",function(){ $("ankAsk").hidden=true });
  $("ankYes").addEventListener("click",function(){ S.ank={}; ANK.forEach(function(a){ S.ank[a[0]]=+$("an_"+a[0]).value }); save(); $("ankAsk").hidden=true; ankRender(); vhRender() });

  // ---------- Verhör ----------
  function vhRender(){
    var ok=!!S.ank&&role()==="rot"; $("vhWait").hidden=ok||S.done; $("vhRun").hidden=!ok||S.done; $("vhEnd").hidden=!S.done;
    if(role()!=="rot"&&!S.done){ $("vhWait").hidden=false; $("vhWait").textContent="Das Verhör führt Akte Rot auf dem eigenen Handy. Haltet eure Akten bereit – Akte Rot scannt das Aktenetikett." }
    if(ok&&!S.done){ var r=VH[S.round]; $("vhRound").textContent="Runde "+(S.round+1)+" von "+VH.length+" · Fehler bisher: "+S.bad; $("vhSay").textContent="„"+r[0]+"“"; $("vhTip").disabled=!!S.tips[S.round] }
  }
  var AU=new Audio(); AU.preload="none";
  function say(src){ try{ AU.pause(); AU.src="audio/"+src+".mp3"; var p=AU.play(); if(p&&p.catch) p.catch(function(){}) }catch(e){} }
  $("vhPlay").addEventListener("click",function(){ say("angelika-verhoer-"+(S.round+1)) });
  function resp(ok,t){ var m=$("vhResp"); m.hidden=false; m.className="msg "+(ok?"ok":"bad"); m.textContent=t }
  function present(code){
    code=(code||"").toUpperCase().replace(/[^RB0-9]/g,""); var mm=code.match(/^([RB])(\d{1,2})$/);
    if(!mm){ resp(false,"Das ist kein Aktenzeichen. Beispiel: R-14 oder B-3."); return }
    var c=mm[1]+"-"+(+mm[2]); if(+mm[2]<1||+mm[2]>19){ resp(false,c+" gibt es in diesem Fall nicht."); return }
    var r=VH[S.round];
    if(r[1].indexOf(c)>=0){ resp(true,"Ihr legt "+c+" vor. "+r[2]); S.round++; if(S.round>=VH.length){ S.done=true } save();
      setTimeout(function(){ $("vhResp").hidden=!S.done?true:false; vhRender(); wtRender(); if(S.done) $("vhEnd").scrollIntoView({behavior:"smooth"}); else say("angelika-verhoer-"+(S.round+1)) }, S.done?600:2600);
      if(!S.done) setTimeout(function(){ resp(true,"Ihr legt "+c+" vor. "+r[2]) },0); return }
    S.bad++; save(); say("angelika-abwehr-"+((S.bad-1)%BL.length+1)); resp(false,"Ihr legt "+c+" vor. „"+BL[(S.bad-1)%BL.length]+"“ (−1 Punkt)"); vhRender()
  }
  $("vhForm").addEventListener("submit",function(e){ e.preventDefault(); present($("vhIn").value); $("vhIn").value="" });
  $("vhTip").addEventListener("click",function(){ if(S.tips[S.round]) return; S.tips[S.round]=1; save(); resp(true,"Tipp: "+VH[S.round][3]+" (−1 Punkt)"); vhRender() });
  var st=null, raf=0;
  function stopScan(){ if(raf) cancelAnimationFrame(raf); raf=0; if(st) st.getTracks().forEach(function(t){t.stop()}); st=null; $("vhBox").hidden=true; $("vhScan").hidden=false }
  function loadJsQR(cb){ if(window.jsQR) return cb(); var s=document.createElement("script"); s.src="js/jsQR.js"; s.onload=cb; s.onerror=function(){ resp(false,"Der Scanner lädt nicht. Tippt das Aktenzeichen ein.") }; document.head.appendChild(s) }
  $("vhScan").addEventListener("click",function(){
    if(!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia){ resp(false,"Keine Kamera verfügbar. Tippt das Aktenzeichen ein."); return }
    loadJsQR(function(){ navigator.mediaDevices.getUserMedia({video:{facingMode:"environment"}}).then(function(s){
      st=s; var v=$("vhVid"); v.srcObject=s; v.play(); $("vhBox").hidden=false; $("vhScan").hidden=true;
      var cv=document.createElement("canvas"), cx=cv.getContext("2d",{willReadFrequently:true});
      (function tick(){ if(!st) return; if(v.readyState===v.HAVE_ENOUGH_DATA){ var w=v.videoWidth,h=v.videoHeight,sc=Math.min(1,800/Math.max(w,h)); cv.width=w*sc; cv.height=h*sc; cx.drawImage(v,0,0,cv.width,cv.height);
        var q=jsQR(cx.getImageData(0,0,cv.width,cv.height).data,cv.width,cv.height,{inversionAttempts:"dontInvert"});
        if(q&&q.data){ var m=q.data.match(/^KS:([RB]\d{1,2})$/); if(m){ stopScan(); present(m[1]); return } } }
        raf=requestAnimationFrame(tick) })();
    }).catch(function(){ resp(false,"Kein Zugriff auf die Kamera. Tippt das Aktenzeichen ein.") }) });
  });
  $("vhStop").addEventListener("click",stopScan);
  window.addEventListener("hashchange",function(){ if(st) stopScan() });

  // ---------- Wertung ----------
  function suspStars(get){ for(var a=1;a<=3;a++){ var x=get(a); if(x!=null&&x===ANG) return 4-a } return 0 }
  function wtRender(){
    var out=$("wtOut"), GS=G&&G.state?G.state():null;
    if(!S.done||role()!=="rot"||!GS){ $("wtWait").hidden=false; out.hidden=true; $("wtBlue").hidden=true;
      if(role()==="blau") $("wtWait").textContent="Die Wertung macht Akte Rot. Scannt dort den Beförderungs-Code mit der Kamera-App eures Handys."; return }
    $("wtWait").hidden=true; out.hidden=false;
    var pts=[]; for(var a=1;a<=3;a++){ pts.push(Math.max(0,10-G.dedAct(a)-(GS.blue[a]?GS.blue[a].d:0))) } pts.push(finPts());
    var avg=pts.reduce(function(x,y){return x+y},0)/pts.length;
    var A=S.ank, t={solved:A.taeter===ANK[0][1], how:A.hergang===ANK[1][1], why:A.motiv===ANK[2][1], bonus:A.bonus===ANK[3][1], pts:avg>=7};
    var team=(t.solved?1:0)+(t.how?1:0)+(t.bonus?1:0)+(t.pts?1:0);
    var rS=suspStars(function(a){return GS.seal[a]?GS.seal[a].s:null}), bS=suspStars(function(a){return GS.blue[a]?GS.blue[a].s:null});
    function nm(i){return i==null?"–":esc(SUS[i])}
    var rows=""; for(a=1;a<=3;a++){ rows+="<tr><td>Akt "+a+"</td><td>"+nm(GS.seal[a]?GS.seal[a].s:null)+"</td><td>"+nm(GS.blue[a]?GS.blue[a].s:null)+"</td></tr>" }
    function yes(b){return b?"✓":"✗"}
    var h="<h3>Die Siegel sind offen</h3><div class=scroll><table class='wt'><thead><tr><th></th><th>"+esc(name()||"Akte Rot")+"</th><th>"+esc((GS.blue[3]&&GS.blue[3].n)||"Akte Blau")+"</th></tr></thead><tbody>"+rows+"</tbody></table></div>"
      +"<h3>Eure Anklage</h3><p>"+yes(t.solved)+" Täterin · "+yes(t.how)+" Tathergang · "+yes(t.why)+" Motiv · "+yes(t.bonus)+" Böttchers Betrug</p>"
      +"<p>Punkte: Akt 1 "+pts[0]+" · Akt 2 "+pts[1]+" · Akt 3 "+pts[2]+" · Verhör "+pts[3]+" · Schnitt "+String(Math.round(avg*10)/10).replace(".",",")+" "+yes(t.pts)+"</p>"
      +"<h3>Sterne</h3><p><b>"+esc(name()||"Akte Rot")+":</b> <span class=stars>"+"★".repeat(rS+team)+"</span> ("+rS+" für den Verdacht + "+team+" fürs Team)</p>"
      +"<p><b>"+esc((GS.blue[3]&&GS.blue[3].n)||"Akte Blau")+":</b> <span class=stars>"+"★".repeat(bS+team)+"</span> ("+bS+" für den Verdacht + "+team+" fürs Team)"+(GS.blue[3]?"":" · Achtung: Von Akte Blau fehlen Siegel, die nicht übergeben wurden.")+"</p>";
    if(!S.aw&&window.__career){ S.aw=window.__career.award(rS+team); save() }
    if(S.aw){ h+= S.aw.already?"<p class='msg'>Für diesen Fall habt ihr auf diesem Handy schon Sterne bekommen.</p>":
      "<p class='msg ok'>"+(S.aw.after>S.aw.before?"Befördert! Ihr seid jetzt <b>"+esc(S.aw.title)+"</b>.":"+"+S.aw.stars+(S.aw.stars===1?" Stern":" Sterne")+" auf eurem Ausweis.")+" <a href='#ausweis' data-view='ausweis'>Zum Ausweis</a></p>" }
    out.innerHTML=h;
    try{ var code=window.__kcode.enc(0,Math.min(7,bS+team),42); var q=qrcode(0,"M"); q.addData(PORTAL+"#st="+code); q.make(); $("wtQr").innerHTML=q.createSvgTag({cellSize:6,margin:2,scalable:true}); $("wtBlue").hidden=false }catch(e){}
  }
  function stImport(){ var m=(location.hash||"").match(/^#st=([A-Z0-9]{6})$/i); if(!m||$("app").hidden) return;
    var p=window.__kcode&&window.__kcode.dec(m[1]), w=$("wtMsg"); history.replaceState(null,"",location.pathname+location.search+"#wertung");
    window.dispatchEvent(new HashChangeEvent("hashchange")); w.hidden=false;
    if(!p||p.a!==0||p.d!==42){ w.className="msg bad"; w.textContent="Dieser Code gehört nicht zur Beförderung."; return }
    var r=window.__career?window.__career.award(p.s):null;
    w.className="msg ok"; w.innerHTML=!r?"":r.already?"Für diesen Fall habt ihr auf diesem Handy schon Sterne bekommen.":(r.after>r.before?"Befördert! Ihr seid jetzt <b>"+esc(r.title)+"</b>.":"+"+r.stars+(r.stars===1?" Stern":" Sterne")+" auf eurem Ausweis.")+" <a href='#ausweis' data-view='ausweis'>Zum Ausweis</a>" }
  if(G){ var oh=G.hashImport; G.hashImport=function(){ if(oh) oh(); stImport() } }
  window.addEventListener("hashchange",stImport);
  ankRender(); vhRender(); wtRender(); setTimeout(stImport,0);
  window.addEventListener("hashchange",function(){ ankRender(); vhRender(); wtRender() });
})();
</script>'''
