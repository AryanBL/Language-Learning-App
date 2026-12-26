const assert = require("node:assert/strict");
const puppeteer = require(process.env.PUPPETEER_MODULE || "puppeteer");

(async () => {
  const browser = await puppeteer.launch({
    executablePath: process.env.CHROMIUM,
    headless: true,
    args: ["--no-sandbox", "--disable-dev-shm-usage"],
  });
  const page = await browser.newPage();
  const errors = [];
  page.on("pageerror", e => errors.push(e.message));
  const root = ".previous-diagnostics";
  async function press(name,selector=root){
    const handle = await page.waitForFunction((root,text) =>
      [...document.querySelectorAll(root+" button")].find(b=>!b.disabled && b.innerText.trim()===text),
      {},selector,name);
    await handle.asElement().click();
  }
  async function open(){
    await page.waitForSelector('#learning-content[data-learning-language="en"]');
    await page.evaluate(()=>location.hash="diagnostic");
    await (await page.waitForSelector(root+" summary",{visible:true})).click();
  }
  try {
    await page.setViewport({width:1550,height:960});
    await page.goto(process.env.BROWSER_ORIGIN+"/login");
    await page.type("#email","browser@example.org");
    await page.type("#password",process.env.BROWSER_PASSWORD);
    await page.click('form button[type="submit"]');
    await page.waitForSelector("#active-profile");
    const en=await page.$eval("#active-profile",s=>[...s.options].find(o=>o.textContent.includes("English")).value);
    await page.select("#active-profile",en);
    await open();
    await press("Reading");
    await press("Open reading stage");
    await page.waitForSelector(".reading-ready");
    assert.equal(await page.$(".timed-reading article"),null);
    await press("Start assessment");
    const question=".timed-reading fieldset[data-active=true]";
    await page.waitForSelector(question,{visible:true});
    assert.equal(await page.$$eval(".reading-numbers button",b=>b.length),10);
    assert.match(await page.$eval(".timed-reading article h3", h=>h.textContent), /B1/);
    assert.match(await page.$eval(question+" legend", h=>h.textContent), /FOUNDATION|CORE|STRETCH/);
    await page.evaluate(()=>{Date.now=()=>0;});
    await page.setOfflineMode(true);
    await press("Flag");
    await page.waitForFunction(()=>document.querySelector(".reading-clock [role=status]").innerText.includes("Connection lost"));
    await page.setOfflineMode(false);
    await page.waitForFunction(()=>document.querySelector(".reading-clock [role=status]").innerText==="Saved");
    await press("Next");
    await page.waitForSelector('fieldset[data-number="2"]:focus');
    await press("Previous");
    await page.waitForSelector('fieldset[data-number="1"]:focus');
    await page.waitForSelector('.reading-numbers button[aria-current=step][aria-label*="flagged"]');
    const radio=await page.$(question+" input[type=radio]");
    if(radio) {
      await radio.focus();
      await page.keyboard.press("Space");
    }
    else await page.type(question+" input[type=text]","library");
    await page.waitForSelector('.reading-numbers button[data-done=true]');
    await page.waitForFunction(()=>document.querySelector(".reading-clock [role=status]").innerText==="Saved");
    await press("Next");
    await page.reload();
    await open();
    await page.waitForSelector('.reading-numbers button[data-done=true][aria-label*="flagged"]');
    await page.waitForSelector('[data-number="2"][data-active=true]');
    await press("Previous");
    if (process.env.AXE_SCRIPT){
      await page.addScriptTag({path:process.env.AXE_SCRIPT});
      const issues=await page.evaluate(async()=> (await window.axe.run({
        runOnly:{type:"tag",values:["wcag2a","wcag2aa","wcag21a","wcag21aa"]}
      })).violations.map(v=>[v.id,v.nodes.map(n=>n.target)]));
      assert.deepEqual(issues,[]);
    }
    await page.setViewport({width:390,height:844});
    await press("Passage 2");
    await page.waitForSelector("#reading-passage-1:not([hidden])",{visible:true});
    await press("Passage 1");
    await press("Next");
    await page.waitForSelector('[data-number="2"][data-active=true]',{visible:true});
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);
    await press("Review and submit");
    await press("Submit stage","dialog[open]");
    await page.waitForFunction(()=>document.querySelector(".reading-module h3")?.textContent.includes("stage 2"));
    await press("Open reading stage");
    await page.waitForSelector(".reading-ready");
    assert.equal(await page.$("[role=timer]"),null);
    for (const stage of [2,3]) {
      await press("Start assessment");
      await page.waitForSelector(".timed-reading article h3", {visible:true});
      assert.equal(await page.$$eval(".timed-reading article", els=>els.length),1);
      assert.equal(await page.$$eval(".reading-numbers button", els=>els.length),6);
      await press("Review and submit");
      await press("Submit stage","dialog[open]");
      if(stage===2) {
        await page.waitForFunction(()=>document.querySelector(".reading-module h3")?.textContent.includes("stage 3"));
        await press("Open reading stage");
        await page.waitForSelector(".reading-ready");
      }
    }
    await page.waitForSelector(".previous-diagnostics .reading-feedback", {visible:true});
    assert.equal(await page.$$eval(".previous-diagnostics details.evidence", els=>els.length),3);
    assert.deepEqual(errors,[]);
    console.log("Timed reading: ready, start, offline recovery, flag, keyboard edit, save, position restore, mobile passage switch, navigation, axe, single-passage follow-ups and asynchronous feedback passed");
  }catch(error){
    console.error(await page.evaluate(()=>document.body.innerText.slice(-1200)),errors);
    throw error;
  }finally{await browser.close();}
})().catch(err=>{console.error(err);process.exitCode=1;});
