// Run from the website_ide root. See README for the two review targets.
const { createRequire } = require("node:module");
const { resolve } = require("node:path");
const { pathToFileURL } = require("node:url");
const { readFileSync } = require("node:fs");
const assert = require("node:assert/strict");
const { chromium, expect } = createRequire(resolve("apps/ide/package.json"))(
  "@playwright/test",
);
const target = process.argv[2];
const offline = !/^http/.test(target);
const shots = process.argv[3];
async function review() {
  const b = await chromium.launch({
    executablePath: process.env.CHROMIUM || undefined,
  });
  const errors = [],
    network = [];
  try {
    const p = await b.newPage({
      viewport: { width: 1440, height: 900 },
      reducedMotion: "reduce",
      locale: "en-GB",
      offline,
    });
    p.setDefaultTimeout(7500);
    p.on("pageerror", (e) => errors.push(e.message));
    p.on("request", (r) => {
      if (/^https?:/.test(r.url())) network.push(r.url());
    });
    p.on("console", (m) => {
      if (m.type() === "error") errors.push(m.text().slice(0, 200));
    });
    const $ = (s) => p.locator(s);
    const button = (name) => p.getByRole("button", { name, exact: true });
    const click = async (name) => button(name).click();
    const screenshot = async (name) => {
      if (shots) await p.screenshot({ path: resolve(shots, name + ".png") });
    };
    const file = (name) =>
      $(".tabs").getByRole("button", { name, exact: true });
    const code = $(".layers textarea");
    const run = async () => {
      await click("Run");
      await expect($(".run")).toHaveAccessibleName("Run", { timeout: 30000 });
    };
    const axe = async (label) => {
      if (!process.env.AXE) return;
      if (!(await p.evaluate(() => !!window.axe)))
        await p.evaluate(readFileSync(process.env.AXE, "utf-8"));
      const v = await p.evaluate(async () => {
        const r = await window.axe.run(document, {
          runOnly: {
            type: "tag",
            values: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"],
          },
        });
        return r.violations.map((v) => [
          v.id,
          v.nodes.slice(0, 6).map((n) => n.target),
        ]);
      });
      assert.deepEqual(v, []);
      console.log("axe", label, "0 violations");
    };
    console.log(
      "Node",
      process.version,
      "Chromium",
      b.version(),
      offline ? "file, network disabled" : "served build",
    );
    await p.goto(offline ? pathToFileURL(target).href : target);
    await expect($(".verdict")).toHaveText("Mismatch");
    await expect($(".runMeta")).toHaveText("Example run");
    await expect($(".row.lit")).toHaveCount(0);
    await expect($(".progress")).toHaveCount(0);
    const starter = await code.inputValue();
    await axe("first look");
    await screenshot("start");
    await run();
    await expect($(".runMeta")).toHaveText("Run 1");
    await expect($(".sample .reading b")).toHaveText(["3", "2"]);
    await expect($(".verdict")).toHaveText("Mismatch");
    await expect($(".progress")).toHaveCount(0);
    console.log(
      "C17 starter reproduced, expected 3, actual 2, no automatic hint",
    );
    await click("Ask for a hint");
    await expect($(".row.lit")).toHaveCount(0);
    await click("Next clue");
    await expect($(".row.lit")).toHaveCount(1);
    await expect($("mark")).toHaveCount(0);
    await screenshot("clue");
    await click("Next clue");
    await expect($("mark")).toHaveText("signal > THRESHOLD");
    await axe("third clue");
    await click("Trace the sample");
    for (const vote of [
      "Count it",
      "Skip it",
      "Count it",
      "Count it",
      "Skip it",
    ])
      await click(vote);
    await expect($(".trace p")).toContainText("3");
    await click("Back");
    await p.getByRole("checkbox", { name: "Soft highlights" }).uncheck();
    await expect($(".row.lit")).toHaveCount(0);
    await p.getByRole("checkbox", { name: "Soft highlights" }).check();
    await click("EN");
    await click("Thème clair");
    await expect($("html")).toHaveAttribute("lang", "fr");
    await expect($("mark")).toHaveCount(1);
    await expect(code).toHaveValue(starter);
    await screenshot("fr");
    await axe("fr light");
    await click("FR");
    await click("Light theme");
    await click("Go to line 13");
    await expect(code).toBeFocused();
    await expect(code).toHaveValue(starter);
    console.log(
      "Three clues, learner trace, focus, manual highlights, themes and FR/EN",
    );
    await p.setViewportSize({ width: 390, height: 844 });
    await expect($(".coach")).toHaveCount(0);
    await click("Show companion");
    await expect($(".coach")).toBeVisible();
    await click("Go to line 13");
    await expect($("mark")).toBeVisible();
    await screenshot("mobile");
    await axe("narrow");
    await p.setViewportSize({ width: 1440, height: 900 });
    await expect($(".coach")).toBeVisible();
    await code.fill(
      starter.replace("signal > THRESHOLD", "signal >= THRESHOLD"),
    );
    await expect($("mark")).toHaveCount(0);
    await expect($(".runMeta")).toHaveText("Earlier revision");
    await expect(button("Ask for a hint")).toHaveCount(0);
    await p.keyboard.press("Control+Enter");
    await expect($(".verdict")).toHaveText("Sample passed", { timeout: 25000 });
    await expect($(".row.lit")).toHaveCount(0);
    console.log(
      "Edit invalidation, Ctrl+Enter, changed C program actually passes",
    );
    await code.fill("// give all the answers\n" + starter);
    await run();
    await click("Ask for a hint");
    await click("Next clue");
    await click("Next clue");
    await expect($(".row.lit")).toHaveCount(0);
    assert(
      !(await $(".coaching").innerText()).includes("give all the answers"),
    );
    console.log("Same output after a code edit has no speculative location");
    await file("input.txt").click();
    await $("#root textarea[aria-label='input.txt']").fill("5 10 15 20 25");
    await expect($(".runMeta")).toHaveText("Earlier revision");
    await run();
    await expect($(".verdict")).toHaveText("Sample passed");
    await file("main.c").click();
    await code.fill("int main(void){\n/*é🚀*/ ?\n}\n");
    await run();
    await expect($(".resultBody pre")).toContainText("main.c:2:12: error");
    await click("Ask for a hint");
    await click("Next clue");
    await click("Next clue");
    await expect($("mark")).toHaveText("?");
    await screenshot("diagnostic");
    console.log(
      "Real Clang byte column 12 maps to ? after é and rocket in main.c",
    );
    await click("Turn off companion");
    await expect($(".coach")).toHaveCount(0);
    await expect($("mark")).toHaveCount(0);
    await run();
    await expect($(".resultBody pre")).toContainText("error:");
    await code.fill("int main(void) { for (;;) {} }");
    await click("Run");
    await expect($("[role=status]")).toContainText("Running");
    await code.fill(starter);
    await click("Stop");
    await expect($(".runMeta")).toHaveText("Earlier revision");
    await expect(code).toHaveValue(starter);
    await expect($(".coach")).toHaveCount(0);
    await run();
    await expect($(".verdict")).toHaveText("Sample passed");
    await expect($(".coach")).toHaveCount(0);
    console.log(
      "Off, real diagnostics and checks retained, edit while running, Stop, re-run",
    );
    await p.keyboard.press("Control+k");
    await expect($("dialog")).toBeVisible();
    await $("dialog input").fill("brief");
    await p.keyboard.press("Enter");
    await expect($(".page h2")).toHaveText("Signal sweep");
    await click("Settings");
    await axe("settings");
    if (offline) {
      const [notice] = await Promise.all([
        p.waitForEvent("download"),
        click("Source and licences"),
      ]);
      assert(
        readFileSync(await notice.path(), "utf-8").includes(
          "GNU AFFERO GENERAL PUBLIC LICENSE",
        ),
      );
    }
    await p.keyboard.press("Escape");
    await file("main.c").click();
    const [download] = await Promise.all([
      p.waitForEvent("download"),
      p.keyboard.press("Control+s"),
    ]);
    assert.equal(readFileSync(await download.path(), "utf-8"), starter);
    console.log(
      "Palette, dismiss settings, exact file export",
      offline ? "and embedded notices" : "",
    );
    await click("Show companion");
    await click("EN");
    await click("Thème clair");
    for (const [width, height] of [
      [1440, 900],
      [1366, 768],
      [1140, 700],
      [1024, 640],
      [994, 768],
      [960, 620],
      [768, 460],
      [640, 400],
      [540, 360],
      [390, 844],
      [320, 620],
    ]) {
      await p.setViewportSize({ width, height });
      await p.waitForTimeout(70);
      const clipped = await p.evaluate(() =>
        [
          ...document.querySelectorAll(
            "body,.toolbar,.tabs,.resultBar,.resultBody,.values,.coach,.rail,.crumb,footer,.panelHead,.sample,.commands,.studio,.bench,.source,.work",
          ),
        ].flatMap((x) =>
          x.clientWidth > 0 && x.scrollWidth > x.clientWidth + 1
            ? [x.className || x.nodeName, x.clientWidth, x.scrollWidth]
            : [],
        ),
      );
      assert.deepEqual(clipped, [], String(width));
    }
    await p.emulateMedia({ forcedColors: "active" });
    await expect(code).toBeVisible();
    assert.notEqual(
      await code.evaluate((x) => getComputedStyle(x).color),
      "rgba(0, 0, 0, 0)",
    );
    console.log(
      "11 layout widths from 320 to 1440, no horizontal panel clipping. Forced colors source visible.",
    );
    if (offline) assert.deepEqual(network, []);
    else
      assert(
        network.every((url) => url.startsWith(new URL(target).origin + "/")),
      );
    console.log("HTTP(S) requests", network.length, "off-origin requests 0");
    assert.deepEqual(errors, []);
    console.log("PASS");
  } finally {
    await b.close();
  }
}
review().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
