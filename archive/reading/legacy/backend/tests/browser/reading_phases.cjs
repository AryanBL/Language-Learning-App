// Component pilot with real React, Chromium, and an isolated mock transport.
const assert = require("node:assert/strict");
const path = require("node:path");
const puppeteer = require("puppeteer-core");
const esbuild = require("esbuild");

function branchFixture(mode) {
  const now = new Date().toISOString();
  const units = count => Array.from({length: count}, (_, i) => ({
    id: String(i),
    passage_id: String(i < Math.min(count, Math.ceil(count / 2)) ? 0 : 1),
    family: "SHORT_ANSWER",
    prompt: "Question " + i + " " + (i + 1),
    response: {max_words: 2},
  }));
  const module = (count, passages) => ({
    language: "en",
    passages: Array.from({length: passages}, (_, i) => ({
      id: String(i), title: "Text " + i, paragraphs: [{id: "a", text: "Passage text."}],
    })),
    groups: [],
    scoring_units: units(count).map(u => ({
      ...u, passage_id: String(Math.min(Number(u.passage_id), passages - 1)),
    })),
  });
  const base = {
    version: 4, state: "in_progress", stage: 1, purpose: "base",
    server_now: now, deadline_at: new Date(Date.now() + 600000).toISOString(),
    delivery_id: "phase-1", revision: 0, responses: {}, flagged_unit_ids: [],
    passage_count: 2, question_count: 26, duration_seconds: 1800,
    module: module(26, 2),
  };
  if (mode === "weighted") {
    const active = {...base, version: 5, question_count: 20, module: module(20, 2)};
    const difficulty = Object.fromEntries(["A1", "A2", "B1", "B2", "C1", "C2"].map((band, i) => {
      const total = [4, 3, 3, 3, 3, 4][i];
      return [band, {correct: total, total, weight: i + 1}];
    }));
    return `
      window.routes = [];
      window.initial = ${JSON.stringify(active)};
      window.fetch = async (url, options = {}) => {
        window.routes.push(url);
        const body = JSON.parse(options.body || "{}");
        if (url.endsWith("/draft")) return Response.json({revision: body.base_revision + 1});
        if (url.endsWith("/submit")) return Response.json({reading: {
          version: 5, state: "complete", stage: 1, report_status: "ready", result: {
            result_version: 3, level: "C2", status: "supported", modules: [],
            weighted: {reason: "manual", correct: 20, valid: 20, points: 70, max_points: 70,
              difficulty: ${JSON.stringify(difficulty)}},
          },
        }});
        return Response.json({reading: window.initial});
      };
    `;
  }
  const probeReady = {
    version: 4, state: "ready_to_start", stage: 2, purpose: "probe",
    delivery_id: "phase-2", passage_count: 1, question_count: 6, duration_seconds: 360,
  };
  const probeActive = {
    version: 4, state: "in_progress", stage: 2, purpose: "probe",
    server_now: now, deadline_at: new Date(Date.now() + 360000).toISOString(),
    delivery_id: "phase-2", revision: 0, responses: {}, flagged_unit_ids: [],
    passage_count: 1, question_count: 6, duration_seconds: 360, module: module(6, 1),
  };
  const result = {
    result_version: 2,
    status: "supported", level: "A2", limitation: "Pilot estimate.",
    fixture: false, reasons: [], modules: [],
    base: {
      purpose: "base", correct: 5, valid: 5, reason: "manual", fixture: false,
      placement: null, difficulty: {B2: {CORE: {correct: 2, total: 3}, FOUNDATION: {correct: 2, total: 3}, STRETCH: {correct: 1, total: 1}}},
      modules: [{
        stage: 1, band: "B2", classification: "weak", supported: false,
        total_correct: 2, passage_bands: ["B2"], passage_scores: [2],
        outcomes: {answered_correctly: 2, answered_incorrectly: 3, learner_skipped: 0},
        competencies_sampled: ["R01"], competencies_correct: ["R01"],
        competency_groups_supported: [], competency_groups_not_supported: [["R01"]],
      }],
    },
    probe: {
      purpose: "probe", correct: 5, valid: 6, reason: "manual", fixture: false,
      placement: "A2", difficulty: {A2: {FOUNDATION: {correct: 2, total: 2}, CORE: {correct: 2, total: 2}, STRETCH: {correct: 1, total: 2}}},
      modules: [{
        stage: 2, band: "A2", classification: "strong", supported: true,
        total_correct: 5, passage_bands: ["A2"], passage_scores: [5],
        outcomes: {answered_correctly: 5, answered_incorrectly: 1, learner_skipped: 0},
        competencies_sampled: ["R01"], competencies_correct: ["R01"],
        competency_groups_supported: [["R01"]], competency_groups_not_supported: [],
      }],
    },
  };
  return `
    window.routes = [];
    const now = ${JSON.stringify(now)};
    window.initial = ${JSON.stringify(mode === "result" ? {...base, state: "complete", result} : base)};
    window.fetch = async (url, options = {}) => {
      const body = JSON.parse(options.body || "{}");
      window.routes.push([url, body]);
      if (url.endsWith("/draft")) return Response.json({revision: body.base_revision + 1, server_now: now});
      if (url.endsWith("/submit")) return Response.json({reading: ${JSON.stringify({...probeReady, state: "ready_to_assign"})}});
      if (url.endsWith("/v4/phases") && body.stage === 2) return Response.json({reading: ${JSON.stringify(probeReady)}});
      if (url.endsWith("/v4/phases/2/start")) return Response.json({reading: ${JSON.stringify(probeActive)}});
      return Response.json({reading: ${JSON.stringify(base)}});
    };
  `;
}

(async () => {
  const root = path.resolve(__dirname, "../../../frontend");
  const { outputFiles } = await esbuild.build({
    stdin: {
      resolveDir: root, loader: "tsx",
      contents: `
        import {createRoot} from "react-dom/client";
        import {useState} from "react";
        import ReadingModule from "./components/profiles/ReadingModule";
        function Pilot() {
          const [view,set] = useState(window.initial);
          return <ReadingModule attempt="pilot" reading={view} locale="en" standalone
            onChange={async next => set(next.reading)} />;
        }
        createRoot(document.body).render(<Pilot />);
      `,
    },
    alias: {"@":root}, jsx:"automatic", bundle:true, write:false,
    define:{"process.env.NODE_ENV":'"production"',"process.env.NEXT_PUBLIC_COMMUNICATION_TRACE":'"0"'},
  });
  const browser = await puppeteer.launch({executablePath:process.env.CHROMIUM, args:["--no-sandbox","--disable-dev-shm-usage"]});
  try {
    const page = await browser.newPage();
    page.setDefaultTimeout(5000);
    page.on("pageerror", e => console.error(e.message));
    await page.setRequestInterception(true);
    page.on("request", r => r.respond({status:200, contentType:"text/html",body:"<body></body>"}));
    await page.goto("http://localhost/");
    await page.evaluate(() => {
      const now = new Date().toISOString();
      function active(stage) {
        const passages = Array.from({length:3-stage},(_,i)=>({id:String(i),title:"Text "+i,paragraphs:[{id:"a",text:"Passage text."}]}));
        return {
          version:4, state:"in_progress", stage, purpose:stage===1?"base":"challenge",
          server_now:now, deadline_at:new Date(Date.now()+600000).toISOString(),
          delivery_id:"phase-"+stage, revision:0, responses:{}, flagged_unit_ids:[],
          module:{passages,groups:[],language:"en",scoring_units:Array.from({length:stage===1?26:12},(_,i)=>({
            id:String(i),passage_id:String(i<12?0:1),family:"SHORT_ANSWER",prompt:"Question "+i,response:{max_words:2}
          }))},
        };
      }
      window.initial=active(1);
      window.routes=[];
      window.fetch=async (url,options)=>{
        const body=JSON.parse(options.body||"{}");
        window.routes.push([url,body]);
        if(window.conflict) return Response.json({detail:"reading_revision_conflict"},{status:409});
        if(url.endsWith("/draft")) return Response.json({revision:body.base_revision+1,server_now:now});
        if(url.endsWith("/submit")) return Response.json({reading:{version:4,state:"challenge_choice",
          base_placement:"C1",server_now:now,offer_expires_at:new Date(Date.now()+86400000).toISOString()}});
        return Response.json({reading:active(2)});
      };
    });
    await page.addScriptTag({content:outputFiles[0].text});
    const press=async text=>{
      const handle=await page.waitForFunction(t=>[...document.querySelectorAll("button")].find(b=>!b.disabled&&b.innerText.trim()===t),{},text);
      await handle.asElement().click();
    };
    await page.waitForSelector(".reading-clock");
    assert.equal(await page.$$eval(".reading-numbers button",b=>b.length),26);
    assert.doesNotMatch(await page.$eval("body",b=>b.innerText),/C2|challenge|FOUNDATION|STRETCH/);
    await page.type("fieldset input","here");
    await press("Passage 2");
    await page.waitForSelector("#reading-passage-1:not([hidden])");
    assert.equal(await page.$$eval("[role=timer]",t=>t.length),1);
    await press("Flag");
    await press("Passage 1");
    assert.equal(await page.$eval("fieldset input",e=>e.value),"here");
    await press("Review and submit");
    await press("Submit both passages");
    await page.waitForFunction(()=>document.body.innerText.includes("C1"));
    assert.equal(await page.$("[role=timer]"),null);
    await press("Start timed challenge");
    await page.waitForFunction(()=>document.body.innerText.includes("only raise"));
    await page.evaluate(()=>window.conflict=true);
    await press("Flag");
    await page.waitForFunction(()=>document.body.innerText.includes("Reload saved answers"));
    const routes=await page.evaluate(()=>window.routes);
    assert.equal(routes.filter(([p])=>p.endsWith("/submit")).length,1);
    assert.ok(routes.some(([p,b])=>p.includes("v4/phases/1/draft") && b.flags.includes("12")));
    assert.ok(routes.some(([p])=>p.endsWith("v4/phases/2/draft")));
    await page.close();

    // A low base result assigns and starts its probe automatically, then renders branch evidence.
    const probePage = await browser.newPage();
    probePage.setDefaultTimeout(5000);
    probePage.on("pageerror", e => { throw e; });
    await probePage.setRequestInterception(true);
    probePage.on("request", r => r.respond({status:200, contentType:"text/html",body:"<body></body>"}));
    await probePage.goto("http://localhost/");
    await probePage.evaluate(branchFixture("probe"));
    await probePage.addScriptTag({content:outputFiles[0].text});
    const pressProbe = async text => {
      const handle = await probePage.waitForFunction(
        t => [...document.querySelectorAll("button")].find(b => !b.disabled && b.innerText.trim() === t),
        {}, text,
      );
      await handle.asElement().click();
    };
    await probePage.waitForSelector(".reading-clock");
    await pressProbe("Review and submit");
    await pressProbe("Submit both passages");
    await probePage.waitForFunction(() => document.body.innerText.includes("Short reading check"));
    assert.match(await probePage.$eval("body", b => b.innerText), /1 passage · 6 questions · 6 minutes/);
    let branchRoutes = await probePage.evaluate(() => window.routes);
    assert.ok(branchRoutes.some(([url, body]) => url.endsWith("/v4/phases") && body.stage === 2));
    await pressProbe("Start short reading check");
    await probePage.waitForFunction(() => document.body.innerText.includes("Question 1 of 6"));
    assert.doesNotMatch(await probePage.$eval("body", b => b.innerText), /stage|C2 challenge/i);
    await probePage.close();

    const resultPage = await browser.newPage();
    resultPage.setDefaultTimeout(5000);
    resultPage.on("pageerror", e => { throw e; });
    await resultPage.setRequestInterception(true);
    resultPage.on("request", r => r.respond({status:200, contentType:"text/html",body:"<body></body>"}));
    await resultPage.goto("http://localhost/");
    await resultPage.evaluate(branchFixture("result"));
    await resultPage.addScriptTag({content:outputFiles[0].text});
    await resultPage.waitForFunction(() => document.body.innerText.includes("Provisional reading estimate"));
    const resultText = await resultPage.$eval("body", b => b.innerText);
    assert.match(resultText, /Base reading assessment/);
    assert.match(resultText, /Short reading check/);
    assert.match(resultText, /Final placement: A2/);
    assert.doesNotMatch(resultText, /\bStage\b/);
    assert.doesNotMatch(resultText, /C2 challenge/);
    await resultPage.close();

    const weightedPage = await browser.newPage();
    weightedPage.setDefaultTimeout(5000);
    weightedPage.on("pageerror", e => { throw e; });
    await weightedPage.setRequestInterception(true);
    weightedPage.on("request", r => r.respond({status:200, contentType:"text/html",body:"<body></body>"}));
    await weightedPage.goto("http://localhost/");
    await weightedPage.evaluate(branchFixture("weighted"));
    await weightedPage.addScriptTag({content:outputFiles[0].text});
    await weightedPage.waitForSelector(".reading-clock");
    assert.equal(await weightedPage.$$eval(".reading-numbers button", b => b.length), 20);
    await weightedPage.type("fieldset input", "saved");
    for (const label of ["Review and submit", "Submit both passages"]) {
      const button = await weightedPage.waitForFunction(
        text => [...document.querySelectorAll("button")].find(b => !b.disabled && b.innerText.trim() === text),
        {}, label,
      );
      await button.asElement().click();
    }
    await weightedPage.waitForFunction(() => document.body.innerText.includes("Weighted score"));
    const weightedText = await weightedPage.$eval("body", b => b.innerText);
    assert.match(weightedText, /Provisional reading estimate · C2/);
    assert.match(weightedText, /20\/20/);
    assert.match(weightedText, /70\/70/);
    assert.doesNotMatch(weightedText, /challenge|short reading check/i);
    const weightedRoutes = await weightedPage.evaluate(() => window.routes);
    assert.ok(weightedRoutes.some(url => url.endsWith("/v4/phases/1/draft")));
    assert.ok(weightedRoutes.some(url => url.endsWith("/v4/phases/1/submit")));
    assert.ok(weightedRoutes.every(url => !url.includes("/phases/2")));
    await weightedPage.close();
    console.log("Reading phase browser checks passed");
  } finally {await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1;});
