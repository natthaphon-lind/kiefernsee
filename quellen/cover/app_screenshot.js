// Screenshot der Web-App für den Handy-Bildschirm auf dem Cover (Akte Blau, B-3 Sprachnachricht).
// Aufruf: node app_screenshot.js <pfad/zu/index.html> <ausgabe.png>
const { chromium } = require('playwright');
(async () => {
  const [html, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 780 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true });
  await p.goto('file://' + require('path').resolve(html));
  await p.fill('#pw', 'TRETBOOT'); await p.click('#loginForm button'); await p.waitForTimeout(400);
  await p.fill('#pname', 'Tom');
  await p.click('#role button.blau'); await p.waitForTimeout(500);
  await p.evaluate(() => {           // nur Kopf, Aktenleiste und die Karte B-3 zeigen
    const app = document.getElementById('app');
    [...app.children].forEach(el => { if (el.id !== 'badge' && el.id !== 'v-b3') el.style.display = 'none'; });
    document.querySelectorAll('section[id^="v-"]').forEach(s => s.hidden = (s.id !== 'v-b3'));
    document.querySelectorAll('footer, .foot').forEach(e => e.style.display = 'none');
    window.scrollTo(0, 0);
  });
  await p.waitForTimeout(300);
  await p.screenshot({ path: out });
  await b.close();
})();
