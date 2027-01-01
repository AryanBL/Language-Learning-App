const assert = require('node:assert/strict');
const puppeteer = require(process.env.PUPPETEER_MODULE || 'puppeteer');

const origin = process.env.BROWSER_ORIGIN || 'http://localhost:3000';
const panel = '.writing-v3';

(async () => {
  const browser = await puppeteer.launch({
    executablePath: process.env.CHROMIUM,
    headless: true,
    args: ['--no-sandbox', '--disable-dev-shm-usage'],
  });
  const page = await browser.newPage();
  page.on('pageerror', error => console.error('Writing V3 page error:', error.message));

  async function click(text, scope) {
    const control = await page.waitForFunction((wanted, selector) =>
      [...document.querySelectorAll(selector + ' button')].find(
        element => element.textContent.trim() === wanted && !element.disabled && element.getClientRects().length
      ), {}, text, scope);
    await control.asElement().click();
  }

  async function audit() {
    if (!process.env.AXE_SCRIPT) return;
    if (!await page.evaluate(() => Boolean(window.axe))) await page.addScriptTag({path: process.env.AXE_SCRIPT});
    const result = await page.evaluate(async panel => (await window.axe.run(panel, {
      runOnly: {type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']},
    })).violations.map(({id, nodes}) => ({id, targets: nodes.map(node => node.target)})), panel);
    assert.deepEqual(result, []);
  }

  async function openStandalone() {
    await page.waitForSelector('#learning-content');
    await page.evaluate(() => location.hash = 'diagnostic');
    const summary = await page.waitForSelector('.previous-diagnostics summary', {visible: true});
    if (!await page.$eval('.previous-diagnostics', element => element.open)) await summary.click();
  }

  try {
    await page.goto(origin + '/login');
    await page.type('input[type=email]', 'browser@example.org');
    await page.type('input[type=password]', process.env.BROWSER_PASSWORD);
    await page.click('button[type=submit]');
    await openStandalone();
    await click('Start Writing V3', panel);
    await page.waitForSelector(panel + ' textarea', {visible: true});
    assert.equal(await page.$$eval(panel + ' textarea', fields => fields.length), 3);
    await audit();
    const response = 'The route ' + 'adds accessible transport. '.repeat(34) + 'A final insight.';
    for (const field of await page.$$(panel + ' textarea')) {
      await field.focus();
      await page.keyboard.sendCharacter(response);
    }
    await click('Save drafts', panel);
    await page.waitForFunction(panel => document.querySelector(panel)?.textContent.includes('Drafts saved.'), {}, panel);
    await page.reload();
    await openStandalone();
    const history = await page.waitForSelector(panel + ' select option:nth-child(2)');
    const savedAttempt = await history.evaluate(option => option.value);
    await page.select(panel + ' select', savedAttempt);
    await page.waitForSelector(panel + ' textarea', {visible: true});
    assert.deepEqual(await page.$$eval(panel + ' textarea', fields => fields.map(field => field.value)),
      [response, response, response]);
    await click('Submit responses', panel);
    await click('Submit responses', panel + ' dialog');
    await page.waitForFunction(panel => document.querySelector(panel)?.textContent.includes('Writing level B2'), {}, panel);
    await page.waitForFunction(panel => document.querySelector(panel)?.textContent.includes('A final insight.'), {}, panel);
    assert.equal(await page.$$eval(panel + ' textarea', fields => fields.length), 0);
    await page.setViewport({width: 390, height: 844});
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    await audit();
    console.log('Writing V3 draft, parallel evaluation, report and accessibility journey passed.');
  } catch (error) {
    const text = await page.$eval(panel, element => element.innerText).catch(() => '');
    throw new Error(`Writing V3 view: ${text}`, {cause: error});
  } finally {
    await browser.close();
  }
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
