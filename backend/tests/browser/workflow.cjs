const puppeteer = require(process.env.PUPPETEER_MODULE || 'puppeteer');
const assert = require('node:assert/strict');
const path = require('node:path');
const assets = process.env.BROWSER_ASSETS || path.resolve(__dirname, '../../../docs/sprint01-s146/assets');

(async () => {
  const browser = await puppeteer.launch({executablePath: process.env.CHROMIUM,
    headless: true, args: ['--no-sandbox', '--disable-dev-shm-usage']});
  try {
    const page = await browser.newPage();
    await page.setViewport({width: 1100, height: 900});
    await page.goto((process.env.BROWSER_ORIGIN || 'http://localhost:3000') + '/login');
    await page.type('#email','browser@example.org');
    await page.type('#password',process.env.BROWSER_PASSWORD);
    await page.click('form button');
    const ready = () => page.waitForSelector('.previous-diagnostics .diagnostic[aria-busy="false"]');
    async function button(text) {
      const btn = await page.waitForFunction(text =>
        [...document.querySelectorAll('.previous-diagnostics button')]
          .find(el => el.textContent.trim() === text && !el.disabled), {}, text);
      await btn.asElement().click();
    }
    const screenshot = async file => (await page.$('.previous-diagnostics .diagnostic')).screenshot({path:path.join(assets,file)});
    await ready();
    for (const language of ['en','fr']) {
      if (language === 'fr') {
        const profile = await page.$eval('#active-profile', s => [...s.options].find(o => o.textContent.includes('French')).value);
        await page.select('#active-profile',profile);
        await page.waitForFunction(() => document.querySelector('.profile-sample p')?.lang === 'fr');
        await page.select('#interface-language','fa');
        await page.waitForSelector('.learner-workspace[dir="rtl"]');
        await ready();
      }
      for (const skill of ['reading','writing']) {
        await button(language==='en' ? (skill==='reading'?'Reading':'Writing') : (skill==='reading'?'خواندن':'نوشتن'));
        for (let n=1;n<=5;n++) {
          await page.waitForFunction(n => document.querySelector('.previous-diagnostics .diagnostic-task small')?.textContent.includes(' '+n+' ·'),{},n);
          await ready();
          assert.equal(await page.$eval('.previous-diagnostics .diagnostic-task',el=>el.dir),'ltr');
          if (skill === 'reading') {
            if (n===1 && language==='fr') await screenshot('reading-rtl.png');
            await page.click('.previous-diagnostics .diagnostic input[value="'+((n-1)%4)+'"]');
          } else {
            const answer = language==='en' ? 'I would like to explain the new plan and give my reasons for making this change.' :
              'Je voudrais expliquer le nouveau projet et donner les raisons de ce changement important.';
            await page.type('.previous-diagnostics .diagnostic textarea',answer);
          }
          await page.click('.previous-diagnostics .diagnostic form button');
          if (n===1 && skill==='writing' && language==='en') {
            await page.waitForFunction(()=>document.querySelector('.previous-diagnostics .diagnostic')?.textContent.includes('Retry processing'));
            await page.reload(); await ready();
            assert.match(await page.$eval('.previous-diagnostics .diagnostic textarea',e=>e.value),/new plan/);
            await screenshot('retry.png');
            await button('Retry processing');
          }
        }
        await page.waitForFunction(()=>document.querySelector('.previous-diagnostics .diagnostic progress')?.value===5);
        await page.reload(); await ready();
        assert.equal(await page.$eval('.previous-diagnostics .diagnostic progress',p=>p.value),5);
        assert.equal(await page.$$eval('.previous-diagnostics .diagnostic details',els=>els.length),5);
        await page.click('.previous-diagnostics .diagnostic details summary');
        if (skill==='writing' && language==='fr') await screenshot('writing-result.png');
        console.log(language,skill,'completed and restored');
      }
    }
  } finally { await browser.close(); }
})().catch(err=>{console.error(err);process.exitCode=1;});
