// Usage: node render_pdf.js report.html out.pdf [screenshot_dir]
// Needs playwright-core and a Chromium binary (paths via PW_CORE and CHROME env vars).
const fs = require('fs');
const path = require('path');
const { chromium } = require(process.env.PW_CORE || 'playwright-core');

(async () => {
  const [htmlPath, pdfPath, shotDir] = process.argv.slice(2);
  const browser = await chromium.launch({
    executablePath: process.env.CHROME,
    args: ['--no-sandbox', '--disable-gpu', '--font-render-hinting=none'],
  });
  const page = await browser.newPage({ viewport: { width: 794, height: 1123 } });
  await page.setContent(fs.readFileSync(htmlPath, 'utf8'), { waitUntil: 'load', timeout: 120000 });
  await page.waitForFunction(() => window.__done === true, null, { timeout: 120000 });
  const report = await page.evaluate(() => window.__report);
  console.log(JSON.stringify(report));
  if (shotDir) {
    fs.mkdirSync(shotDir, { recursive: true });
    const pages = await page.$$('.page');
    for (let i = 0; i < pages.length; i++) {
      await pages[i].screenshot({ path: path.join(shotDir, `page-${String(i + 1).padStart(2, '0')}.png`) });
    }
  }
  await page.pdf({ path: pdfPath, preferCSSPageSize: true, printBackground: true });
  await browser.close();
})().catch((e) => { console.error(String(e).slice(0, 800)); process.exit(1); });
