// Drives the browser. Reads one JSON command per line on stdin, answers one JSON line on stdout.
const fs = require("fs");
const path = require("path");
const readline = require("readline");
const { chromium } = require(process.env.DEMO_PLAYWRIGHT);

const conf = JSON.parse(process.argv[2]); // {url, locale, tz, login, password, now}
const settle = async (page) => {
    await page.waitForFunction(
        () => !document.querySelector(".o_loading_indicator, .o_blockUI") && [...document.images].every((i) => i.complete || i.loading === "lazy"),
        undefined, { timeout: 15000 });
    await page.waitForTimeout(600);
};
let browser, context, page, options;
const trouble = []; // errors on the pages, for the message about a picture that could not be taken

async function start() {
    browser = await chromium.launch({ executablePath: `${__dirname}/chromium.sh`, env: { ...process.env, DEMO_LANGUAGE: conf.locale },
        args: ["--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1"] });
    options = {
        locale: conf.locale, timezoneId: conf.tz, deviceScaleFactor: 2, colorScheme: "light",
        reducedMotion: "reduce", viewport: { width: 1440, height: 1000 },
    };
    context = await browser.newContext(options);
    context.setDefaultTimeout(90000);
    // Remembered choices, such as optional columns, must not carry over to the next picture.
    await context.addInitScript(() => { try { localStorage.clear(); } catch { /* about:blank */ } });
    // Style sheets import web fonts. A failed import counts as a failed style sheet, and the website editor does not start.
    await context.route(/^https:\/\/fonts\./, (route) => route.fulfill({ contentType: "text/css", body: "" }));
    // Maps: Leaflet comes from this computer, the tiles from OpenStreetMap, once: they are kept, so a picture can be rebuilt identically.
    // No other address on the internet can be reached.
    await context.route(/^https:\/\/unpkg\.com\/leaflet@[\d.]+\/dist\//, (route) =>
        route.fulfill({ path: path.join(process.env.DEMO_LEAFLET, route.request().url().replace(/^.*\/dist\//, "")) }));
    await context.route(/^https:\/\/tile\.openstreetmap\.org\/\d+\/\d+\/\d+\.png$/, async (route) => {
        const file = path.join(process.env.DEMO_DATA, "tiles", new URL(route.request().url()).pathname);
        if (!fs.existsSync(file)) {
            const answer = await route.fetch();
            if (!answer.ok()) return route.abort();
            fs.mkdirSync(path.dirname(file), { recursive: true });
            fs.writeFileSync(file, await answer.body());
        }
        await route.fulfill({ path: file });
    });
    context.on("weberror", (e) => trouble.push(e.error().stack || String(e.error())));
    context.on("console", (m) => m.type() === "error" && trouble.push(m.text()));
    page = await context.newPage();
    await page.clock.install({ time: new Date(conf.now) });
    await page.goto(conf.url + "/web/login");
    await page.fill("#login", conf.login);
    await page.fill("#password", conf.password);
    await page.click(".oe_login_form button[type=submit]");
    await page.waitForURL(/\/odoo/);
}

let held;
async function act(step) {
    const [[verb, arg]] = Object.entries(step);
    const first = (s) => { // "in: .x" looks inside the page that is shown in the website editor
        const root = s.startsWith("in: ") ? page.frameLocator("iframe.o_iframe") : page;
        const css = s.replace(/^in: /, "");
        const found = root.locator(css.replace(/^(first|last): /, "")).filter({ visible: true });
        return css.startsWith("last: ") ? found.last() : found.first();
    };
    if (verb === "click") await first(arg).click();
    else if (verb === "maybe") { if (await first(arg).isVisible()) await first(arg).click(); } // only when it is there
    else if (verb === "hover") await first(arg).hover();
    else if (verb === "fill") await first(arg[0]).fill(String(arg[1]));
    else if (verb === "type") await first(arg[0]).pressSequentially(String(arg[1]), { delay: 40 });
    else if (verb === "select") await first(arg[0]).selectOption(typeof arg[1] === "number" ? String(arg[1]) : arg[1]);
    else if (verb === "upload") await page.locator(arg[0]).first().setInputFiles(arg[1]);
    else if (verb === "inside") await page.frameLocator(arg[0]).locator(arg[1]).first().click(arg[2] || {}); // a page in a page
    else if (verb === "go") await page.goto(conf.url + arg);
    else if (verb === "key") await page.keyboard.press(arg);
    else if (verb === "hold") { await page.keyboard.down(arg); held = arg; } // stays pressed until the picture is taken
    else if (verb === "pause") await page.waitForTimeout(arg); // for drawings on a canvas, nothing else tells when they are done
    else if (verb === "wait") await first(arg).waitFor();
    else throw new Error("unknown action " + verb);
    await settle(page);
}

// Union of the visible boxes of all selectors, in page coordinates. A missing selector is an error:
// a changed screen must fail loudly instead of giving a wrong picture.
const boxes = (selectors) => page.evaluate((list) => list.map((name) => {
    const frame = name.startsWith("in: ") && document.querySelector("iframe.o_iframe"), sel = name.replace(/^in: /, "");
    const edge = frame ? frame.getBoundingClientRect() : { left: 0, top: 0, right: Infinity, bottom: Infinity };
    // "first: .x" and "last: .x" take only one visible match instead of the union of all.
    const [, one, list_] = sel.match(/^(?:(first|last): )?(.*)$/s);
    const parts = (e) => e.matches(".o_field_widget") ? [e, ...e.querySelectorAll(".o_list_renderer")] : [e]; // the head of a list sticks out of its field
    // "tr:has-text('Desk') button, .x": the texts are looked at one by one, the browser itself knows only the rest
    const find = (css) => css.split(/:has-text\('(.*?)'\)/s).reduce((roots, part, i, all) => i % 2 ? roots.filter((e) => e.textContent.includes(part))
        : i && !part.trim() ? roots : roots.flatMap((e) => [...e.querySelectorAll(i ? ":scope" + part : part)]), frame ? [frame.contentDocument] : [document, ...[...document.querySelectorAll(".o-livechat-root")].map((e) => e.shadowRoot).filter(Boolean)]);
    let found = (list_.includes(":has-text(") ? list_.split(/,\s*(?![^(]*\))/) : [list_]).flatMap(find).flatMap(parts).map((e) => e.getBoundingClientRect()).filter((r) => r.width && r.height);
    if (one) found = one === "first" ? found.slice(0, 1) : found.slice(-1);
    if (!found.length) throw new Error("nothing visible for " + name);
    if (frame) found = found.map((r) => ({ left: r.left + edge.left, top: Math.max(r.top, 0) + edge.top, right: Math.min(r.right + edge.left, edge.right), bottom: Math.min(r.bottom + edge.top, edge.bottom) }));
    const x = Math.min(...found.map((r) => r.left)), y = Math.min(...found.map((r) => r.top));
    return { x, y, r: Math.max(...found.map((r) => r.right)), b: Math.max(...found.map((r) => r.bottom)) };
}), selectors);

// What the reader can point at in the picture (extensions/odoo_theme/image_regions): the marked parts first, then the
// title of the page and a field or button that is not marked. The texts are the ones on the screen. In window coordinates.
const regions = (selectors, clip) => page.evaluate(({ list, clip }) => {
    const clean = (t) => (t || "").replace(/[\u200b\u00a0]/g, " ").replace(/\s+/g, " ").trim().replace(/[\s:?*]+$/, "");
    const good = (t) => t.length > 1 && t.length <= 60 && /\p{L}/u.test(t);
    // Capitals of a style sheet are not part of the name of a column.
    const own = (e) => !e ? "" : getComputedStyle(e).textTransform === "uppercase" || [...e.children].some((c) => getComputedStyle(c).textTransform === "uppercase") ? e.textContent : e.innerText;
    const seen = (e) => { const r = e.getBoundingClientRect(); return r.width > 2 && r.height > 2 && getComputedStyle(e).visibility !== "hidden"; };
    const first = (sel, root = document) => [...root.querySelectorAll(sel)].find((e) => seen(e) && good(clean(own(e))));
    const labelled = (e) => {
        const box = e.closest(".o_setting_box, .o_setting_left_pane, .o_setting_right_pane");
        const field = e.matches(".o_field_widget") ? e : e.closest(".o_field_widget");
        const cell = e.closest("td[name]"), name = e.getAttribute("name") || e.dataset.name;
        const tries = [];
        if (e.matches("button, a, th, .btn, .nav-link, label")) tries.push(own(e), e.title, e.getAttribute("aria-label"), e.dataset.tooltip);
        if (cell) tries.push(own(cell.closest("table")?.querySelector(`th[data-name="${cell.getAttribute("name")}"]`)));
        if (field) {
            const id = field.querySelector("[id]")?.id;
            const label = id && document.querySelector(`label[for="${CSS.escape(id)}"]`);
            tries.push(label?.innerText, field.closest(".o_wrap_field, .o_cell")?.parentElement?.querySelector(".o_form_label")?.innerText);
            const pane = field.closest(".tab-pane");
            if (pane && field.querySelector(".o_list_renderer")) tries.push(document.querySelector(".o_notebook .nav-link.active")?.innerText);
        }
        if (box) tries.push(...[...(box.closest(".o_setting_box") || box).querySelectorAll(".o_form_label, label")].map((e) => e.innerText)); // the tick box has an empty one
        if (e.matches("tr")) tries.push(...[...e.cells].map((c) => clean(own(c))).filter((t) => /^\p{L}/u.test(t) && t.length > 3));
        tries.push(own(e.querySelector("label, .o_form_label, .o_horizontal_separator, h1, h2, h3, h4, .modal-title, th, button")));
        tries.push(e.innerText?.split("\n").find((t) => good(clean(t))), e.placeholder, name && own(document.querySelector(`th[data-name="${CSS.escape(name)}"]`)));
        tries.push(...(e.innerText || "").split(/[.:!?]\s/).slice(0, 1));
        return tries.map(clean).find(good);
    };
    const inside = (r) => r.left >= clip.x - 1 && r.top >= clip.y - 1 && r.right <= clip.x + clip.width + 1 && r.bottom <= clip.y + clip.height + 1;
    const marked = list.map((name) => {
        if (name.startsWith("in: ") || name.includes(":has-text(")) return null;
        const [, , css] = name.match(/^(?:(first|last): )?(.*)$/s), all = [...document.querySelectorAll(css)].filter(seen);
        const e = name.startsWith("last: ") ? all.at(-1) : all[0];
        return e ? labelled(e) || null : null;
    });
    const others = [];
    const add = (e) => {
        if (!e) return;
        const range = document.createRange(); range.selectNodeContents(e);
        let r = e.matches("button, .btn, .nav-link") ? e.getBoundingClientRect() : range.getBoundingClientRect();
        const text = clean(own(e)), top = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
        if (!good(text) || !inside(r) || !top || !(e.contains(top) || top.contains(e)) || others.some((o) => o.text === text)) return;
        others.push({ text, x: r.left - 4, y: r.top - 4, r: r.right + 4, b: r.bottom + 4 });
    };
    const root = [...document.querySelectorAll(".modal.show, .modal.d-block, .o_dialog")].filter(seen).at(-1) || document;
    add(first(root === document ? ".o_last_breadcrumb_item, .o_breadcrumb .active, #wrap h1, h1" : ".modal-title, h4", root));
    for (const sel of [".o_statusbar_buttons .btn-primary, .modal-footer .btn-primary, .o_control_panel_main_buttons .btn-primary",
        ".o_notebook .nav-link.active", ".o_form_label:not(.o_form_label_empty)", ".o_setting_box .o_form_label", "thead th[data-name]", ".btn-primary", "h2, h3", "label"])
        for (const e of [...root.querySelectorAll(sel)].filter(seen).slice(0, 6)) add(e);
    return { marked, others };
}, { list: selectors, clip });

let member;
const guests = {}, answered = [];
async function shot(s) {
    member = member || page;
    if (s.guest === "new") { delete guests[true]; s.guest = true; } // another visitor who has not been on the site yet
    if (s.guest && !guests[s.guest]) { // true: a visitor who is not signed in, a login: a customer with portal access
        const other = await browser.newContext(options);
        other.on("console", (m) => m.type() === "error" && trouble.push(m.text()));
        other.on("weberror", (e) => trouble.push(String(e.error()?.stack || e.error())));
        other.setDefaultTimeout(90000);
        const guest = guests[s.guest] = await other.newPage();
        await guest.clock.install({ time: new Date(conf.now) });
        if (s.guest !== true) {
            await guest.goto(conf.url + "/web/login");
            await guest.fill("#login", s.guest);
            await guest.fill("#password", conf.password);
            await guest.click(".oe_login_form button[type=submit]");
            await guest.waitForURL((url) => !url.pathname.startsWith("/web/login"));
        }
    }
    page = s.guest ? guests[s.guest] : member;
    await page.setViewportSize({ width: s.width || 1440, height: s.height || 1000 });
    if (held) { await member.keyboard.up(held); held = null; }
    // Methods that would ask a service on the internet are answered here, before the call reaches the program.
    for (const call of answered.splice(0)) await context.unroute(call);
    for (const [call, result] of Object.entries(s.answers || {})) {
        const address = new RegExp(`${call[0] === "/" ? "" : "/web/dataset/call_kw/"}${call.replaceAll(".", "\\.")}$`); // model/method, or an address
        await context.route(address, (route) => route.fulfill({ json: { jsonrpc: "2.0", id: route.request().postDataJSON().id, result } }));
        answered.push(address);
    }
    // A blank page in between drops the state of the previous picture.
    await page.goto("about:blank");
    // Forms that are not in a menu open under the app that was used last.
    if (s.app) await context.addInitScript((id) => { try { sessionStorage.setItem("menu_id", id); } catch { /* about:blank */ } }, s.app);
    if (s.pos) { // The till keeps its orders in the browser. Every picture starts with an empty one.
        await page.goto(conf.url + "/web/static/img/logo2.png");
        await page.evaluate(async () => { for (const { name } of await indexedDB.databases()) await new Promise((done) => {
            const request = indexedDB.deleteDatabase(name); request.onsuccess = request.onerror = request.onblocked = done; }); });
    }
    await page.goto(s.path.startsWith("file:") ? s.path : conf.url + s.path);
    await page.waitForSelector(s.ready || ".o_action_manager .o_view_controller, .o_action_manager .o_form_view, .o_action_manager .o-mail-Discuss-content, #wrapwrap, .modal .o_form_view",
        { timeout: s.ready ? 90000 : 45000 }); // the website editor takes long to start
    await settle(page);
    for (const step of s.do || []) await act(step);
    // Everything in the crop (or the mark, in a full window) has to fit into the window, inner scroll areas included.
    const target = (s.crop || s.highlight || [])[0];
    if (target?.startsWith("in: ")) await page.frameLocator("iframe.o_iframe").locator(target.slice(4).replace(/^(first|last): /, "")).first().scrollIntoViewIfNeeded();
    else if (target) await page.locator(target.replace(/^(first|last): /, ""))[target.startsWith("last: ") ? "last" : "first"]().evaluate((e) => {
        e = e.closest(".o_setting_box") || e;
        const box = e.getBoundingClientRect();
        if (box.top < 0 || box.bottom > innerHeight - 180) e.scrollIntoView({ block: "center" });
    }, undefined, { timeout: 4000 });
    // The settings page is the crop as a whole and scrolls inside: bring the marked setting into it.
    if (s.crop?.[0] === ".o_action_manager" && s.highlight && !/^(in|last): /.test(s.highlight[0]))
        await page.locator(s.highlight[0].replace(/^first: /, "")).first().evaluate((e) => {
            const box = e.getBoundingClientRect();
            if (box.top < 0 || box.bottom > innerHeight - 180) (e.closest(".o_setting_box") || e).scrollIntoView({ block: "center" });
        }, undefined, { timeout: 4000 });
    // The theme styles a list in a form like a text field as soon as a line holds a text box (a section, a
    // long description), and that cuts off the heading of the list. To be removed when the theme is corrected.
    await page.addStyleTag({ content: ".o_field_widget:has(.o_list_renderer) { overflow: visible !important; background: none !important; }" });
    // In developer mode the user menu shows the name of the test database.
    await page.addStyleTag({ content: ".o_user_menu mark { display: none !important; }" });
    // Links that the browser builds itself hold the address of the test server.
    await page.evaluate(() => {
        const own = "https://erp.eyssen.example";
        document.querySelectorAll("input").forEach((e) => {
            if (e.value.startsWith(location.origin)) e.value = e.value.replace(location.origin, own);
        });
        const texts = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
        while (texts.nextNode()) {
            const text = texts.currentNode;
            if (text.data.includes(location.origin)) text.data = text.data.replaceAll(location.origin, own);
        }
    });
    if (s.hide) await page.addStyleTag({ content: `${s.hide} { display: none !important; }` });
    // A tooltip is open only as long as the mouse stays where it is, so the mouse also stays after a last step `hover`.
    const tooltip = s.do?.at(-1)?.hover || (s.do?.some((d) => d.hover) && s.highlight?.some((m) => m.includes(".o_popover")));
    if (s.full || !s.crop) { // the whole window, menu included
        if (!tooltip) await page.mouse.move(0, 0);
        await page.waitForTimeout(200);
        const marks = s.highlight ? await boxes(s.highlight) : [];
        const { width, height } = page.viewportSize();
        const areas = await regions(s.highlight || [], { x: 0, y: 0, width, height }).catch(() => null);
        await page.screenshot({ path: s.out, caret: "hide", animations: "disabled" });
        return { areas, marks: marks.map((m) => ({ x: m.x, y: m.y, r: Math.min(m.r, width - 6), b: Math.min(m.b, height - 6) })) };
    }
    // The bar with the apps floats over the page and would lie across a cut-out.
    await page.addStyleTag({ content: ".eyssen_appsbar_panel { visibility: hidden !important; }" });
    let area = await boxes(s.crop);
    const bottom = Math.max(...area.map((a) => a.b)), top = Math.min(...area.map((a) => a.y));
    if (bottom > 1000 || top < 0) {
        await page.setViewportSize({ width: s.width || 1440, height: Math.min(4000, Math.ceil(1000 + bottom - Math.min(0, top))) });
        await settle(page);
        area = await boxes(s.crop);
    }
    const pad = s.pad ?? 8, win = page.viewportSize();
    const x = Math.max(0, Math.min(...area.map((a) => a.x)) - pad), y = Math.max(0, Math.min(...area.map((a) => a.y)) - pad);
    const r = Math.min(win.width, Math.max(...area.map((a) => a.r)) + pad), b = Math.min(win.height, Math.max(...area.map((a) => a.b)) + pad);
    // The marks are drawn later (lib/mark.py), only their place in the picture is noted here.
    const marks = (s.highlight ? await boxes(s.highlight) : []).map((m) => ({ x: m.x - x, y: m.y - y, r: m.r - x, b: m.b - y }));
    // No blinking caret and no hover effect in the picture.
    if (!tooltip) await page.mouse.move(0, 0);
    const areas = await regions(s.highlight || [], { x, y, width: r - x, height: b - y }).catch(() => null);
    for (const o of areas?.others || []) { o.x -= x; o.r -= x; o.y -= y; o.b -= y; }
    await page.screenshot({ path: s.out, caret: "hide", animations: "disabled", clip: { x, y, width: r - x, height: b - y } });
    return { areas, marks };
}

const commands = {
    shot,
    ui: async (s) => { await page.goto(conf.url + s.path); await settle(page); for (const step of s.do) await act(step); },
    clock: async (s) => page.clock.setSystemTime(new Date(s.now)),
};
(async () => {
    const say = (o) => process.stdout.write(JSON.stringify(o) + "\n");
    try { await start(); say({ ok: true }); } catch (e) { say({ error: String(e) }); process.exit(1); }
    for await (const line of readline.createInterface({ input: process.stdin })) {
        const [name, arg] = JSON.parse(line);
        try { say({ ok: true, ...(await commands[name](arg)) }); } catch (e) {
            if (arg.out) await page.screenshot({ path: arg.out + ".failed.png", scale: "css" }).catch(() => {});
            // What the program itself says went wrong.
            if (arg.guest || await page.locator(".o_error_dialog").count()) e = `${e.message || e}`.split("\n")[0] + "\n" + trouble.slice(-2).join(" / ").replace(/\n\s*/g, " / ").slice(0, 2500);
            say({ error: String(e.message || e).split("\n").slice(0, 4).join(" | ") });
        }
    }
    await browser.close();
})();
