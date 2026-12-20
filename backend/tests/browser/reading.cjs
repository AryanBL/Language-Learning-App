const assert = require('node:assert/strict');
const puppeteer = require(process.env.PUPPETEER_MODULE || 'puppeteer');

const origin = process.env.BROWSER_ORIGIN || 'http://localhost:3000';
const diagnostic = '.previous-diagnostics';
const stageView = diagnostic + ' .reading-module';

(async () => {
  const browser = await puppeteer.launch({
    executablePath: process.env.CHROMIUM,
    headless: true,
    args: ['--no-sandbox', '--disable-dev-shm-usage'],
  });
  const page = await browser.newPage();
  const violations = [];
  let failedRequest = false;
  let abortSubmit = true;
  await page.setRequestInterception(true);
  page.on('request', request => {
    if (abortSubmit && request.method() === 'POST' && /\/reading\/stages\/1\/submit$/.test(request.url())) {
      abortSubmit = false;
      failedRequest = true;
      return request.abort('internetdisconnected');
    }
    return request.continue();
  });
  page.on('response', async response => {
    if (!/\/api\/attempts\//.test(response.url()) || !response.ok()) return;
    if (response.request().method() === 'OPTIONS') return;
    const body = await response.json();
    if (!body.reading) return;
    const forbidden = /"(?:answer|correct_answer|frozen_keys|private_answers|blind_review|anchors|justification|generation|provenance)"\s*:/;
    if (forbidden.test(JSON.stringify(body))) violations.push(response.url());
  });

  async function button(selector, text, startsWith = false) {
    const found = await page.waitForFunction((root, label, startsWith) =>
      [...document.querySelectorAll(root + ' button')].find(button => !button.disabled &&
        (startsWith ? button.textContent.trim().startsWith(label) : button.textContent.trim() === label)),
      {}, selector, text, startsWith);
    return found.asElement();
  }

  async function press(selector, label) {
    await (await button(selector, label)).click();
  }

  // The dashboard streams inside a hidden Suspense slot that React reveals only
  // around the load event, so wait until the summary is actually rendered.
  // page.click() performs a single query with no visibility check of its own.
  async function openDiagnostics() {
    await page.evaluate(()=>location.hash="diagnostic");
    const summary = await page.waitForSelector(diagnostic + ' summary', {visible: true});
    await summary.click();
  }

  async function finishStage() {
    await press(stageView, 'Review and submit stage');
    await press('dialog[open]', 'Skip unanswered and submit');
  }

  try {
    await page.setViewport({width: 1100, height: 900});
    await page.goto(origin + '/login');
    await page.type('#email', 'browser@example.org');
    await page.type('#password', process.env.BROWSER_PASSWORD);
    await page.click('form button[type="submit"]');
    await page.waitForSelector('#active-profile');
    const french = await page.$eval('#active-profile', select =>
      [...select.options].find(option => option.textContent.includes('French')).value);
    await page.select('#active-profile', french);
    await page.waitForSelector('#learning-content[data-learning-language="fr"]');
    await openDiagnostics();
    await press(diagnostic, 'Reading');
    await press(stageView, 'Open reading stage');
    await page.waitForSelector(stageView + ' article[lang="fr"]');
    await page.waitForFunction(selector =>
      document.querySelectorAll(selector + ' fieldset').length === 4, {}, stageView);
    const first = await page.$eval(stageView + ' article', node => node.textContent);
    const second = await button(stageView, 'Passage 2', true);
    await second.focus();
    await page.keyboard.press('Enter');
    const select = stageView + ' fieldset select';
    await page.waitForSelector(select);
    await page.waitForFunction(selector =>
      document.activeElement === document.querySelector(selector + ' article h3'), {}, stageView);
    await page.keyboard.press('Tab');
    assert.equal(await page.$eval(select, node => node === document.activeElement), true);
    await page.keyboard.press('ArrowDown');
    await page.keyboard.press('Tab');
    const matched = await page.$eval(select, node => node.value);
    assert.ok(matched, 'keyboard selects a heading');
    if (process.env.AXE_SCRIPT) {
      await page.addScriptTag({path: process.env.AXE_SCRIPT});
      const issues = await page.evaluate(async () => (await window.axe.run({
        runOnly: {type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']},
      })).violations.map(({id, nodes}) => ({id, targets: nodes.map(node => node.target)})));
      assert.deepEqual(issues, []);
    }
    await (await button(stageView, 'Passage 1', true)).click();
    assert.equal(await page.$eval(stageView + ' article', node => node.textContent), first);
    await page.reload();
    await page.waitForSelector('#learning-content[data-learning-language="fr"]');
    await openDiagnostics();
    await page.waitForSelector(stageView + ' article');
    assert.equal(await page.$eval(stageView + ' article', node => node.textContent), first);
    await (await button(stageView, 'Passage 2', true)).click();
    assert.equal(await page.$eval(select, node => node.value), matched);
    await finishStage();
    await page.waitForFunction(selector => document.querySelector(selector)?.textContent.includes(
      'Check your connection'), {}, stageView);
    assert.ok(failedRequest);
    assert.equal(await page.$eval(select, node => node.value), matched);
    await finishStage();
    for (const stage of [2, 3, 4]) {
      await page.waitForFunction((selector, value) =>
        document.querySelector(selector + ' h3')?.textContent.includes('stage ' + value),
      {}, stageView, stage);
      await press(stageView, 'Open reading stage');
      await page.waitForSelector(stageView + ' article');
      assert.equal(await page.$(diagnostic + ' .placement-panel'), null);
      await finishStage();
    }
    await page.waitForFunction(selector => document.querySelector(selector)?.textContent.includes(
      'Provisional reading estimate'), {}, diagnostic + ' .placement-panel h3');
    assert.match(await page.$eval(diagnostic + ' .placement-panel h3', node => node.textContent),
      /Inconclusive/);
    assert.deepEqual(violations, []);
    console.log('Reading modules, keyboard headings, axe, resume, network retry and provisional report passed');
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
