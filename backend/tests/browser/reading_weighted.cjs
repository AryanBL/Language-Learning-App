const assert = require("node:assert/strict");
const puppeteer = require(process.env.PUPPETEER_MODULE || "puppeteer");

(async () => {
  const browser = await puppeteer.launch({
    executablePath: process.env.CHROMIUM,
    headless: true,
    args: ["--no-sandbox", "--disable-dev-shm-usage"],
  });
  const page = await browser.newPage();
  const root = ".previous-diagnostics";
  async function press(label, scope = root) {
    const button = await page.waitForFunction((selector, text) =>
      [...document.querySelectorAll(selector + " button")].find(element =>
        !element.disabled && element.innerText.trim() === text), {}, scope, label);
    await button.asElement().click();
  }
  try {
    await page.setViewport({width: 390, height: 844});
    await page.goto(process.env.BROWSER_ORIGIN + "/login");
    await page.type("#email", "browser@example.org");
    await page.type("#password", process.env.BROWSER_PASSWORD);
    await page.click("form button[type=submit]");
    await page.waitForSelector("#learning-content");
    await page.evaluate(() => { location.hash = "diagnostic"; });
    await page.click(root + " summary");
    await press("Reading");
    await press("Prepare reading assessment");
    await press("Start reading assessment");
    await page.waitForSelector(".reading-numbers button", {visible: true});
    assert.equal(await page.$$eval(".reading-numbers button", buttons => buttons.length), 20);
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true);
    await press("Passage 2");
    await page.waitForSelector("#reading-passage-1:not([hidden])", {visible: true});
    await press("Flag");
    await page.waitForSelector(".reading-numbers button[aria-current=step][aria-label*=flagged]");
    await press("Review and submit");
    const submitted = page.waitForResponse(response =>
      response.url().endsWith("/reading/v4/phases/1/submit") && response.ok());
    await press("Submit both passages", "dialog[open]");
    const result = await (await submitted).json();
    assert.equal(result.reading.version, 5);
    assert.equal(result.reading.state, "complete");
    assert.equal(result.reading.result.weighted.max_points, 70);
  } finally {
    await browser.close();
  }
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
