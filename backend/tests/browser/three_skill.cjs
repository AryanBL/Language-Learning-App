const puppeteer = require(process.env.PUPPETEER_MODULE || 'puppeteer');
const assert = require('node:assert/strict');
const path = require('node:path');
const assets = process.env.BROWSER_ASSETS || path.resolve(__dirname, '../../../docs/sprint01-s146/assets');
const diagnostic = '#three-skill-title';
const skillStep = '.skill-step';
const answers = {
  en: 'I would like to explain the new plan and give my reasons for making this change.',
  fr: 'Je voudrais expliquer ce nouveau projet et donner les raisons de ce changement.',
};

(async () => {
  const browser = await puppeteer.launch({
    executablePath: process.env.CHROMIUM,
    headless: true,
    args: ['--no-sandbox', '--disable-dev-shm-usage', '--mute-audio'],
  });
  const page = await browser.newPage();
  const origin = process.env.BROWSER_ORIGIN || 'http://localhost:3000';
  async function button(selector, text) {
    const btn = await page.waitForFunction((selector, text) =>
      [...document.querySelectorAll(selector + ' button')]
        .find(el => el.textContent.trim() === text && !el.disabled), {}, selector, text);
    await btn.asElement().click();
  }
  const ready = () => page.waitForSelector(skillStep + '[aria-busy="false"]');
  const screenshot = async file => page.screenshot({path: path.join(assets, file)});
  try {
    await page.setViewport({width: 1100, height: 900});
    await page.goto(origin + '/login');
    await page.type('#email', 'browser@example.org');
    await page.type('#password', process.env.BROWSER_PASSWORD);
    await page.click('form button');
    await page.waitForSelector(diagnostic);
    await page.select('#interface-language', 'en');
    await page.waitForSelector('.learner-workspace[dir="ltr"]');
    const english = await page.$eval('#active-profile', s =>
      [...s.options].find(o => o.textContent.includes('English')).value);
    await page.select('#active-profile', english);
    await page.waitForFunction(() => document.querySelector('.profile-sample p')?.lang === 'en');
    for (const language of ['en', 'fr']) {
      const fa = language === 'fr';
      if (fa) {
        const profile = await page.$eval('#active-profile', s =>
          [...s.options].find(o => o.textContent.includes('French')).value);
        await page.select('#active-profile', profile);
        await page.waitForFunction(() => document.querySelector('.profile-sample p')?.lang === 'fr');
        await page.select('#interface-language', 'fa');
        await page.waitForSelector('.learner-workspace[dir="rtl"]');
      }
      await button('section[aria-labelledby="three-skill-title"]', fa ? 'شروع ارزیابی' : 'Start diagnostic');
      for (const skill of ['reading', 'writing', 'listening']) {
        await ready();
        await button(skillStep, fa ? 'ادامه' : 'Continue');
        for (let n = 1; n <= 5; n++) {
          await page.waitForFunction((sel, n) =>
            document.querySelector(sel + ' .diagnostic-task small')?.textContent.includes(' ' + n + ' ·'),
          {}, skillStep, n);
          await ready();
          assert.equal(await page.$eval(skillStep + ' .diagnostic-task', el => el.dir), 'ltr');
          if (skill === 'listening') {
            assert.equal(await page.$(skillStep + ' .diagnostic-task blockquote'), null);
            await button(skillStep, fa ? 'پخش صدا' : 'Play recording');
            await page.waitForFunction(sel => document.querySelector(sel + ' audio')?.currentTime > .18,
              {}, skillStep);
            if (n === 1) {
              await button(skillStep, fa ? 'مکث' : 'Pause');
              if (fa) await screenshot('listening-persian.png');
              await button(skillStep, fa ? 'ادامهٔ صدا' : 'Resume audio');
            }
          }
          if (skill === 'writing') await page.type(skillStep + ' textarea', answers[language]);
          else await page.click(skillStep + ' input[value="' + ((n - 1) % 4) + '"]');
          await page.click(skillStep + ' form button');
          if (!fa && n === 1 && skill === 'writing') {
            const retry = skillStep + ' ::-p-text(Retry processing)';
            if (await page.$(retry) || process.env.BROWSER_EXPECT_TIMEOUT === '1') {
              await page.waitForSelector(retry);
              await page.reload();
              await ready();
              assert.match(await page.$eval(skillStep + ' textarea', t => t.value), /new plan/);
              await button(skillStep, 'Retry processing');
            }
          }
        }
        await page.waitForFunction((sel, label) =>
          label ? document.querySelector(sel + ' .diagnostic-stepper [aria-current]')?.textContent.includes(label) :
            !document.querySelector(sel + ' .diagnostic-stepper [aria-current]'),
        {}, 'section[aria-labelledby="three-skill-title"]',
        skill === 'reading' ? (fa ? 'نوشتن' : 'Writing') :
          skill === 'writing' ? (fa ? 'شنیدن' : 'Listening') : '');
      }
      await page.waitForFunction(() => document.querySelector('.placement-panel h3')?.textContent.includes('C2'));
      if (!fa) await screenshot('placement-english.png');
      await page.locator('#generate-roadmap').click();
      await page.waitForSelector('.milestones');
      await button('.milestones', fa ? 'شروع تمرین روزانه · خواندن' : 'Start daily practice · Reading');
      await page.waitForSelector('input[name="practice-answer"]');
      await page.click('input[name="practice-answer"]');
      await button('section[aria-labelledby="plan-title"]', fa ? 'ثبت تمرین' : 'Submit practice');
      await page.waitForSelector('section[aria-labelledby="plan-title"] [role="status"] h4');
      if (!fa) await screenshot('practice-english.png');
      await page.reload();
      await page.waitForFunction(() => document.querySelectorAll('section[aria-labelledby="plan-title"] select option').length >= 2);
      assert.equal(await page.$$eval('.milestones li', els => els.length), 3);
      console.log(language, 'diagnostic, audible playback, roadmap, persisted practice');
    }
  } finally { await browser.close(); }
})().catch(err => { console.error(err); process.exitCode = 1; });
