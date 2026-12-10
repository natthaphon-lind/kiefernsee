"""Web-App-Teil für Akt 3: Spurenscanner (Kamera), Kassenjournal, Van-Kamera, Handy-PIN, Prüfen und Hinweise."""
import html, json
import akt3_data as A
import extra_data as X
from portal_akt2 import card, qa, rows_table

E = html.escape

S = {}
# ---------------- ROT ----------------
wrows = "".join(f'<tr><td><b>{E(t)}</b></td><td>{E(k)}</td><td>{E(n)}</td></tr>' for t, k, n in A.WAECHTER)
S["r13"] = card("r13", "R-13 · Sicherheitsdienst Ruppert · Auslesung Montag, 28.09.", "Das Kontrollgerät des Wachmanns",
                f"<p>{E(A.WAECHTER_INTRO)}</p>"
                f'<div class="scroll"><table class="mono"><thead><tr><th>Zeit</th><th>Kontrollpunkt</th><th>Notiz im Gerät</th></tr></thead><tbody>{wrows}</tbody></table></div>'
                f'<p class="small"><i>{E(A.WAECHTER_WEGE)}</i></p><h3>Befragung Sven Ruppert</h3><p class="small mono">{E(A.SVEN_HEAD)}</p>' + qa(A.SVEN), "rot")

S["r14"] = card("r14", "R-14 · Asservat 14 · Kriminaltechnik, Montag, 28.09.", "Der Spurenscanner",
                f"<p>{E(A.BLOCK_INTRO)}</p><p>{E(A.BLOCK_KT)}</p>"
                '<p><b>Haltet das Handy über das Blatt auf Seite 58 im Buch.</b> Das Blatt soll den Rahmen füllen. Viel Licht, kein Schatten.</p>'
                '<div class="hrow"><button type="button" id="scStart">📷 Scanner starten</button>'
                '<label class="btnlike ghost" for="scFile">🖼️ Foto hochladen</label><input id="scFile" type="file" accept="image/*" capture="environment" hidden></div>'
                '<div id="scBox" hidden class="scanwrap"><video id="scVid" playsinline muted></video><canvas id="scCv"></canvas>'
                '<div class="hrow"><button type="button" id="scStop" class="ghost">Scanner aus</button><button type="button" id="scBoost" class="ghost">Kontrast +</button></div></div>'
                '<div id="scMsg" class="msg" hidden></div>'
                '<details id="scHelp"><summary>Der Scanner klappt bei uns gar nicht</summary><p class="small">Dann zeigt euch die Kriminaltechnik die Schrift. Das kostet 1 Punkt.</p>'
                '<button type="button" id="scReveal" class="ghost">Schrift zeigen · −1</button><p id="scText" class="mono zettelrev" hidden>'
                + "<br>".join(E(z) for z in A.BLOCK_HIDDEN) + '</p></details>', "rot")

S["r15"] = card("r15", "R-15 · Durchsuchung Büro Böttcher, Montag, 28.09.", "Kiosk-Kasse in der Rezeption",
                f"<p>{E(A.BON_INTRO)}</p>"
                '<div class="bon mono">' + "".join(f'<div class="{st}">{E(t).replace("?", "<span class=fade>?</span>") or "&nbsp;"}</div>' for t, st in A.BON) + '</div>'
                f'<p class="small">{E(A.BON_NOTE)}</p><h3>Kassenjournal</h3><p>{E(A.KASSE_INTRO)}</p>'
                '<form id="kjForm" class="pinrow"><label for="kjNr">Artikelnummer (4 Ziffern)</label>'
                '<input id="kjNr" type="text" inputmode="numeric" maxlength="4" autocomplete="off" placeholder="_ _ _ _">'
                '<button type="submit">Suchen</button></form><div id="kjMsg" class="msg" hidden></div><div id="kjOut"></div>', "rot")

S["r16"] = card("r16", "R-16 · " + A.ANGELIKA_HEAD.split(". Personalien")[0], "Vernehmung Angelika Wohlfahrt",
                f'<p class="small mono">{E(A.ANGELIKA_HEAD)}</p>' + qa(A.ANGELIKA) + '<p class="sig">A. Wohlfahrt</p>', "rot")

S["r17"] = card("r17", "R-17 · " + A.OBDUKTION_HEAD, "Gutachten der Rechtsmedizin",
                rows_table(A.OBDUKTION)
                + f'<h3>Nachtrag 1 · Der Sack im Container</h3><p class="small mono">{E(X.CONT_HEAD)}</p>' + qa(X.CONT_AUSSAGE) + rows_table(X.CONT_FUND)
                + f'<h3>Nachtrag 2 · Faservergleich</h3><p class="small mono">{E(X.FASER_HEAD)}</p>' + rows_table(X.FASER), "rot")

# ---------------- BLAU ----------------
clips = "".join(f'<button type="button" class="clip" data-clip="{i}"><b class="mono">CAM1 {E(t)}</b><span class="small">Bewegung erkannt</span></button>'
                for i, (t, _d, _k) in enumerate(A.CAM_CLIPS))
S["b13"] = card("b13", "B-13 · Clips der Nacht 25./26.09.", "Novas Van-Kamera",
                f"<p>{E(A.CAM_INTRO)}</p><p><i>{E(A.CAM_NOVA)}</i></p>"
                f'<div class="clips">{clips}</div>'
                '<div class="camwrap"><canvas id="camCv" width="640" height="384" aria-label="Videobild der Van-Kamera"></canvas>'
                '<p id="camCap" class="small">Tippt auf einen Clip.</p></div>'
                '<h3>Echte Uhrzeit eintragen</h3><p>Wann ist die kleine Person mit dem roten Gegenstand <b>wirklich</b> vorbeigelaufen?</p>'
                '<form id="camForm" class="pinrow"><label for="camT">Uhrzeit (z. B. 23:45)</label>'
                '<input id="camT" type="text" inputmode="numeric" maxlength="5" autocomplete="off" placeholder="_ _ : _ _">'
                '<button type="submit">Prüfen</button></form><div id="camMsg" class="msg" hidden></div>'
                f'<div id="camOpen" hidden class="msg ok"><b>Kriminaltechnik:</b> {E(A.CAM_ENHANCED)}</div>', "blau")

dl = "".join(f'<li><b>{E(h)}</b><ul>' + "".join(f"<li>{E(i)}</li>" for i in items) + "</ul></li>" for h, items in A.DURCHSUCHUNG)
S["b14"] = card("b14", "B-14 · Spurensicherung Seebrück", "Durchsuchung zweier Parzellen",
                f'<p class="small">{E(A.DURCHSUCHUNG_HEAD)}</p><ol class="durch">{dl}</ol>', "blau")

S["b15"] = card("b15", "B-15 · Kriminaltechnik Seebrück, Montag, 28.09.", "Das Handy von Angelika Wohlfahrt",
                f"<p>{E(A.HANDY_INTRO)}</p>"
                '<div class="phone lock"><div class="lockclock">00:41</div><div class="small" style="color:#cde">PIN eingeben</div>'
                '<div id="pinDots" class="pindots"></div><div class="keys" id="pinKeys"></div>'
                '<div class="hrow" style="justify-content:center"><button type="button" id="pinDel" class="ghost">⌫</button></div></div>'
                '<div id="pinMsg" class="msg" hidden></div>'
                '<div id="pinOpen" hidden style="display:flex;flex-direction:column;gap:12px"><div class="msg ok">Entsperrt. Die Kriminaltechnik hat gelöschte Daten wiederhergestellt.</div>'
                f'<div class="chat"><div class="day">{E(A.HANDY_DELETED[0])}</div><div class="bub own"><b>Ich</b><span class="t">00:03</span><p>{E(A.HANDY_DELETED[1])}</p></div>'
                f'<div class="day">{E(A.HANDY_DRAFT[0])}</div><div class="bub own"><b>Entwurf</b><span class="t">00:02</span><p>{E(A.HANDY_DRAFT[1])} …</p></div></div>'
                f'<figure class="photo"><a href="bilder/grab_hubert.jpg" target="_blank" rel="noopener"><img src="bilder/grab_hubert.jpg" alt="Grab von Herbert Wohlfahrt, daneben ein Gartenzwerg mit roter Mütze" loading="lazy"></a>'
                f'<figcaption>{E(A.HANDY_PHOTO[0])}<br>{E(A.HANDY_PHOTO[1])}</figcaption></figure></div>', "blau")

arts = "".join(f"<tr><td><b>{E(n)}</b></td><td>{E(t)}</td><td>{E(p)}</td></tr>" for n, t, p in A.ARTIKEL)
S["b16"] = card("b16", "B-16 · Kiosk am Kiefernsee, in der Rezeption", "Preisliste im Kiosk",
                f'<p class="small">{E(A.PREISLISTE_HEAD)}</p><div class="paper hand"><h3 style="text-align:center">Preise · Kiosk</h3>'
                f'<table><thead><tr><th>Art.-Nr.</th><th>Artikel</th><th>Euro</th></tr></thead><tbody>{arts}</tbody></table>'
                f'<p class="pencil">{E(A.PREISLISTE_NOTE)}</p></div>', "blau")

S["b17"] = card("b17", "B-17 · Befragungen am Montag", "Zwei Nachbarinnen",
                f'<h3>Nova Sommer, Stellplatz G2</h3><p class="small mono">{E(A.NOVA2_HEAD)}</p>' + qa(A.NOVA2)
                + f'<h3>Rita Schäfer, Parzelle 3</h3><p class="small mono">{E(A.RITA2_HEAD)}</p>' + qa(A.RITA2)
                + f'<h3>Nachtrag 1 · Rita und die rote Jacke</h3><p class="small mono">{E(X.RITA3_HEAD)}</p>' + qa(X.RITA3)
                + f'<p class="small mono">{E(X.RITA3_CHAT_HEAD)}</p><div class="chat">'
                + "".join(f'<div class="bub{" own" if w == "Siggi" else ""}"><b>{E(w)}</b><span class="t">{E(t)}</span><p>{E(m)}</p></div>' for w, t, m in X.RITA3_CHAT) + '</div>'
                + f'<h3>Nachtrag 2 · Ritas Fitnessarmband</h3><p class="small mono">{E(X.ARMBAND_HEAD)}</p>'
                + rows_table(X.ARMBAND) + f'<p>{E(X.ARMBAND_NOTE)}</p><p class="pencil">{E(X.ARMBAND_RITA)}</p>', "blau")

S["lock3"] = card("lock3", "Akt 3 · Die Wahrheit am Steg", "Noch versiegelt",
                  '<p>Diese Akte gehört zu Akt 3. Sie öffnet sich auf diesem Handy, sobald ihr Akt 2 gelöst und euren Verdacht unter '
                  '„Akt abschließen“ versiegelt habt.</p><button type="button" data-view="akt">Zu „Akt abschließen“</button>', "alle")

ROT_NAV3 = [("r13", "R-13", "Kontrollgerät Wachmann"), ("r14", "R-14", "Spurenscanner 📷"), ("r15", "R-15", "Kiosk-Kasse 🔒"),
            ("r16", "R-16", "Vernehmung Angelika"), ("r17", "R-17", "Rechtsmedizin")]
BLAU_NAV3 = [("b13", "B-13", "Van-Kamera 🔒"), ("b14", "B-14", "Durchsuchungen"), ("b15", "B-15", "Angelikas Handy 🔒"),
             ("b16", "B-16", "Preisliste Kiosk"), ("b17", "B-17", "Nova und Rita")]
ALL_NAV3 = [("code3", "Akt 3 lösen", "Antworten prüfen"), ("hints3", "Hinweise Akt 3", "Hilfe in drei Stufen")]
VIEWS3 = [k for k, _a, _b in ROT_NAV3 + BLAU_NAV3 + ALL_NAV3]

opts = lambda o: "".join(f'<option value="{i}">{i} · {E(t)}</option>' for i, t in enumerate(o, 1))
CODE3 = (f'''<section id="v-code3" class="card alle" hidden>
<span class="lab"><span class="tag alle">FÜR BEIDE</span> Akt 3 · {E(A.TITLE)}</span><h2>Antworten prüfen</h2>
<form id="codeForm3" style="display:flex;flex-direction:column;gap:14px">'''
         + "".join(f'<div class="q"><label for="q3{i}">{E(k)}: {E(q)}</label><select id="q3{i}"><option value="">bitte wählen</option>{opts(o)}</select></div>'
                   for i, (k, q, o) in enumerate(A.Q, 1))
         + '''<button type="submit">Antwort prüfen</button><div id="codeMsg3" class="msg" hidden></div></form>
<div id="codeLock3" class="msg" hidden>Akt 3 ist auf diesem Handy versiegelt. Prüfen und Hinweise sind geschlossen.</div>
<p class="small">Jede falsche Antwort kostet euer Team 2 Punkte.</p></section>
<section id="v-hints3" class="card alle" hidden>
<span class="lab"><span class="tag alle">FÜR BEIDE</span> Akt 3 · Hinweise</span><h2>Hilfe in drei Stufen</h2>
<p class="small">Stufe 1 ist ein kleiner Tipp, Stufe 2 ein großer Tipp, Stufe 3 verrät die Lösung. Jede geöffnete Stufe kostet euer Team einen Punkt. Öffnen beide Handys dieselbe Stufe, zählt sie doppelt.</p>
<div class="hints" id="hintBox3"></div></section>''')

CSS = r"""
.scanwrap{display:flex;flex-direction:column;gap:8px} .scanwrap video{display:none}
#scCv{width:100%;height:auto;background:#000;border-radius:6px}
.btnlike{display:inline-flex;align-items:center;justify-content:center;padding:10px 14px;border:1px solid var(--line);border-radius:6px;cursor:pointer;font-weight:600}
.zettelrev{background:#f2f2ee;color:#222;padding:12px;border-radius:4px;font-weight:700}
.fade{color:transparent;background:rgba(150,140,120,.35);border-radius:2px}
.clips{display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:8px}
.clip{display:flex;flex-direction:column;align-items:flex-start;background:#13201a;color:#9fe3a6;border:1px solid #2c4a35;border-radius:6px;padding:8px}
.clip[aria-pressed=true]{outline:2px solid #9fe3a6}
.clip .small{color:#7fb98a}
.camwrap{display:flex;flex-direction:column;gap:6px} #camCv{width:100%;height:auto;border-radius:6px;background:#0b140e}
ol.durch{display:flex;flex-direction:column;gap:10px;padding-left:18px} ol.durch ul{padding-left:18px;margin:4px 0 0}
.phone.lock{background:#1d3a2b} .lockclock{color:#fff;font-size:40px;font-weight:700;text-align:center;font-family:var(--f-display)}
.pindots{display:flex;gap:12px;justify-content:center;min-height:16px} .pindots i{width:12px;height:12px;border-radius:50%;border:2px solid #fff;display:block}
.pindots i.on{background:#fff}
.phone.lock .keys button{background:transparent;color:#fff;border:1px solid #fff}
.paper.hand{font-family:Georgia,serif;font-style:italic} .paper.hand table{width:100%;border-collapse:collapse} .paper.hand td,.paper.hand th{padding:4px 6px;border-bottom:1px dotted #c9b98a;text-align:left}
.kj td,.kj th{padding:4px 8px}
"""

JS = r'''<script>
(function(){
  var $=function(id){return document.getElementById(id)}, G=window.__kgame;
  var SFX=((location.search.match(/[?&]slot=(\w+)/)||[])[1]||""); SFX=SFX?"-"+SFX:"";
  var PKEY="kiefernsee-raetsel"+SFX;
  function getP(){try{return JSON.parse(localStorage.getItem(PKEY)||"{}")}catch(e){return {}}}
  function setP(k){var p=getP();p[k]=1;try{localStorage.setItem(PKEY,JSON.stringify(p))}catch(e){}}
  function pen(){ if(G) G.penalty(3) }
  function unlockTile(v){ var s=document.querySelector('[data-view="'+v+'"] .small'); if(s) s.textContent=s.textContent.replace("🔒","🔓") }

  // ---------- Spurenscanner (R-14): nur Rot-Kanal, Kontrast strecken ----------
  var cv=$("scCv"), cx=cv.getContext("2d",{willReadFrequently:true}), vid=$("scVid"), stream=null, raf=0, gamma=1.6;
  function filt(src,w,h){
    var sc=Math.min(1,900/Math.max(w,h)); cv.width=Math.round(w*sc); cv.height=Math.round(h*sc);
    cx.filter="blur(1px)"; cx.drawImage(src,0,0,cv.width,cv.height); cx.filter="none";
    var im=cx.getImageData(0,0,cv.width,cv.height), d=im.data, n=d.length/4, hist=new Uint32Array(256);
    for(var i=0;i<n;i++) hist[d[i*4]]++;
    var lo=0,hi=255,acc=0; for(var k=0;k<256;k++){acc+=hist[k]; if(acc>n*0.02){lo=k;break}}
    acc=0; for(k=255;k>=0;k--){acc+=hist[k]; if(acc>n*0.02){hi=k;break}} if(hi-lo<8) hi=lo+8;
    var lut=new Uint8Array(256); for(k=0;k<256;k++){ var t=Math.min(1,Math.max(0,(k-lo)/(hi-lo))); lut[k]=Math.round(255*Math.pow(t,gamma)) }
    for(i=0;i<n;i++){ var v=lut[d[i*4]]; d[i*4]=v; d[i*4+1]=v; d[i*4+2]=v }
    cx.putImageData(im,0,0);
  }
  function msg(id,ok,t){ var m=$(id); m.hidden=false; m.className="msg "+(ok===true?"ok":ok===false?"bad":""); m.textContent=t }
  function stopSc(){ if(raf) cancelAnimationFrame(raf); raf=0; if(stream) stream.getTracks().forEach(function(t){t.stop()}); stream=null }
  $("scStart").addEventListener("click",function(){
    if(!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia){ msg("scMsg",false,"Dieses Handy erlaubt hier keine Kamera. Macht ein Foto und ladet es hoch."); return }
    navigator.mediaDevices.getUserMedia({video:{facingMode:"environment",width:{ideal:1280}}}).then(function(st){
      stream=st; vid.srcObject=st; vid.play(); $("scBox").hidden=false; $("scMsg").hidden=true; setP("scan");
      (function tick(){ if(!stream) return; if(vid.readyState>=2) filt(vid,vid.videoWidth,vid.videoHeight); raf=requestAnimationFrame(tick) })();
    }).catch(function(){ msg("scMsg",false,"Kein Zugriff auf die Kamera. Macht ein Foto und ladet es hoch.") });
  });
  $("scStop").addEventListener("click",function(){ stopSc(); $("scBox").hidden=true });
  window.addEventListener("hashchange",function(){ if(stream){ stopSc(); $("scBox").hidden=true } });
  $("scBoost").addEventListener("click",function(){ gamma=gamma>=2.6?1.2:gamma+0.4; $("scBoost").textContent="Kontrast "+(Math.round(gamma*10)/10) });
  $("scFile").addEventListener("change",function(e){ var f=e.target.files&&e.target.files[0]; if(!f) return; stopSc();
    var img=new Image(); img.onload=function(){ $("scBox").hidden=false; filt(img,img.naturalWidth,img.naturalHeight); setP("scan"); URL.revokeObjectURL(img.src) }; img.src=URL.createObjectURL(f) });
  $("scReveal").addEventListener("click",function(){ if(!getP().screv){ pen(); setP("screv") } $("scText").hidden=false; $("scReveal").disabled=true });
  if(getP().screv){ $("scText").hidden=false; $("scReveal").disabled=true }

  // ---------- Kassenjournal (R-15) ----------
  var J='''+json.dumps(A.JOURNAL, ensure_ascii=False)+r''', ART='''+json.dumps({n: t for n, t, _p in A.ARTIKEL}, ensure_ascii=False)+r''', kjBad=0;
  function kjShow(nr){ var rows=J[nr]||[], h='<p><b>Art. '+nr+' · '+ART[nr]+'</b> · Buchungen Fr 25.09. und Sa 26.09.</p>';
    if(!rows.length) h+='<p class="small">Keine Buchungen in diesen beiden Tagen.</p>';
    else h+='<div class="scroll"><table class="mono kj"><thead><tr><th>Tag</th><th>Zeit</th><th>Menge</th><th>Bediener</th></tr></thead><tbody>'+rows.map(function(r){return "<tr><td>"+r[0]+"</td><td><b>"+r[1]+"</b></td><td>"+r[2]+"</td><td>"+r[3]+"</td></tr>"}).join("")+'</tbody></table></div><p class="small">'''+A.JOURNAL_NOTE+r'''</p>';
    $("kjOut").innerHTML=h }
  $("kjForm").addEventListener("submit",function(e){ e.preventDefault(); var v=($("kjNr").value||"").replace(/\D/g,"");
    if(v.length!==4){ msg("kjMsg",false,"Die Artikelnummer hat 4 Ziffern."); return }
    if(!ART[v]){ kjBad++; var p=kjBad>1; if(p) pen(); msg("kjMsg",false,"Artikel "+v+" ist in der Kasse nicht angelegt."+(p?" (−1 Punkt)":" Der erste Fehlversuch ist frei.")); return }
    $("kjMsg").hidden=true; kjShow(v); if(v==="3102"){ setP("kasse"); unlockTile("r15") } });
  if(getP().kasse){ unlockTile("r15") }

  // ---------- Van-Kamera (B-13): gezeichnete Nachtsicht-Clips ----------
  var CL='''+json.dumps([list(x) for x in A.CAM_CLIPS], ensure_ascii=False)+r''', cc=$("camCv").getContext("2d"), anim=0, cur=-1;
  function noise(){ for(var i=0;i<500;i++){ var g=40+Math.random()*80; cc.fillStyle="rgba("+(g*0.5|0)+","+(g|0)+","+(g*0.6|0)+",0.35)"; cc.fillRect(Math.random()*640,Math.random()*384,2,2) } }
  function scene(){
    var g=cc.createLinearGradient(0,0,0,384); g.addColorStop(0,"#0d1a12"); g.addColorStop(0.45,"#1a3122"); g.addColorStop(1,"#22402b"); cc.fillStyle=g; cc.fillRect(0,0,640,384);
    cc.fillStyle="#2c5638"; cc.fillRect(0,150,640,8);                       // See-Kante
    cc.fillStyle="#132a1c"; cc.fillRect(0,0,640,150);                        // See
    cc.fillStyle="#3a6a46"; cc.beginPath(); cc.moveTo(250,384); cc.lineTo(330,158); cc.lineTo(360,158); cc.lineTo(470,384); cc.fill();   // Weg
    cc.fillStyle="#4d8a5a"; cc.fillRect(325,120,90,8); cc.fillRect(405,120,6,38);   // Steg links oben
    cc.fillStyle="#6fbf7d"; cc.font="bold 13px monospace"; cc.fillText("← Parzellen 1–9",18,250); cc.fillText("Steg →",520,140);
    cc.fillStyle="#365f41"; cc.fillRect(40,170,14,80); cc.fillStyle="rgba(190,255,190,.25)"; cc.beginPath(); cc.arc(47,168,26,0,7); cc.fill();   // Laterne
  }
  function person(x,y,s,opt){ cc.save(); cc.translate(x,y); cc.scale(s,s); cc.fillStyle=opt.col||"#a9e3b1";
    cc.beginPath(); cc.arc(0,-62,9,0,7); cc.fill(); cc.fillRect(-9,-52,18,34); cc.fillRect(-8,-18,6,22); cc.fillRect(2,-18,6,22);
    if(opt.bag){ cc.fillStyle="#c84a3a"; cc.fillRect(-16,-46,12,18) }
    if(opt.lamp){ cc.fillStyle="rgba(230,255,220,.55)"; cc.beginPath(); cc.moveTo(10,-34); cc.lineTo(60,-10); cc.lineTo(60,-50); cc.fill() }
    if(opt.tool){ cc.fillStyle="#8fbf95"; cc.fillRect(10,-30,16,10) }
    cc.restore() }
  function draw(i,t){
    var k=CL[i][2]; scene();
    if(k==="man_in"||k==="man_out"){ var p=k==="man_in"?t:1-t; person(560-p*120,330,1.5,{tool:true}); cc.fillStyle="#244a31"; cc.fillRect(580,200,60,140) }
    if(k==="guard"){ person(300+t*60,340-t*170,1.2-t*0.6,{lamp:true}) }
    if(k==="small_to"){ person(300+t*60,340-t*170,0.95-t*0.5,{lamp:true}) }
    if(k==="small_back"){ var u=1-t; person(330+u*20-t*250,180+t*170,0.5+t*0.55,{bag:true}) }
    if(k==="dog"){ person(310+t*40,330-t*160,1.1-t*0.55,{}); cc.fillStyle="#b7e8bd"; var dx=330+t*70, dy=t<0.7?(320-t*230):(160-(t-0.7)*40-Math.sin((t-0.7)*10)*30); cc.fillRect(dx,dy,22,10);
      if(t>0.85){ cc.strokeStyle="#d9ffe0"; cc.beginPath(); cc.arc(420,140,8+(t-0.85)*90,0,7); cc.stroke() } }
    noise();
    cc.fillStyle="#b6f5bd"; cc.font="bold 16px monospace"; cc.fillText("CAM1  25-09  "+CL[i][0]+":"+("0"+Math.floor(10+t*40)).slice(-2),14,24);
    cc.fillStyle="#e33"; cc.beginPath(); cc.arc(620,18,6,0,7); cc.fill();
  }
  function play(i){ cur=i; if(anim) cancelAnimationFrame(anim); var t0=performance.now();
    document.querySelectorAll(".clip").forEach(function(b){ b.setAttribute("aria-pressed", +b.getAttribute("data-clip")===i?"true":"false") });
    $("camCap").textContent="CAM1 "+CL[i][0]+" · "+CL[i][1];
    (function f(now){ var t=Math.min(1,(now-t0)/3500); draw(i,t); if(t<1) anim=requestAnimationFrame(f) })(t0) }
  document.querySelectorAll(".clip").forEach(function(b){ b.addEventListener("click",function(){ play(+b.getAttribute("data-clip")) }) });
  scene(); noise(); cc.fillStyle="#b6f5bd"; cc.font="bold 16px monospace"; cc.fillText("CAM1  ▶ Clip wählen",14,24);
  var camBad=0;
  function camOpen(){ unlockTile("b13"); $("camOpen").hidden=false; $("camForm").hidden=true; $("camMsg").hidden=true }
  $("camForm").addEventListener("submit",function(e){ e.preventDefault(); var v=($("camT").value||"").replace(/\D/g,"").replace(/^0+/,"");
    if(v==="11"){ setP("cam"); camOpen(); return }
    camBad++; var p=camBad>1; if(p) pen();
    msg("camMsg",false,(v==="2311"?"Das ist die Uhrzeit der Kamera. Stimmt deren Uhr? ":"Das passt nicht. ")+"Sucht einen Clip, dessen echte Uhrzeit ihr aus einer anderen Akte kennt."+(p?" (−1 Punkt)":" Der erste Fehlversuch ist frei.")) });
  if(getP().cam) camOpen();

  // ---------- Handy-PIN (B-15) ----------
  var pin="", PIN="'''+A.HANDY_PIN+r'''", pinBad=0;
  function dots(){ var h=""; for(var i=0;i<6;i++) h+='<i class="'+(i<pin.length?"on":"")+'"></i>'; $("pinDots").innerHTML=h }
  function pinOpen(){ unlockTile("b15"); $("pinOpen").hidden=false; $("pinMsg").hidden=true; document.querySelector(".phone.lock").hidden=true }
  ["1","2","3","4","5","6","7","8","9","","0",""].forEach(function(k){ var b=document.createElement("button"); b.type="button"; b.textContent=k; if(!k){ b.style.visibility="hidden" }
    b.addEventListener("click",function(){ if(pin.length>=6) return; pin+=k; dots();
      if(pin.length===6){ if(pin===PIN){ setP("pin"); pinOpen(); return }
        pinBad++; var p=pinBad>2; if(p) pen();
        msg("pinMsg",false,"Falsche PIN."+(p?" (−1 Punkt)":(pinBad===1?" Noch 2 freie Versuche.":" Noch 1 freier Versuch.")));
        setTimeout(function(){ pin=""; dots() },500) } });
    $("pinKeys").appendChild(b) });
  $("pinDel").addEventListener("click",function(){ pin=pin.slice(0,-1); dots() });
  dots(); if(getP().pin) pinOpen();

  // ---------- Akt 3 prüfen ----------
  var RIGHT='''+json.dumps(list(A.RIGHT))+r''', WRONG='''+json.dumps(A.WRONG, ensure_ascii=False)+r''';
  $("codeForm3").addEventListener("submit",function(e){ e.preventDefault();
    var a=[+$("q31").value,+$("q32").value,+$("q33").value], m=$("codeMsg3"); m.hidden=false;
    if(!a[0]||!a[1]||!a[2]){ m.className="msg bad"; m.textContent="Bitte alle drei Fragen beantworten."; return }
    if(G&&G.sealed(3)){ m.className="msg"; m.textContent="Akt 3 ist schon versiegelt."; return }
    for(var i=0;i<3;i++){ if(a[i]!==RIGHT[i]){ if(G) G.wrong(3); m.className="msg bad"; m.textContent="Hauptkommissarin Wendland schüttelt den Kopf. "+WRONG[i]+" (−2 Punkte)"; return } }
    if(G) G.right(3);
    m.className="msg ok"; m.textContent='''+json.dumps(A.RIGHT_MSG.replace("Lest jetzt die Auflösung von Akt 3 im Buch.", "Lest jetzt die Auflösung von Akt 3 im Buch (Seite 74). Danach versiegelt jeder unter „Akt abschließen“ seinen Hauptverdacht."), ensure_ascii=False)+r''';
  });
  var H='''+json.dumps([list(h) for h in A.HINTS], ensure_ascii=False)+r''', box=$("hintBox3");
  H.forEach(function(h,qi){
    var d=document.createElement("div"); d.className="card"; d.style.padding="14px";
    var t=document.createElement("b"); t.textContent=h[0]; d.appendChild(t);
    var row=document.createElement("div"); row.className="hrow"; d.appendChild(row);
    var out=document.createElement("div"); out.className="hints"; d.appendChild(out);
    [1,2,3].forEach(function(s){
      var b=document.createElement("button"); b.type="button"; b.className="ghost"; b.textContent="Stufe "+s+" · "+["","Kleiner Tipp","Großer Tipp","Lösung"][s]+" · −1";
      var id="A3-"+qi+"-"+s;
      function reveal(){ b.disabled=true; var p=document.createElement("div"); p.className="msg"; p.textContent=["","Kleiner Tipp","Großer Tipp","Lösung"][s]+": "+h[s]; out.appendChild(p) }
      b.addEventListener("click",function(){ if(b.disabled) return; if(G&&!G.openHint(id,3)) return; reveal() });
      if(G&&G.hintOpened(id)){ setTimeout(reveal,0) } else if(G&&G.sealed(3)){ b.disabled=true }
      row.appendChild(b);
    });
    box.appendChild(d);
  });
  if(G) G.refresh();
})();
</script>'''
