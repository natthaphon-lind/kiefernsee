"""Ermittler-Laufbahn für alle Bände der Reihe: Profil, Dienstgrade, Dienstnummer, Dienstausweis.

Das Profil liegt unter dem Schlüssel „ermittler-profil“ – gleiche Adresse (natthaphon-lind.github.io)
für alle Bände, deshalb übernimmt jedes neue Buch den Rang automatisch auf demselben Handy.
"""
import json

# Fälle der Reihe: Bit-Nummer -> Name. Neue Bände hier ergänzen, Bits nie umnummerieren!
CASES = {0: "Kiefernsee"}
CASE_ID = 0

SETUP_HTML = '''<div id="welcomeBack" class="msg ok" hidden></div>
<fieldset class="anrede"><legend>Wie soll euch die Web-App ansprechen?</legend>
<label><input type="radio" name="anrede" value="w"> Kommissarin</label>
<label><input type="radio" name="anrede" value="m"> Kommissar</label></fieldset>
<div class="phset"><div class="phprev" id="phPrev" aria-hidden="true"></div>
<div style="display:flex;flex-direction:column;gap:6px;flex:1"><b style="font-size:14px">Foto für euren Ermittlerausweis (freiwillig)</b>
<label class="btnlike">📷 Selfie machen<input id="phCam" type="file" accept="image/*" capture="user" hidden></label>
<label class="btnlike ghost">🖼 Foto auswählen<input id="phPick" type="file" accept="image/*" hidden></label>
<span class="small">Das Foto bleibt nur auf diesem Handy. Es wird nirgends hochgeladen.</span></div></div>
<details id="dnBox"><summary>Schon einen Ermittlerausweis aus einem anderen Fall? Dienstnummer eingeben</summary>
<p class="small">Die Dienstnummer steht auf eurem Ausweis und hinten im Buch eures letzten Falls.</p>
<input id="dnIn" type="text" autocomplete="off" autocapitalize="characters" placeholder="DN-XXXX-XXXX" maxlength="14">
<div id="dnMsg" class="msg" hidden></div></details>'''

VIEW_HTML = '''<section id="v-ausweis" class="card alle" hidden>
<span class="lab"><span class="tag alle">PERSÖNLICH</span> Eure Laufbahn</span><h2>Mein Ermittlerausweis</h2>
<p>Mit jedem gelösten Fall der Reihe sammelt ihr Sterne und werdet befördert. Die Beförderungen gibt es am Ende des Falls – nach dem Verhör im Finale.</p>
<div id="idCard"></div>
<div style="display:flex;gap:8px;flex-wrap:wrap"><label class="btnlike ghost">📷 Neues Selfie<input id="phCam2" type="file" accept="image/*" capture="user" hidden></label>
<label class="btnlike ghost">🖼 Anderes Foto<input id="phPick2" type="file" accept="image/*" hidden></label>
<button id="phDel" type="button" class="ghost">Foto entfernen</button></div>
<div style="display:flex;gap:8px;flex-wrap:wrap"><button id="idSave" type="button">Ausweis als Bild speichern</button>
<button id="idCopy" type="button" class="ghost">Dienstnummer kopieren</button></div>
<div id="idMsg" class="msg" hidden></div>
<h3>So steigt ihr auf</h3>
<ul class="small" style="margin:0;padding-left:18px;line-height:1.7">
<li>Euer Verdacht stimmt schon nach Akt 1: 3 Sterne · nach Akt 2: 2 Sterne · nach Akt 3: 1 Stern</li>
<li>Richtige Täterin in der Anklage: +1 Stern · richtiger Tathergang: +1 Stern · Bonusfrage gelöst: +1 Stern</li>
<li>Im Schnitt mindestens 7 von 10 Punkten pro Akt (mit Verhör): +1 Stern</li>
<li>Jeder Fall zählt einmal. Neues Handy? Einfach die Dienstnummer eingeben.</li></ul>
<div id="rankList" class="small"></div>
</section>'''

CSS = r"""
.anrede{border:0;padding:0;margin:0;display:flex;gap:18px;flex-wrap:wrap;align-items:center}
.anrede legend{font-weight:600;margin-bottom:6px;font-size:14px}
.anrede label{display:flex;gap:6px;align-items:center;font-size:15px}
details#dnBox summary{cursor:pointer;font-size:14px;color:var(--ink-soft, #445)}
details#dnBox{display:flex;flex-direction:column;gap:8px}
.idc{background:#fbf7ec;color:#2c2c2a;border:1px solid #c9b98f;border-radius:12px;overflow:hidden;max-width:420px}
.idc .h{background:#15233a;color:#f3ead2;padding:9px 14px;font-size:12px;letter-spacing:.12em;font-weight:600;display:flex;justify-content:space-between}
.idc .b{padding:14px;display:grid;grid-template-columns:64px 1fr;gap:12px;font-size:13px;line-height:1.45}
.idc .ph{width:64px;height:80px;border-radius:6px;background:#e8dfc6;border:1px solid #c9b98f;display:flex;align-items:center;justify-content:center;font-size:30px}
.idc .k{font-size:11px;color:#6b6248}
.idc .n{font-size:18px;font-weight:700}
.idc .r{font-weight:700;color:#a83228}
.idc .f{padding:0 14px 10px;font-size:12px;line-height:1.6}
.idc .f div{display:flex;justify-content:space-between;gap:8px}
.idc .sig{font-style:italic;font-family:Georgia,serif;color:#15233a;font-size:14px}
.idc .ft{background:#e8dfc6;color:#6b6248;font-size:11px;text-align:center;padding:5px}
.phset{display:flex;gap:12px;align-items:center}
.phprev{width:72px;height:96px;border-radius:8px;background:#dfe5ea center/cover no-repeat;border:1px solid #b9c3cc;flex:none;display:flex;align-items:center;justify-content:center;font-size:34px;color:#8a98a5}
.phprev:not(.has)::before{content:"👤"}
label.btnlike{display:inline-flex;align-items:center;justify-content:center;gap:6px;font-weight:700;font-size:15px;padding:11px 14px;border-radius:8px;background:var(--ink,#1d2428);color:#fff;cursor:pointer}
label.btnlike.ghost{background:transparent;color:inherit;border:1.5px solid currentColor}
#idCard canvas{width:100%;max-width:520px;height:auto;border-radius:14px;box-shadow:0 6px 22px rgba(0,0,0,.28);display:block}
.rankchip{text-align:left;font-size:14px;padding:8px 12px;background:#fbf7ec;color:#7a2a22;border:1px solid #c9b98f;border-radius:4px;cursor:pointer;font-weight:600}
.rankrow{display:flex;justify-content:space-between;padding:5px 8px;border-bottom:1px solid #d8d2c4}
.rankrow.me{background:#f6e3df;color:#a83228;font-weight:700}
"""


def js(portal):
    return r'''<script>
(function(){
  var SFX=((location.search.match(/[?&]slot=(\w+)/)||[])[1]||""); SFX=SFX?"-"+SFX:"";
  var PKEY="ermittler-profil"+SFX, NKEY="kiefernsee-name"+SFX;
  var CASES=''' + json.dumps({str(k): v for k, v in CASES.items()}, ensure_ascii=False) + r''', CASE_ID=''' + str(CASE_ID) + r''';
  var $=function(id){return document.getElementById(id)};
  var RANKS=[[0,"Kommissaranwärter","Kommissaranwärterin"],[3,"Kriminalkommissar","Kriminalkommissarin"],
    [6,"Kriminaloberkommissar","Kriminaloberkommissarin"],[10,"Kriminalhauptkommissar","Kriminalhauptkommissarin"],
    [15,"Erster Kriminalhauptkommissar","Erste Kriminalhauptkommissarin"],[21,"Kriminalrat","Kriminalrätin"]];
  function load(){try{var p=JSON.parse(localStorage.getItem(PKEY)||"null");if(p&&p.v===1)return p}catch(e){}return null}
  function save(p){try{localStorage.setItem(PKEY,JSON.stringify(p))}catch(e){}}
  function rankIdx(st){var i=0;for(var k=0;k<RANKS.length;k++)if(st>=RANKS[k][0])i=k;return i}
  function title(i,form){var r=RANKS[i];return form==="w"?r[2]:form==="m"?r[1]:r[1]+"/in"}
  function esc(t){return String(t).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}

  // ---------- Dienstnummer: 40 Bit, 8 Zeichen ----------
  var AB="ABCDEFGHJKLMNPQRSTUVWXYZ23456789", M40=(1n<<40n)-1n, MUL=0x9e3779b97n, INV=0xe54e4c9427n, XK=0x5A3C96E1B7n;
  function chk(x){var h=2166136261>>>0;for(var i=0;i<4;i++){h^=Number((x>>BigInt(i*7))&127n);h=Math.imul(h,16777619)>>>0}return BigInt((h^(h>>>14))&0x3FFF)}
  function enc(p){var f=p.form==="w"?1n:p.form==="m"?2n:0n;
    var x=(1n<<24n)|(f<<22n)|(BigInt(Math.min(p.stars,63))<<16n)|BigInt(p.cases&0xFFFF);
    var v=(x<<14n)|chk(x); v=((v*MUL)&M40)^XK; var o="";for(var i=0;i<8;i++){o=AB[Number(v&31n)]+o;v>>=5n}
    return "DN-"+o.slice(0,4)+"-"+o.slice(4)}
  function dec(s){s=(s||"").toUpperCase().replace(/^DN/,"").replace(/[^A-Z0-9]/g,"").replace(/O/g,"0").replace(/I/g,"1");
    if(s.length!==8)return null;var v=0n;for(var i=0;i<8;i++){var k=AB.indexOf(s[i]);if(k<0)return null;v=v*32n+BigInt(k)}
    v=((v^XK)*INV)&M40;var x=v>>14n;if(chk(x)!==(v&0x3FFFn))return null;if((x>>24n)!==1n)return null;
    var f=Number((x>>22n)&3n);return {form:f===1?"w":f===2?"m":"",stars:Number((x>>16n)&63n),cases:Number(x&0xFFFFn)}}
  window.__dn={enc:enc,dec:dec};

  // ---------- Foto (nur lokal) ----------
  var PHKEY="ermittler-foto"+SFX, phImg=null;
  function phLoad(cb){ var d=null; try{d=localStorage.getItem(PHKEY)}catch(e){}
    if(!d){ phImg=null; cb&&cb(); return } var im=new Image(); im.onload=function(){ phImg=im; cb&&cb() }; im.onerror=function(){ phImg=null; cb&&cb() }; im.src=d }
  function phShow(){ var d=null; try{d=localStorage.getItem(PHKEY)}catch(e){} var b=$("phPrev"); if(!b) return;
    b.style.backgroundImage=d?"url("+d+")":""; b.classList.toggle("has",!!d) }
  function phTake(file){ if(!file) return; var r=new FileReader(); r.onload=function(){ var im=new Image(); im.onload=function(){
      var tw=360,th=480,c=document.createElement("canvas"); c.width=tw; c.height=th; var g=c.getContext("2d");
      var s=Math.max(tw/im.width,th/im.height), w=im.width*s, h=im.height*s; g.drawImage(im,(tw-w)/2,(th-h)/2.6,w,h);
      try{ localStorage.setItem(PHKEY,c.toDataURL("image/jpeg",0.82)) }catch(e){}
      phShow(); phLoad(render) }; im.src=r.result }; r.readAsDataURL(file) }
  ["phCam","phPick","phCam2","phPick2"].forEach(function(id){ var el=$(id); if(el) el.addEventListener("change",function(){ phTake(el.files&&el.files[0]); el.value="" }) });
  $("phDel").addEventListener("click",function(){ try{localStorage.removeItem(PHKEY)}catch(e){} phShow(); phLoad(render) });

  // ---------- Einrichtung ----------
  function fill(){
    var p=load(); if(!p) return;
    if(p.name&&!$("pname").value) $("pname").value=p.name;
    document.querySelectorAll('input[name=anrede]').forEach(function(r){r.checked=(r.value===p.form)});
    var w=$("welcomeBack"); w.hidden=false; w.textContent="Willkommen zurück, "+title(rankIdx(p.stars),p.form)+(p.name?" "+p.name:"")+"! Euer Dienstgrad ist gespeichert.";
    $("dnBox").hidden=true;
  }
  function fromSetup(){
    var p=load()||{v:1,name:"",form:"",stars:0,cases:0};
    var dn=($("dnIn").value||"").trim(), m=$("dnMsg");
    if(dn){ var d=dec(dn); if(!d){ m.hidden=false; m.className="msg bad"; m.textContent="Diese Dienstnummer stimmt nicht. Bitte genau abschreiben – sie beginnt mit DN-."; $("dnBox").open=true; return false }
      p.stars=Math.max(p.stars,d.stars); p.cases=p.cases|d.cases; if(d.form) p.form=d.form; m.hidden=true; $("dnIn").value="" }
    var nm=($("pname").value||"").trim().slice(0,20); if(nm) p.name=nm;
    var a=document.querySelector('input[name=anrede]:checked'); if(a) p.form=a.value;
    save(p); try{ if(p.name) localStorage.setItem(NKEY,p.name) }catch(e){}
    return true
  }

  // ---------- Ausweis ----------
  function caseList(c){var o=[];for(var k in CASES){if(c&(1<<+k))o.push(CASES[k])}return o}
  function issued(p){ if(!p.iss){ var d=new Date(); p.iss=("0"+d.getDate()).slice(-2)+"."+("0"+(d.getMonth()+1)).slice(-2)+"."+d.getFullYear(); save(p) } return p.iss }
  function drawCard(p){
    var i=rankIdx(p.stars), cs=caseList(p.cases), W=1012, H=638, c=document.createElement("canvas"); c.width=W; c.height=H; var x=c.getContext("2d");
    function rr(X,Y,w,h,r){x.beginPath();x.moveTo(X+r,Y);x.arcTo(X+w,Y,X+w,Y+h,r);x.arcTo(X+w,Y+h,X,Y+h,r);x.arcTo(X,Y+h,X,Y,r);x.arcTo(X,Y,X+w,Y,r);x.closePath()}
    rr(0,0,W,H,38); x.save(); x.clip();
    // Untergrund
    var g=x.createLinearGradient(0,0,W,H); g.addColorStop(0,"#e9eef0"); g.addColorStop(.45,"#f4efe4"); g.addColorStop(1,"#dde7ea"); x.fillStyle=g; x.fillRect(0,0,W,H);
    // Guillochen
    x.lineWidth=.7;
    for(var k=0;k<46;k++){ x.strokeStyle="rgba(40,90,120,"+(.10+.06*(k%3))+")"; x.beginPath();
      for(var t=0;t<=Math.PI*2+.01;t+=.02){ var r=250+k*7+18*Math.sin(9*t+k*.35)+10*Math.cos(14*t), px=760+r*Math.cos(t), py=330+r*.62*Math.sin(t); t?x.lineTo(px,py):x.moveTo(px,py) } x.stroke() }
    for(var k=0;k<26;k++){ x.strokeStyle="rgba(150,90,60,.12)"; x.beginPath();
      for(var u=0;u<=W;u+=6){ var py=120+k*18+9*Math.sin(u/38+k*.6)+5*Math.sin(u/13); u?x.lineTo(u,py):x.moveTo(u,py) } x.stroke() }
    // Mikroschrift
    x.fillStyle="rgba(30,70,100,.16)"; x.font="9px sans-serif";
    var mt="ERMITTLUNGSFALL · SPIELAUSWEIS · NATTHAPHON LIND · KEIN AMTLICHES DOKUMENT · "; for(var yy=128;yy<H-70;yy+=56){ var s0=""; while(x.measureText(s0).width<W) s0+=mt; x.fillText(s0,(yy*7)%60-60,yy) }
    // Kopfband
    var hb=x.createLinearGradient(0,0,W,0); hb.addColorStop(0,"#0f2b46"); hb.addColorStop(1,"#1d4a6e"); x.fillStyle=hb; x.fillRect(0,0,W,104);
    x.fillStyle="#c9a24a"; x.fillRect(0,104,W,5);
    // eigenes Wappen: Schild mit Kiefer und Lupe (frei erfunden)
    x.save(); x.translate(64,52);
    x.beginPath(); x.moveTo(-30,-36); x.lineTo(30,-36); x.lineTo(30,6); x.quadraticCurveTo(30,30,0,42); x.quadraticCurveTo(-30,30,-30,6); x.closePath();
    x.fillStyle="#c9a24a"; x.fill(); x.lineWidth=3; x.strokeStyle="#f3e2b0"; x.stroke();
    x.fillStyle="#123a2a"; x.beginPath(); x.moveTo(-6,-26); x.lineTo(-20,2); x.lineTo(8,2); x.closePath(); x.fill(); x.fillRect(-9,2,6,10);
    x.strokeStyle="#0f2b46"; x.lineWidth=4; x.beginPath(); x.arc(10,8,11,0,7); x.stroke(); x.beginPath(); x.moveTo(18,16); x.lineTo(26,26); x.lineWidth=5; x.stroke();
    x.restore();
    x.fillStyle="#f3ead2"; x.font="600 17px system-ui,sans-serif"; x.fillText("KRIMINALPOLIZEI SEEBRÜCK  ·  FIKTIVE DIENSTSTELLE",112,40);
    x.fillStyle="#ffffff"; x.font="800 40px system-ui,sans-serif"; x.fillText("ERMITTLERAUSWEIS",112,84);
    x.fillStyle="#c9a24a"; x.font="600 15px system-ui,sans-serif"; var et="INVESTIGATOR CARD"; x.fillText(et,W-36-x.measureText(et).width,84);
    // Foto
    var fx=40,fy=140,fw=250,fh=330;
    x.save(); rr(fx,fy,fw,fh,14); x.clip(); x.fillStyle="#cfd8de"; x.fillRect(fx,fy,fw,fh);
    if(phImg){ x.drawImage(phImg,fx,fy,fw,fh) } else { x.fillStyle="#9fb0bd"; x.beginPath(); x.arc(fx+fw/2,fy+125,62,0,7); x.fill(); x.beginPath(); x.ellipse(fx+fw/2,fy+fh+20,115,130,0,Math.PI,0); x.fill() }
    x.restore(); x.strokeStyle="rgba(15,43,70,.5)"; x.lineWidth=2; rr(fx,fy,fw,fh,14); x.stroke();
    // Geisterbild
    if(phImg){ x.save(); x.globalAlpha=.22; x.filter="grayscale(1)"; rr(828,330,120,160,10); x.clip(); x.drawImage(phImg,828,330,120,160); x.restore(); x.filter="none" }
    // Felder
    var X0=320;
    function fld(de,en,val,y,font,col){ x.fillStyle="#4a5c6a"; x.font="600 15px system-ui,sans-serif"; x.fillText(de+" / "+en,X0,y); x.fillStyle=col||"#13212c"; x.font=font||"700 30px system-ui,sans-serif"; x.fillText(val,X0,y+34) }
    fld("Vorname","Given name",(p.name||"ohne Namen").toUpperCase(),158);
    fld("Dienstgrad","Rank",title(i,p.form),232,"700 27px system-ui,sans-serif","#8f2a22");
    x.fillStyle="#4a5c6a"; x.font="600 15px system-ui,sans-serif"; x.fillText("Sterne / Stars",X0,306);
    var n=Math.min(p.stars,10); for(var k=0;k<10;k++){ x.fillStyle=k<n?"#c9a24a":"rgba(74,92,106,.25)"; x.font="26px system-ui,sans-serif"; x.fillText("★",X0+k*29,340) }
    x.fillStyle="#13212c"; x.font="600 17px system-ui,sans-serif"; x.fillText(p.stars+(p.stars===1?" Stern":" Sterne"),X0+10*29+12,338);
    fld("Dienstnummer","Service No.",enc(p),380,"700 28px ui-monospace,Menlo,Consolas,monospace");
    x.fillStyle="#4a5c6a"; x.font="600 15px system-ui,sans-serif"; x.fillText("Ausgestellt / Issued",X0,458); x.fillText("Gelöste Fälle / Cases",X0+230,458);
    x.fillStyle="#13212c"; x.font="600 20px system-ui,sans-serif"; x.fillText(issued(p),X0,486); x.fillText(cs.length?cs.join(", "):"noch keiner",X0+230,486);
    // Chip
    var cx0=850,cy0=150; var cg=x.createLinearGradient(cx0,cy0,cx0+80,cy0+62); cg.addColorStop(0,"#f1d98c"); cg.addColorStop(.5,"#c9a24a"); cg.addColorStop(1,"#e9cf7e");
    x.fillStyle=cg; rr(cx0,cy0,84,64,10); x.fill(); x.strokeStyle="rgba(110,80,20,.6)"; x.lineWidth=1.5;
    [[cx0,cy0+21,cx0+30,cy0+21],[cx0,cy0+43,cx0+30,cy0+43],[cx0+54,cy0+21,cx0+84,cy0+21],[cx0+54,cy0+43,cx0+84,cy0+43],[cx0+30,cy0,cx0+30,cy0+64],[cx0+54,cy0,cx0+54,cy0+64]].forEach(function(l){x.beginPath();x.moveTo(l[0],l[1]);x.lineTo(l[2],l[3]);x.stroke()});
    // Hologramm
    var hx=880,hy=268; var hg=x.createLinearGradient(hx-55,hy-55,hx+55,hy+55);
    ["rgba(255,120,200,.55)","rgba(120,220,255,.55)","rgba(160,255,160,.5)","rgba(255,230,120,.55)","rgba(190,140,255,.55)"].forEach(function(cc,k,a){hg.addColorStop(k/(a.length-1),cc)});
    x.fillStyle=hg; x.beginPath(); x.arc(hx,hy,52,0,7); x.fill(); x.strokeStyle="rgba(255,255,255,.7)"; x.lineWidth=1;
    for(var k=0;k<8;k++){ x.beginPath(); x.arc(hx,hy,8+k*6,0,7); x.stroke() }
    x.fillStyle="rgba(255,255,255,.85)"; x.font="800 34px system-ui,sans-serif"; x.fillText("★",hx-15,hy+12);
    // Unterschrift
    x.strokeStyle="rgba(15,43,70,.35)"; x.lineWidth=1; x.beginPath(); x.moveTo(40,540); x.lineTo(330,540); x.stroke();
    x.fillStyle="#1b3c8f"; x.font="italic 600 34px 'Segoe Script','Brush Script MT','Snell Roundhand',cursive"; x.fillText("J. Wendland",52,532);
    x.fillStyle="#4a5c6a"; x.font="600 13px system-ui,sans-serif"; x.fillText("Erste Kriminalhauptkommissarin · Kripo Seebrück",40,560);
    // Stempel SPIELAUSWEIS
    x.save(); x.translate(640,560); x.rotate(-.12); x.strokeStyle="rgba(170,40,34,.75)"; x.lineWidth=4; rr(-150,-30,300,56,8); x.stroke();
    x.fillStyle="rgba(170,40,34,.8)"; x.font="900 30px system-ui,sans-serif"; x.textAlign="center"; x.fillText("SPIELAUSWEIS",0,10); x.restore(); x.textAlign="left";
    // Fußzeile
    x.fillStyle="#0f2b46"; x.fillRect(0,H-46,W,46); x.fillStyle="#e4d8b4"; x.font="600 15px ui-monospace,Menlo,Consolas,monospace";
    var ft="SPIELAUSWEIS<<ERMITTLUNGSFALL<<KEIN<AMTLICHES<DOKUMENT<<NATTHAPHON<LIND"; x.fillText(ft,(W-x.measureText(ft).width)/2,H-17);
    x.restore();
    x.strokeStyle="rgba(15,43,70,.35)"; x.lineWidth=2; rr(1,1,W-2,H-2,38); x.stroke();
    return c;
  }
  function render(){
    var p=load()||{v:1,name:"",form:"",stars:0,cases:0}, i=rankIdx(p.stars);
    var box=$("idCard"); box.innerHTML=""; box.appendChild(drawCard(p));
    var h="";for(var k=RANKS.length-1;k>=0;k--){h+='<div class="rankrow'+(k===i?" me":"")+'"><span>'+esc(title(k,p.form))+'</span><span>ab '+RANKS[k][0]+' Sternen</span></div>'}
    $("rankList").innerHTML=h;
    var s=$("rankLine"); if(s) s.textContent=title(i,p.form)+(p.name?" "+p.name:"")+" · "+p.stars+" Sterne · Mein Ausweis";
  }
  function toImage(){ return drawCard(load()||{v:1,name:"",form:"",stars:0,cases:0}) }
  $("idSave").addEventListener("click",function(){
    var c=toImage(), m=$("idMsg");
    c.toBlob(function(b){
      var f=null; try{ f=new File([b],"ermittlerausweis.png",{type:"image/png"}) }catch(e){}
      if(f&&navigator.canShare&&navigator.canShare({files:[f]})){ navigator.share({files:[f],title:"Mein Ermittlerausweis"}).catch(function(){}) ; return }
      var a=document.createElement("a"); a.href=URL.createObjectURL(b); a.download="ermittlerausweis.png"; document.body.appendChild(a); a.click(); a.remove();
      m.hidden=false; m.className="msg ok"; m.textContent="Der Ausweis wurde als Bild gespeichert.";
    },"image/png");
  });
  $("idCopy").addEventListener("click",function(){
    var p=load()||{v:1,name:"",form:"",stars:0,cases:0}, t=enc(p), m=$("idMsg"); m.hidden=false;
    if(navigator.clipboard){ navigator.clipboard.writeText(t).then(function(){ m.className="msg ok"; m.textContent="Kopiert: "+t }).catch(function(){ m.className="msg"; m.textContent="Eure Dienstnummer: "+t }) }
    else { m.className="msg"; m.textContent="Eure Dienstnummer: "+t }
  });

  // ---------- Beförderung am Ende eines Falls (wird ab Akt 3 aufgerufen) ----------
  function award(stars){
    var p=load()||{v:1,name:"",form:"",stars:0,cases:0}, bit=1<<CASE_ID, before=rankIdx(p.stars);
    if(p.cases&bit) return {already:true,before:before,after:before,stars:0};
    p.stars=Math.min(63,p.stars+stars); p.cases|=bit; save(p); render();
    return {already:false,before:before,after:rankIdx(p.stars),stars:stars,title:title(rankIdx(p.stars),p.form),name:p.name};
  }
  window.__career={fromSetup:fromSetup,fill:fill,render:render,award:award,profile:load,title:function(){var p=load();return p?title(rankIdx(p.stars),p.form):title(0,"")}};
  fill(); phShow(); render(); phLoad(render);
})();
</script>'''
