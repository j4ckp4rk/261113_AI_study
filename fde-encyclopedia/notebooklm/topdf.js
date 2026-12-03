const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ colorScheme: 'light' });
  await p.goto('file:///home/user/261113_AI_study/fde-encyclopedia/index.html');
  await p.evaluate(() => { document.querySelectorAll('details').forEach(d => d.open = true);
    const s = document.createElement('style'); s.textContent = '.nav{position:static!important}.chapter{break-inside:auto}figure,table,.callout,.card{break-inside:avoid}'; document.head.appendChild(s); });
  await p.pdf({ path: '/home/user/261113_AI_study/fde-encyclopedia/notebooklm/fde-encyclopedia.pdf', format: 'A4', printBackground: true, margin: { top: '14mm', bottom: '14mm', left: '10mm', right: '10mm' } });
  await b.close();
})();
