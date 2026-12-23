// Takes a picture of the <main> of local pages. Reads [[page, picture, ...], ...] as JSON on stdin.
const { chromium } = require(process.env.DEMO_PLAYWRIGHT);

(async () => {
    const jobs = JSON.parse(require("fs").readFileSync(0, "utf8"));
    const browser = await chromium.launch({ executablePath: process.env.DEMO_CHROMIUM, args: ["--host-resolver-rules=MAP * ~NOTFOUND"] });
    const page = await browser.newPage({ deviceScaleFactor: 2, viewport: { width: 1032, height: 800 } });
    for (const [source, target] of jobs) {
        await page.goto(`file://${source}`);
        await page.evaluate(() => document.fonts.ready);
        await page.locator("main").screenshot({ path: target });
    }
    await browser.close();
})();
