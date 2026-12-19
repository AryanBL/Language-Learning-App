const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');
const puppeteer = require(process.env.PUPPETEER_MODULE || 'puppeteer');

const origin = process.env.BROWSER_ORIGIN || 'http://localhost:3000';
const api = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
const writing = '[data-testid="writing-v2"]';
const en = 'I can help at the library on Friday.\n\nCould we meet by the entrance at four?';
const fr = 'Je peux aider à la bibliothèque vendredi.\n\nPourrions-nous nous retrouver devant l’entrée à quatre heures ?';

(async () => {
  const browser = await puppeteer.launch({
    executablePath: process.env.CHROMIUM, headless: true,
    args: ['--no-sandbox', '--disable-dev-shm-usage', '--mute-audio'],
  });
  const page = await browser.newPage();
  await page.emulateMediaFeatures([
    {name: 'prefers-color-scheme', value: 'light'},
    {name: 'prefers-reduced-motion', value: 'reduce'},
  ]);
  let checkpoint = 'login';
  const recent = [];
  page.on('pageerror', error => console.error('Writing page error:', error.message));
  page.on('response', response => {
    if (!response.url().includes('/writing-v2') || response.request().method() === 'OPTIONS') return;
    void response.json().then(body => {
      recent.push({
        request: response.request().method() + ' ' + new URL(response.url()).pathname,
        status: response.status(), state: body.state, error: body.error ?? body.detail,
      });
      if (recent.length > 12) recent.shift();
    }).catch(() => {});
  });
  let heldDraft;
  let holdNextDraft = false;
  await page.setRequestInterception(true);
  page.on('request', request => {
    if (holdNextDraft && request.method() === 'PUT' && request.url().endsWith('/draft')) {
      holdNextDraft = false;
      heldDraft = request;
    } else {
      void request.continue();
    }
  });

  async function button(text, selector = writing) {
    return (await page.waitForFunction((text, selector) =>
      [...document.querySelectorAll(selector + ' button')].find(
        element => element.textContent.trim() === text && !element.disabled && element.getClientRects().length
      ), {}, text, selector)).asElement();
  }
  async function click(text, selector) {
    const control = await button(text, selector);
    await control.focus();
    await page.keyboard.press('Enter');
  }
  async function visible(selector) {
    return page.waitForSelector(writing + ' ' + selector, {visible: true});
  }
  async function textAt(selector, part) {
    await page.waitForFunction((selector, part) =>
      document.querySelector(selector)?.textContent.includes(part), {}, writing + ' ' + selector, part);
  }
  async function capture(file, selector = writing) {
    await page.evaluate(() => document.fonts.ready);
    await (await page.waitForSelector(selector, {visible: true})).screenshot({
      path: path.join(process.env.BROWSER_ASSETS, 'writing-v2-' + file + '.png'),
    });
  }
  async function audit(label) {
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), label + ' overflow');
    if (!process.env.AXE_SCRIPT) return;
    if (!await page.evaluate(() => Boolean(window.axe))) await page.addScriptTag({path: process.env.AXE_SCRIPT});
    const violations = await page.evaluate(async () => (await window.axe.run({
      runOnly: {type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']},
    })).violations.map(({id, nodes}) => ({id, targets: nodes.map(node => node.target)})));
    assert.deepEqual(violations, [], label);
    console.log(label + ' axe WCAG A/AA: no violations');
  }
  async function standalone(fa = false) {
    await page.waitForSelector('#learning-content');
    await page.evaluate(() => location.hash = 'diagnostic');
    await page.waitForSelector('.previous-diagnostics summary', {visible: true});
    if (await page.$eval('.previous-diagnostics', element => !element.open)) {
      await page.click('.previous-diagnostics summary');
    }
    await click(fa ? 'نوشتن' : 'Writing', '.previous-diagnostics');
  }
  async function type(text) {
    await visible('textarea');
    await page.click(writing + ' textarea');
    await page.keyboard.down('Control');
    await page.keyboard.press('a');
    await page.keyboard.up('Control');
    await page.keyboard.sendCharacter(text);
  }
  async function submit(fa = false) {
    await click(fa ? 'ارسال پاسخ' : 'Submit response');
    await click(fa ? 'تأیید ارسال' : 'Confirm submission', writing + ' dialog');
  }
  async function finish(fa = false) {
    await click(fa ? 'پایان ارزیابی نوشتن' : 'Finish writing diagnostic');
    await click(fa ? 'پایان و دیدن نتیجه' : 'Finish and view result', writing + ' dialog');
  }
  async function direction(language, dir) {
    const actual = await page.$eval(writing + ' textarea', element =>
      [element.lang, getComputedStyle(element).direction, getComputedStyle(element.closest('.writing-v2')).direction]);
    assert.deepEqual(actual, [language, 'ltr', dir]);
  }

  try {
    await page.setViewport({width: 1440, height: 900});
    await page.goto(origin + '/login');
    await page.type('#email', 'browser@example.org');
    await page.type('#password', process.env.BROWSER_PASSWORD);
    await page.click('form button[type="submit"]');
    await standalone();
    await (await button('Start writing')).focus();
    await capture('intro-desktop-ltr');
    await audit('Writing introduction desktop LTR');
    await page.keyboard.press('Enter');
    await visible('textarea');
    await direction('en', 'ltr');
    await capture('workspace-desktop-ltr');
    await audit('Writing workspace desktop LTR');
    await page.setViewport({width: 390, height: 844});
    await capture('workspace-mobile-ltr');
    await audit('Writing workspace mobile LTR');
    await page.setViewport({width: 1440, height: 900});
    await page.keyboard.press('Tab');
    assert.equal(await page.evaluate(() => document.activeElement?.tagName), 'SUMMARY');
    await page.keyboard.press('Tab');
    assert.equal(await page.evaluate(() => document.activeElement?.tagName), 'TEXTAREA');
    holdNextDraft = true;
    await page.keyboard.sendCharacter(en);
    await textAt('.writing-count', '16 words');
    await textAt('.writing-save', 'Saving…');
    await capture('saving-desktop-ltr', writing + ' .writing-editor');
    assert.ok(heldDraft);
    const draftUrl = heldDraft.url();
    await heldDraft.continue();
    await textAt('.writing-save', 'Saved');
    await page.reload();
    await standalone();
    await visible('textarea');
    assert.equal(await page.$eval(writing + ' textarea', element => element.value), en);
    const write = await page.evaluate(async url => {
      const response = await fetch(url, {method: 'PUT', credentials: 'include',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({original: 'A cross-device draft.', revision: 1})});
      return response.status;
    }, draftUrl);
    assert.equal(write, 200);
    await type(en + '\nPlease let me know.');
    await textAt('.writing-save', 'A newer draft exists');
    await click('Save my current text');
    await textAt('.writing-save', 'Saved');
    await click('Submit response');
    await visible('dialog[open]');
    await page.keyboard.press('Tab');
    const network = page.waitForResponse(response => response.request().method() === 'POST'
      && response.url().endsWith('/submit'));
    await page.keyboard.press('Enter');
    const response = await network;
    assert.equal(response.status(), 200);
    const submission = await response.json();
    assert.equal(submission.submission.original, en + '\nPlease let me know.');
    await textAt('.writing-review-status', 'Reviewing your writing');
    await capture('evaluation-desktop-ltr');
    const replay = await page.evaluate(async ({url, payload}) => {
      const result = await fetch(url, {method: 'POST', credentials: 'include',
        headers: {'Content-Type': 'application/json'}, body: payload});
      return (await result.json()).submission.id;
    }, {url: response.url(), payload: response.request().postData()});
    assert.equal(replay, submission.submission.id);
    await fs.writeFile(process.env.BROWSER_WRITING_RELEASE, 'continue');
    await button('Retry evaluation');
    await capture('retry-desktop-ltr');
    await audit('Writing evaluation retry');
    await click('Retry evaluation');
    for (let i = 0; i < 2; i++) {
      checkpoint = 'targeted English task ' + (i + 1);
      await click('Open next task');
      await type(en);
      await submit();
    }
    await textAt('.writing-result', 'Provisional writing estimate');
    await capture('supported-report-desktop-ltr');
    await audit('Writing supported report');
    const englishOnly = process.env.BROWSER_WRITING_EN_ONLY === '1';
    if (!englishOnly) {
      checkpoint = 'French writing in Persian';
      await page.select('#interface-language', 'fa');
      await page.waitForSelector('.learner-workspace[dir="rtl"]');
      const french = await page.$eval('#active-profile', element =>
        [...element.options].find(option => option.value !== element.value)?.value);
      assert.ok(french);
      await page.select('#active-profile', french);
      await page.waitForSelector('#learning-content[data-learning-language="fr"]');
      await standalone(true);
      await click('شروع نوشتن');
      await visible('textarea');
      await direction('fr', 'rtl');
      await type(fr);
      await textAt('.writing-save', 'ذخیره شد');
      await capture('workspace-desktop-rtl');
      await audit('Writing workspace desktop RTL');
      await page.setViewport({width: 375, height: 844});
      await page.click('.theme-control');
      await page.waitForSelector('html[data-theme="dark"]');
      await capture('workspace-mobile-rtl');
      await audit('Writing workspace mobile RTL dark');
      await finish(true);
      await textAt('.writing-result', 'نتیجهٔ نوشتن نامشخص بود');
      await capture('inconclusive-report-mobile-rtl');
      await audit('Writing inconclusive report mobile RTL');
      checkpoint = 'English writing in Persian';
      const english = await page.$eval('#active-profile', element =>
        [...element.options].find(option => option.value !== element.value)?.value);
      assert.ok(english);
      await page.select('#active-profile', english);
      await page.waitForSelector('#learning-content[data-learning-language="en"]');
      await standalone(true);
      await click('شروع ارزیابی نوشتن تازه');
      await click('شروع نوشتن');
      await visible('textarea');
      await direction('en', 'rtl');
      await audit('English writing editor inside Persian RTL');
      await page.select('#active-profile', french);
      await page.waitForSelector('#learning-content[data-learning-language="fr"]');
      await page.select('#interface-language', 'en');
      await page.waitForSelector('.learner-workspace[dir="ltr"]');
      await page.setViewport({width: 1440, height: 900});
    }
    console.log('Writing standalone, autosave, conflict, reload, keyboard, retry, and reports passed.');
    checkpoint = 'combined diagnostic';
    await click('Start diagnostic', '#diagnostic');
    await page.waitForSelector('.diagnostic-stepper li:nth-child(2) button', {visible: true});
    await page.click('.diagnostic-stepper li:nth-child(2) button');
    await click('Start writing');
    await visible('textarea');
    await direction(englishOnly ? 'en' : 'fr', 'ltr');
    await click('Skip this task');
    await click('Confirm skip', writing + ' dialog');
    await button('Open next task');
    await finish();
    await page.waitForFunction(() => document.querySelector('.diagnostic-stepper li:nth-child(2)')
      ?.textContent.includes('Completed'));
    const placement = await page.evaluate(async api => {
      const response = await fetch(api + '/api/profiles', {credentials: 'include'});
      const workspace = await response.json();
      const profile = workspace.active_profile_id;
      const rows = await (await fetch(api + '/api/profiles/' + profile + '/diagnostics',
        {credentials: 'include'})).json();
      return (await fetch(api + '/api/diagnostics/' + rows[0].id, {credentials: 'include'})).json();
    }, api);
    assert.equal(placement.result.speaking, 'unassessed');
    assert.deepEqual(placement.attempts.map(step => step.writing_v2), [false, true, false]);
    for (const skill of ['reading', 'listening']) {
      const current = '.skill-step';
      await click('Continue', current);
      for (let ordinal = 1; ordinal <= 5; ordinal++) {
        await page.waitForFunction(ordinal =>
          document.querySelector('.skill-step .diagnostic-task small')?.textContent.includes(' ' + ordinal + ' ·'),
        {}, ordinal);
        if (skill === 'listening') {
          await click('Play recording', current);
          await page.waitForFunction(() => document.querySelector('.skill-step audio')?.currentTime > .18);
        }
        await page.click(current + ' input[value="' + ((ordinal - 1) % 4) + '"]');
        await page.click(current + ' form button');
      }
    }
    await page.waitForFunction(() => document.querySelector('.result-panel h3')?.textContent.includes('Placement withheld'));
    await page.click('.diagnostic-stepper li:nth-child(2) button');
    await textAt('.writing-result', 'Writing result was inconclusive');
    await audit('Completed combined diagnostic with inconclusive writing');
    console.log('Combined Writing V2 completion, withheld placement, and speaking status passed.');
  } catch (error) {
    console.error('Writing journey at', checkpoint, recent);
    await page.screenshot({path: path.join(process.env.BROWSER_ASSETS, 'writing-v2-test-failure.png')}).catch(() => {});
    throw error;
  } finally {
    if (heldDraft && !heldDraft.isInterceptResolutionHandled()) await heldDraft.abort();
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
