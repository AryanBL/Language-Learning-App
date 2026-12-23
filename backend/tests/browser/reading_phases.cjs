// Component pilot with real React, Chromium, and an isolated mock transport.
const assert = require("node:assert/strict");
const path = require("node:path");
const puppeteer = require("puppeteer-core");
const esbuild = require("esbuild");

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
    console.log("Reading phase browser checks passed");
  } finally {await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1;});
