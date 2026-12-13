"""Web-App-Teil für den Übungsfall „Der Fall Gartenzwerg“ (ohne Punkte)."""
import html, json
import extra_data as X
from portal_akt2 import card

E = html.escape

S = {}
S["ueb"] = card("ueb", "Übungsfall · Fund aus dem Internet", "Klassenblog der 5b",
                f'<p class="small mono">{E(X.UE_BLOG_HEAD)}</p>'
                '<form id="ueLock" style="display:flex;flex-direction:column;gap:10px">'
                '<p class="small">Dieser Blog ist gesperrt. Das Passwort steht in der Akte von Rot – fragt nach und tippt es ein.</p>'
                '<input id="uePw" autocomplete="off" autocapitalize="characters" placeholder="Passwort">'
                '<button type="submit">Blog öffnen</button><div id="ueLockMsg" class="msg bad" hidden></div></form>'
                '<div id="ueBlog" hidden>'
                f'<div class="paper"><p>{E(X.UE_BLOG)}</p></div>'
                '<figure class="photo"><a href="bilder/ue_blog.jpg" target="_blank" rel="noopener"><img src="bilder/ue_blog.jpg" '
                f'alt="{E(X.UE_BLOG_FOTO)}" loading="lazy"></a><figcaption>Foto zum Beitrag (antippen zum Vergrößern)</figcaption></figure></div>'
                '<button type="button" data-view="uebcode">Zum Übungsfall lösen</button>', "blau")
S["uebspur"] = card("uebspur", "Übungsfall · Spurensicherung", "Foto Spur A",
                    '<p class="small">Lichtbild Ü-2: Abdruck im Beet vor dem Sockel, Parzelle 12. Tippt auf das Foto und vergrößert es '
                    'mit zwei Fingern. Was ist im Profil der Sohle?</p>'
                    '<figure class="photo"><a href="bilder/ue_sohle.jpg" target="_blank" rel="noopener"><img src="bilder/ue_sohle.jpg" '
                    'alt="Abdruck eines Kinder-Gummistiefels im nassen Beet, daneben ein Maßstab" loading="lazy"></a>'
                    '<figcaption>Spur A, Größe 32 (antippen zum Vergrößern)</figcaption></figure>'
                    '<button type="button" data-view="uebcode">Zum Übungsfall lösen</button>', "rot")
qs = "".join(f'<div class="q"><label for="ue{i}">{E(k)} · {E(q)}</label><select id="ue{i}"><option value="">bitte wählen</option>'
             + "".join(f'<option value="{n}">{n} · {E(o)}</option>' for n, o in enumerate(opts, 1)) + "</select></div>"
             for i, (k, q, opts) in enumerate(X.UE_Q, 1))
S["uebcode"] = card("uebcode", "Übungsfall · Kein Punktabzug", "Der Fall Gartenzwerg",
                    f'<p class="small">Erst im Buch einigen (Seite 10), dann hier dieselben Antworten wählen.</p>'
                    f'<form id="ueForm" style="display:flex;flex-direction:column;gap:14px">{qs}'
                    '<button type="submit">Prüfen</button><div id="ueMsg" class="msg" hidden></div></form>'
                    '<button type="button" data-view="uebspur" class="ghost">Akte Rot: Foto Spur A</button>'
                    '<button type="button" data-view="ueb" class="ghost">Akte Blau: Klassenblog</button>', "alle")

JS = r'''<script>
(function(){
  var $=function(id){return document.getElementById(id)};
  var R=''' + json.dumps(list(X.UE_RIGHT)) + r''', W=''' + json.dumps(X.UE_WRONG, ensure_ascii=False) + r''', OK=''' + json.dumps(X.UE_RIGHT_MSG, ensure_ascii=False) + r''';
  var PWU=''' + json.dumps(X.UE_BLOG_PW) + r''';
  function ueOpen(){ $("ueLock").hidden=true; $("ueBlog").hidden=false }
  try{ if(localStorage.getItem("kiefernsee-ueblog")==="1") ueOpen() }catch(e){}
  $("ueLock").addEventListener("submit",function(e){ e.preventDefault();
    var v=($("uePw").value||"").toUpperCase().replace(/[^A-Z]/g,"");
    if(v===PWU){ try{ localStorage.setItem("kiefernsee-ueblog","1") }catch(e){} ueOpen() }
    else { var m=$("ueLockMsg"); m.hidden=false; m.textContent="Falsches Passwort. Akte Rot hat es – fragt nach!" } });
  $("ueForm").addEventListener("submit",function(e){ e.preventDefault(); var m=$("ueMsg"); m.hidden=false;
    var a=[+$("ue1").value,+$("ue2").value];
    if(!a[0]||!a[1]){ m.className="msg bad"; m.textContent="Bitte beide Fragen beantworten."; return }
    if(a[0]!==R[0]){ m.className="msg bad"; m.textContent=W[0]; return }
    if(a[1]!==R[1]){ m.className="msg bad"; m.textContent=W[1]; return }
    m.className="msg ok"; m.textContent=OK });
})();
</script>'''
