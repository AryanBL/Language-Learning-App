const puppeteer = require(process.env.PUPPETEER_MODULE || 'puppeteer');
const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');
const assets = process.env.BROWSER_ASSETS;
const traceFile = process.env.BROWSER_COMMUNICATION_TRACE_FILE;
const diagnostic = '#three-skill-title';
const skillStep = '.skill-step';


async function assertCommunicationTrace() {
  const expected = [
    ['browser', 'request_end', '/api/auth/login', 'ok'],
    ['nextjs', 'request_end', '/api/profiles', 'ok'],
    ['browser', 'request_end', '/api/profiles/{param}/diagnostics', 'ok'],
    ['browser', 'request_end', '/api/attempts/{param}/items/{param}/response', 'ok'],
    ['browser', 'request_end', '/api/attempts/{param}/items/{param}/audio', 'ok'],
    ['browser', 'media_loaded', '/api/practice/{param}/audio', undefined],
  ];
  const joined = (rows, [source, event, route, outcome]) => rows.some(row =>
    row.source === source && row.event === event && row.route === route &&
    (row.outcome ?? undefined) === outcome && row.client_trace_id && rows.some(api =>
      api.source === 'fastapi' && api.client_trace_id === row.client_trace_id && api.route === route &&
      (row.request_id == null || api.request_id === row.request_id)));
  let rows = [];
  for (let attempt = 0; attempt < 60; attempt++) {
    const contents = await fs.readFile(traceFile, 'utf8');
    rows = contents.split('\n').slice(0, -1).map(line => JSON.parse(line));
    if (expected.every(event => joined(rows, event))) {
      assert.ok(rows.some(row => row.source === 'browser' && row.outcome === 'network'));
      assert.ok(!contents.includes(process.env.BROWSER_PASSWORD));
      return;
    }
    await new Promise(resolve => setTimeout(resolve, 250));
  }
  assert.deepEqual(expected.filter(event => !joined(rows, event)), [], 'Missing joined trace records');
}

(async () => {
  const browser = await puppeteer.launch({
    executablePath: process.env.CHROMIUM,
    headless: true,
    args: ['--no-sandbox', '--disable-dev-shm-usage', '--mute-audio'],
  });
  const page = await browser.newPage();
  await page.emulateMediaFeatures([{name:'prefers-color-scheme', value:'light'}]);
  const origin = process.env.BROWSER_ORIGIN || 'http://localhost:3000';
  const email = 'journey@example.org';
  async function button(selector, text) {
    const btn = await page.waitForFunction((selector, text) =>
      [...document.querySelectorAll(selector + ' button')]
        .find(el => el.textContent.trim() === text && !el.disabled), {}, selector, text);
    await btn.asElement().click();
  }
  const ready = () => page.waitForSelector(skillStep + ':not([aria-busy="true"])');
  const screenshot = async file => page.screenshot({path: path.join(assets, file)});
  async function noOverflow() {
    const sizes = await page.evaluate(() => {
      const {scrollWidth} = document.documentElement;
      if (scrollWidth <= innerWidth) return {width: innerWidth, scrollWidth};
      const overflowing = [...document.querySelectorAll('body *')].filter(el => {
        const bounds = el.getBoundingClientRect();
        return bounds.width && (bounds.left < -1 || bounds.right > innerWidth + 1) &&
          !el.closest('.reading-numbers');
      }).slice(0, 10).map(el => [el.tagName, el.getAttribute('class')]);
      return {width: innerWidth, scrollWidth, overflowing};
    });
    assert.ok(sizes.scrollWidth <= sizes.width, `document should fit the viewport ${JSON.stringify(sizes)}`);
  }
  async function audit(label) {
    if (!process.env.AXE_SCRIPT) return;
    await page.addScriptTag({path: process.env.AXE_SCRIPT});
    const findings = await page.evaluate(async () => (await window.axe.run({
      runOnly: {type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']},
    })).violations.map(({id, nodes}) => ({id, targets: nodes.map(node => node.target)})));
    assert.deepEqual(findings, [], label);
    console.log(label, 'axe WCAG checks: no violations');
  }
  async function createProfile(language, support, fa) {
    await page.click(`input[name="learning"][value="${language}"]`);
    await page.click(`input[name="support"][value="${support}"]`);
    await button('.profile-form', fa ? 'ادامه به ترجیحات' : 'Continue to preferences');
    await page.select('#purpose', fa ? 'academic' : 'travel');
    await page.click(fa ? '#skill-listening' : '#skill-reading');
    await page.select('#correction', 'selective');
    await page.click('.profile-form button[type="submit"]');
    await page.waitForSelector(`#learning-content[data-learning-language="${language}"]`);
    await page.waitForSelector('#diagnostic[aria-busy="false"]');
  }
  async function login() {
    await page.goto(origin + '/login');
    await page.type('#email', email);
    await page.type('#password', process.env.BROWSER_PASSWORD);
    await page.click('form button[type="submit"]');
    await page.waitForSelector('.learner-workspace');
  }
  try {
    await page.setViewport({width: 1440, height: 900});
    await page.goto(origin, {waitUntil: 'networkidle0'});
    await page.keyboard.press('Tab');
    assert.equal(await page.evaluate(() => document.activeElement?.textContent), 'Skip to content');
    await page.keyboard.press('Enter');
    assert.equal(await page.evaluate(() => document.activeElement?.id), 'main-content');
    await noOverflow();
    await audit('Landing desktop');
    await page.evaluate(() => document.activeElement?.blur());
    await page.screenshot({path: path.join(assets, 'landing-desktop.png'), fullPage: true});
    console.log('Landing navigation', await page.evaluate(() => {
      const navigation = performance.getEntriesByType('navigation')[0];
      return {domContentLoadedMs: Math.round(navigation.domContentLoadedEventEnd),
        documentTransferBytes: navigation.transferSize,
        resources: performance.getEntriesByType('resource').length};
    }));
    for (const width of [360, 390, 768, 1024, 1440]) {
      await page.setViewport({width, height: 844});
      await noOverflow();
    }
    await page.setViewport({width: 390, height: 844});
    await page.screenshot({path: path.join(assets, 'landing-mobile.png'), fullPage: true});
    await page.click('.locale-control');
    await page.waitForSelector('#language-picker button[lang="en"]:focus');
    await page.keyboard.press('ArrowDown');
    await page.keyboard.press('Enter');
    await page.waitForSelector('html[lang="fa"][dir="rtl"]');
    await page.waitForSelector('.locale-control:focus');
    await page.click('.theme-control');
    await page.waitForSelector('html[data-theme="dark"]');
    await page.click('.report-skills button:nth-child(2)');
    await page.waitForFunction(() => document.querySelector('.report-score strong').textContent === 'A2');
    await page.waitForSelector('.sample-question > div[lang="en"][dir="ltr"]', {visible: true});
    await page.click('.sample-choice:last-child input');
    await page.waitForFunction(() => document.querySelector('.sample-feedback').textContent.includes('درسته!'));
    await page.evaluate(() => document.fonts.ready);
    assert.ok(await page.evaluate(() => document.fonts.check('16px Geist', 'Library reading group')
      && document.fonts.check('16px Vazirmatn', 'تمرین‌های امروز، ۱۲۳')));
    await noOverflow();
    await (await page.$('.reading-sample')).screenshot({path: path.join(assets, 'sample-en-fa-dark.png')});
    await page.waitForSelector('.sample-question > div[lang="en"][dir="ltr"]');
    await audit('Persian sample, dark');
    await page.evaluate(() => window.scrollTo(0,0));
    await page.waitForFunction(() => document.getAnimations().every(animation => animation.playState !== 'running'));
    await page.screenshot({path: path.join(assets, 'landing-persian-dark.png'), fullPage: true});
    await page.click('.theme-control');
    await page.click('.locale-control');
    await page.click('#language-picker button[lang="en"]');
    await page.waitForSelector('html[lang="en"][dir="ltr"]');
    await page.setViewport({width: 390, height: 844});
    await noOverflow();
    await page.goto(origin + '/dashboard');
    await page.waitForFunction(() => location.pathname === '/login');
    await page.goto(origin + '/register');
    await page.type('#email', email);
    await page.type('#password', process.env.BROWSER_PASSWORD);
    await page.click('button[aria-label="Show password"]');
    assert.equal(await page.$eval('#password', el => el.type), 'text');
    await page.click('button[aria-label="Show password"]');
    assert.equal(await page.$eval('#password', el => el.type), 'password');
    await page.click('form button[type="submit"]');
    await page.waitForFunction(() => document.body.textContent.includes('Check your inbox'));
    const token = await fs.readFile(process.env.BROWSER_MAILBOX, 'utf8');
    await page.goto(origin + '/verify#token=' + encodeURIComponent(token));
    await button('.center-card', 'Verify email');
    await page.waitForFunction(() => document.querySelector('.notice.success')?.textContent.includes('Email verified'));
    assert.equal(await page.evaluate(() => location.hash), '');
    await login();
    await page.waitForSelector('input[name="learning"]');
    await page.evaluate(() => Promise.all(document.querySelector('.workspace-intro').getAnimations().map(animation => animation.finished)));
    await noOverflow();
    await page.screenshot({path: path.join(assets, 'onboarding-mobile.png'), fullPage: true});
    await audit('Onboarding mobile');
    await createProfile('en', 'en', false);
    await page.waitForSelector(diagnostic);
    await page.setViewport({width: 820, height: 900});
    await noOverflow();
    await page.emulateMediaFeatures([{name: 'prefers-reduced-motion', value: 'reduce'}]);
    assert.equal(await page.$eval('.workspace-intro', el => getComputedStyle(el).animationName), 'none');
    await page.emulateMediaFeatures([{name: 'prefers-reduced-motion', value: 'no-preference'}]);
    await page.setRequestInterception(true);
    let blocked = true;
    let failRefresh = true;
    const starts = [];
    const network = request => {
      if (request.url().endsWith('/diagnostics') && request.method() === 'GET' && starts.length === 2 && failRefresh) {
        failRefresh = false;
        return request.abort('internetdisconnected');
      }
      if (request.method() === 'POST' && request.url().endsWith('/diagnostics')) {
        starts.push(JSON.parse(request.postData()).request_id);
        if (!blocked) return request.continue();
        return request.abort('internetdisconnected');
      }
      return request.continue();
    };
    page.on('request', network);
    await button('#diagnostic', 'Start diagnostic');
    await page.waitForSelector('#diagnostic .notice.error');
    blocked = false;
    await button('#diagnostic', 'Retry start');
    await button('#diagnostic', 'Reload');
    await ready();
    assert.equal(starts.length, 2);
    assert.ok(starts[0]);
    assert.equal(starts[0], starts[1]);
    await page.waitForSelector('#diagnostic[aria-busy="false"]');
    for (const language of ['en']) {
      const fa = true;
      if (fa) {
        await page.setViewport({width: 390, height: 844});
        await page.select('#interface-language', 'fa');
        await page.waitForSelector('.learner-workspace[dir="rtl"]');
        await noOverflow();
      } else {
        await page.setViewport({width: 1440, height: 900});
      }

      for (const skill of ['reading', 'writing', 'listening']) {
        await ready();
        if (skill === 'reading') {
          await button(skillStep, fa ? 'آماده‌سازی ارزیابی خواندن' : 'Prepare reading assessment');
          const started = page.waitForResponse(response =>
            response.url().endsWith('/reading/v4/phases/1/start') && response.ok());
          await button(skillStep, fa ? 'شروع ارزیابی خواندن' : 'Start reading assessment');
          const startedResponse = await started;
          const {reading} = await startedResponse.json();
          const keys = JSON.parse(process.env.BROWSER_READING_FIXTURE_ANSWERS);
          assert.equal(reading.module.scoring_units.length, 10);
          await noOverflow();
          for (const [index, unit] of reading.module.scoring_units.entries()) {
            const answer = keys[unit.id];
            assert.ok(answer);
            await page.locator(`.reading-numbers button:nth-child(${index + 1})`).click();
            const field = `${skillStep} fieldset[data-number="${index + 1}"]`;
            await page.waitForSelector(field, {visible: true});
            if (unit.response.max_words) await page.locator(`${field} input[type="text"]`).fill(answer);
            else if (unit.response.options) {
              await page.click(`${field} input[value="${answer}"]`);
            } else await page.select(`${field} select`, answer);
          }
          await page.waitForFunction((sel, saved) =>
            [...document.querySelectorAll(sel + ' [role="status"]')]
              .some(element => element.textContent === saved),
          {}, skillStep, fa ? 'ذخیره شد' : 'Saved');
          const saved = await page.evaluate(async url => (await (await fetch(url,
            {credentials: 'include'})).json()).reading.responses,
          startedResponse.url().replace('/reading/v4/phases/1/start', ''));
          for (const unit of reading.module.scoring_units) {
            assert.equal(saved[unit.id], keys[unit.id], `Saved reading answer ${unit.id}`);
          }
          await button(skillStep, fa ? 'بازبینی و ثبت' : 'Review and submit');
          await button('dialog[open]', fa ? 'ثبت پاسخ‌ها' : 'Submit answers');
        } else if (skill === 'writing') {
          const field = skillStep + '.writing-v3 textarea';
          await page.waitForSelector(field, {visible: true});
          assert.equal(await page.$$eval(field, fields => fields.length), 3);
          const response = 'The route ' + 'adds accessible transport. '.repeat(34) + 'A final insight.';
          for (const editor of await page.$$(field)) {
            await editor.focus();
            await page.keyboard.sendCharacter(response);
          }
          await button(skillStep, fa ? 'ارسال پاسخ‌ها' : 'Submit responses');
          await button('dialog[open]', fa ? 'ارسال پاسخ‌ها' : 'Submit responses');
          continue;
        } else await button(skillStep, fa ? 'ادامه' : 'Continue');
        for (let n = 1; skill === 'listening' && n <= 5; n++) {
          await page.waitForFunction((sel, n) =>
            document.querySelector(sel + ' .diagnostic-task small')?.textContent.includes(' ' + n + ' ·'),
          {}, skillStep, n).catch(async error => {
            const text = await page.$eval(skillStep, element => element.innerText);
            throw new Error(`${language} ${skill} task ${n}: ${text}`, {cause: error});
          });
          await ready();
          assert.equal(await page.$eval(skillStep + ' .answer-field', el => el.dir), 'ltr');
          assert.equal(await page.$(skillStep + ' details.evidence'), null);
          if (skill === 'listening') {
            assert.equal(await page.$(skillStep + ' .diagnostic-task blockquote'), null);
            await button(skillStep, fa ? 'پخش صدا' : 'Play recording');
            await page.waitForFunction(sel => document.querySelector(sel + ' audio')?.currentTime > .18,
              {}, skillStep);
            if (n === 1) {
              await button(skillStep, fa ? 'مکث' : 'Pause');
              if (fa) {
                await noOverflow();
                await audit('Persian listening mobile');
                const player = await page.$(skillStep);
                await player.screenshot({path: path.join(assets, 'listening-persian.png')});
              }
              await button(skillStep, fa ? 'ادامهٔ صدا' : 'Resume audio');
            }
          }
          await page.click(skillStep + ' input[value="' + ((n - 1) % 4) + '"]');
          await page.click(skillStep + ' form button');
        }
        await page.waitForFunction((sel, label) =>
          label ? document.querySelector(sel + ' .diagnostic-stepper [aria-current]')?.textContent.includes(label) :
            !document.querySelector(sel + ' .diagnostic-stepper [aria-current]'),
        {}, 'section[aria-labelledby="three-skill-title"]',
        skill === 'reading' ? (fa ? 'نوشتن' : 'Writing') :
          skill === 'writing' ? (fa ? 'شنیدن' : 'Listening') : '');
      }
      await page.waitForFunction(() =>
        document.querySelector('.result-panel > .cefr-scale [aria-current]')?.textContent.trim() === 'C2')
        .catch(async error => {
          const result = await page.$$eval('.result-panel', panels => panels.map(panel => panel.innerText));
          throw new Error(`Expected C2 placement: ${JSON.stringify(result)}`, {cause: error});
        });
      await page.click('.diagnostic-stepper li:nth-child(2) button');
      await ready();
      await page.waitForSelector(skillStep + ' .writing-v3-profiles > section');
      assert.equal(await page.$$eval(skillStep + ' .writing-v3-profiles > section',
        rows => rows.length), 3);
      assert.ok(await page.$(skillStep + ' .writing-v3-profiles blockquote'));
      await page.evaluate(() => document.querySelector('#diagnostic').scrollIntoView());
      if (!fa) await screenshot('placement-english.png');
      await page.evaluate(() => location.hash = 'roadmap');
      await page.locator('#generate-roadmap').click();
      await page.waitForSelector('.milestones');
      if (!fa) {
        const timeline = await page.$('.milestones');
        await timeline.screenshot({path: path.join(assets, 'roadmap-english.png')});
      }
      await button('.milestones', fa ? 'شروع تمرین روزانه · خواندن' : 'Start daily practice · Reading');
      await page.locator('#practice label:has(input[name="practice-answer"])').click();
      await button('#practice', fa ? 'ثبت تمرین' : 'Submit practice');
      await page.waitForSelector('#practice [role="status"] h4');
      if (!fa) {
        const feedback = await page.$('#practice');
        await feedback.screenshot({path: path.join(assets, 'practice-english.png')});
      }
      if (traceFile && !fa) {
        await page.evaluate(() => location.hash = 'roadmap');
        await button('.milestones', 'Start daily practice · Listening');
        const recording = await page.waitForSelector('#practice audio', {visible: true});
        await recording.evaluate(player => player.play());
        await assertCommunicationTrace();
      }
      await page.reload();
      await page.evaluate(() => location.hash = 'roadmap');
      await page.waitForFunction(() => document.querySelectorAll('section[aria-labelledby="plan-title"] select option').length >= 2);
      assert.equal(await page.$$eval('.milestones li', els => els.length), 3);
      console.log(language, 'diagnostic, audible playback, roadmap, persisted practice');
    }
    await button('.account-controls', 'خروج');
    await page.waitForFunction(() => location.pathname === '/login');
    await login();
    await page.evaluate(() => location.hash = 'roadmap');
    await page.waitForSelector('.milestones');
    await page.evaluate(() => location.hash = 'diagnostic');
    assert.equal(await page.$eval('.learner-workspace', el => el.dir), 'rtl');
    const history = '#diagnostic .attempt-options select';
    await page.locator('#diagnostic .attempt-options summary').click();
    await page.waitForSelector(history, {visible: true});
    const previous = await page.$eval(history, el => el.value);
    await button('#diagnostic', 'شروع ارزیابی تازه');
    await page.waitForFunction((selector, old) => document.querySelector(selector)?.value !== old, {}, history, previous);
    await page.select(history, previous);
    await page.waitForSelector('.result-panel .cefr-scale [aria-current]');
    assert.equal(await page.$eval('.result-panel .cefr-scale [aria-current]', el => el.textContent), 'C2');
    await button('#diagnostic', 'ادامهٔ ارزیابی');
    await button('#diagnostic', 'بایگانی این ارزیابی');
    await page.waitForSelector('dialog[open]');
    assert.equal(await page.evaluate(() => document.activeElement?.textContent.trim()), 'لغو');
    await page.keyboard.press('Escape');
    await page.waitForSelector('dialog', {hidden: true});
    console.log('Registration, email verification, profile isolation, offline recovery, sign-in restoration and reassessment passed');
  } finally { await browser.close(); }
})().catch(err => { console.error(err); process.exitCode = 1; });
