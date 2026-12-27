const puppeteer = require(process.env.PUPPETEER_MODULE || 'puppeteer');
const assert = require('node:assert/strict');
const path = require('node:path');
const assets = process.env.BROWSER_ASSETS;

(async () => {
  const browser = await puppeteer.launch({executablePath: process.env.CHROMIUM,
    headless: true, args: ['--no-sandbox', '--disable-dev-shm-usage']});
  try {
    const page = await browser.newPage();
    await page.emulateMediaFeatures([{name:'prefers-color-scheme', value:'light'}]);
    await page.setViewport({width: 1100, height: 900});
    await page.goto((process.env.BROWSER_ORIGIN || 'http://localhost:3000') + '/login');
    await page.type('#email','browser@example.org');
    await page.type('#password',process.env.BROWSER_PASSWORD);
    await page.click('form button[type="submit"]');
    async function openStandalone() {
      await page.waitForSelector('#learning-content');
      await page.evaluate(() => location.hash = 'diagnostic');
      await page.waitForSelector('.previous-diagnostics summary', {visible: true});
      await page.click('.previous-diagnostics summary');
      await ready();
    }
    const ready = () => page.waitForSelector('.previous-diagnostics .diagnostic[aria-busy="false"]');
    async function button(text) {
      const btn = await page.waitForFunction(text =>
        [...document.querySelectorAll('.previous-diagnostics button')]
          .find(el => el.textContent.trim() === text && !el.disabled), {}, text);
      await btn.asElement().click();
    }
    const screenshot = async file => (await page.$('.previous-diagnostics .diagnostic')).screenshot({path:path.join(assets,file)});
    await openStandalone();
    await button('Writing');
    const answer = 'I would like to explain the new plan and give my reasons for making this change.';
    for (let n = 1; n <= 5; n++) {
      await page.waitForFunction(n => document.querySelector('.previous-diagnostics .diagnostic-task small')?.textContent.includes(' ' + n + ' ·'), {}, n);
      await ready();
      assert.equal(await page.$eval('.previous-diagnostics .answer-field', el => el.dir), 'ltr');
      await page.type('.previous-diagnostics .diagnostic textarea', answer);
      await page.click('.previous-diagnostics .diagnostic form button');
      if (n === 1) {
        await page.waitForFunction(() => document.querySelector('.previous-diagnostics .diagnostic')?.textContent.includes('Retry processing'));
        await page.reload();
        await openStandalone();
        assert.match(await page.$eval('.previous-diagnostics .diagnostic textarea', e => e.value), /new plan/);
        await screenshot('retry.png');
        await button('Retry processing');
      }
    }
    await page.waitForFunction(() => document.querySelector('.previous-diagnostics .diagnostic progress')?.value === 5);
    await page.reload();
    await openStandalone();
    assert.equal(await page.$eval('.previous-diagnostics .diagnostic progress', p => p.value), 5);
    assert.equal(await page.$$eval('.previous-diagnostics .diagnostic details', elements => elements.length), 5);
    await page.click('.previous-diagnostics .diagnostic details summary');
    await screenshot('writing-result.png');
  } finally { await browser.close(); }
})().catch(err=>{console.error(err);process.exitCode=1;});
