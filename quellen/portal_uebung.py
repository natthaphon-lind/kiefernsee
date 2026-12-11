"""Web-App-Teil für den Übungsfall „Der Fall Gartenzwerg“ (ohne Punkte)."""
import html, json
import extra_data as X
from portal_akt2 import card

E = html.escape

S = {}
S["ueb"] = card("ueb", "Übungsfall · Fund aus dem Internet", "Klassenblog der 5b",
                f'<p class="small mono">{E(X.UE_BLOG_HEAD)}</p>'
                f'<div class="paper"><p>{E(X.UE_BLOG)}</p></div>'
                '<figure class="photo"><a href="bilder/ue_blog.jpg" target="_blank" rel="noopener"><img src="bilder/ue_blog.jpg" '
                f'alt="{E(X.UE_BLOG_FOTO)}" loading="lazy"></a><figcaption>Foto zum Beitrag (antippen zum Vergrößern)</figcaption></figure>'
                '<button type="button" data-view="uebcode">Zum Übungsfall lösen</button>', "alle")
qs = "".join(f'<div class="q"><label for="ue{i}">{E(k)} · {E(q)}</label><select id="ue{i}"><option value="">bitte wählen</option>'
             + "".join(f'<option value="{n}">{n} · {E(o)}</option>' for n, o in enumerate(opts, 1)) + "</select></div>"
             for i, (k, q, opts) in enumerate(X.UE_Q, 1))
S["uebcode"] = card("uebcode", "Übungsfall · Kein Punktabzug", "Der Fall Gartenzwerg",
                    f'<p class="small">Erst im Buch einigen (Seite 10), dann hier dieselben Antworten wählen.</p>'
                    f'<form id="ueForm" style="display:flex;flex-direction:column;gap:14px">{qs}'
                    '<button type="submit">Prüfen</button><div id="ueMsg" class="msg" hidden></div></form>'
                    '<button type="button" data-view="ueb" class="ghost">Den Blog-Beitrag ansehen</button>', "alle")

JS = r'''<script>
(function(){
  var $=function(id){return document.getElementById(id)};
  var R=''' + json.dumps(list(X.UE_RIGHT)) + r''', W=''' + json.dumps(X.UE_WRONG, ensure_ascii=False) + r''', OK=''' + json.dumps(X.UE_RIGHT_MSG, ensure_ascii=False) + r''';
  $("ueForm").addEventListener("submit",function(e){ e.preventDefault(); var m=$("ueMsg"); m.hidden=false;
    var a=[+$("ue1").value,+$("ue2").value];
    if(!a[0]||!a[1]){ m.className="msg bad"; m.textContent="Bitte beide Fragen beantworten."; return }
    if(a[0]!==R[0]){ m.className="msg bad"; m.textContent=W[0]; return }
    if(a[1]!==R[1]){ m.className="msg bad"; m.textContent=W[1]; return }
    m.className="msg ok"; m.textContent=OK });
})();
</script>'''
