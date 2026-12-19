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
    for (const language of ['en','fr']) {
      if (language === 'fr') {
        const profile = await page.$eval('#active-profile', s => [...s.options].find(o => o.textContent.includes('French')).value);
        await page.select('#active-profile',profile);
        await page.waitForSelector('#learning-content[data-learning-language="fr"]');
        await page.select('#interface-language','fa');
        await page.waitForSelector('.learner-workspace[dir="rtl"]');
        await openStandalone();
      }
      for (const skill of ['reading','writing']) {
        await button(language==='en' ? (skill==='reading'?'Reading':'Writing') : (skill==='reading'?'خواندن':'نوشتن'));
        for (let n=1;n<=5;n++) {
          await page.waitForFunction(n => document.querySelector('.previous-diagnostics .diagnostic-task small')?.textContent.includes(' '+n+' ·'),{},n);
          await ready();
          assert.equal(await page.$eval('.previous-diagnostics .answer-field',el=>el.dir),'ltr');
          if (skill === 'reading') {
            if (n===1 && language==='fr') {
              for (const width of [360, 390, 768, 1024, 1440]) {
                await page.setViewport({width, height:844});
                assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),
                  'French reading should fit at ' + width);
              }
              await page.setViewport({width:390,height:844});
              assert.equal(await page.$eval('html', el => el.lang), 'fa');
              assert.equal(await page.$eval('html', el => getComputedStyle(el).direction), 'rtl');
              for (const selector of ['blockquote', 'legend', '.answer-field']) {
                const languageAndDirection = await page.$eval('.previous-diagnostics .diagnostic-task ' + selector, el =>
                  [el.closest('[lang]').lang, getComputedStyle(el).direction]);
                assert.deepEqual(languageAndDirection, ['fr', 'ltr']);
              }
              assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
              await page.evaluate(() => document.fonts.ready);
              await screenshot('reading-rtl.png');
              await page.click('.previous-diagnostics .diagnostic input[value="0"]');
              await page.click('.theme-control');
              await page.waitForFunction(() => document.documentElement.dataset.theme === 'dark');
              await page.waitForFunction(() => document.getAnimations().every(animation =>
                animation.playState !== 'running' || animation.effect?.getTiming().iterations === Infinity));
              if (process.env.AXE_SCRIPT) {
                await page.addScriptTag({path: process.env.AXE_SCRIPT});
                const violations = await page.evaluate(async () => (await window.axe.run('.previous-diagnostics', {
                  runOnly: {type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']},
                })).violations.map(issue => issue.id));
                assert.deepEqual(violations, [], 'French reading in Persian dark mode');
              }
              await screenshot('reading-fa-fr-mobile-dark.png');
              await page.click('.theme-control');
            }
            await page.click('.previous-diagnostics .diagnostic input[value="'+((n-1)%4)+'"]');
          } else {
            const answer = language==='en' ? 'I would like to explain the new plan and give my reasons for making this change.' :
              'Je voudrais expliquer le nouveau projet et donner les raisons de ce changement important.';
            await page.type('.previous-diagnostics .diagnostic textarea',answer);
          }
          await page.click('.previous-diagnostics .diagnostic form button');
          if (n===1 && skill==='writing' && language==='en') {
            await page.waitForFunction(()=>document.querySelector('.previous-diagnostics .diagnostic')?.textContent.includes('Retry processing'));
            await page.reload(); await openStandalone();
            assert.match(await page.$eval('.previous-diagnostics .diagnostic textarea',e=>e.value),/new plan/);
            await screenshot('retry.png');
            await button('Retry processing');
          }
        }
        await page.waitForFunction(()=>document.querySelector('.previous-diagnostics .diagnostic progress')?.value===5);
        await page.reload(); await openStandalone();
        assert.equal(await page.$eval('.previous-diagnostics .diagnostic progress',p=>p.value),5);
        assert.equal(await page.$$eval('.previous-diagnostics .diagnostic details',els=>els.length),5);
        await page.click('.previous-diagnostics .diagnostic details summary');
        if (skill==='writing' && language==='fr') await screenshot('writing-result.png');
        console.log(language,skill,'completed and restored');
      }
    }
  } finally { await browser.close(); }
})().catch(err=>{console.error(err);process.exitCode=1;});
