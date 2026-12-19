#!/usr/bin/env node
// A video (or a still picture) of the atlas's 3D body, made from the atlas itself.
//
// The atlas page is opened in a headless browser without its interface, the camera is moved
// frame by frame, every frame is saved, and ffmpeg joins the frames into an .mp4. What is
// filmed is exactly what the atlas shows: the same body, materials, lighting and selection
// colour.
//
//   node tools/video.cjs --muscle gluteus-maximus-muscle --sex female --out glutes.mp4
//   node tools/video.cjs --motion turn --sex male --seconds 6 --out body.mp4
//   node tools/video.cjs --muscle transversus-abdominis-muscle --out deep.png      (a still)
//   node tools/video.cjs --list                                                   (muscle ids)
//
// Options
//   --muscle <id>        the muscle to show (ids: --list). It takes the selection colour; a deep
//                        muscle is seen through the muscles over it. Part ids resolve to the
//                        muscle the body has (long-head-of-triceps-brachii → triceps-brachii).
//   --side l|r|m         which side of a paired muscle the camera goes to (default l)
//   --sex female|male    the body (default female)
//   --motion <name>      focus  from the whole body in to the muscle, then a gentle swing (default with --muscle)
//                        turn   one full turn around the subject (default without --muscle)
//                        swing  stays on the subject and swings from side to side
//   --seconds <n>        length (default 8)        --fps <n>   frames per second (default 24)
//   --size <w>x<h>       picture size (default 1080x1920, upright for phones; e.g. 1920x1080)
//   --region <id>        frame a region instead of the whole body: chest, back, shoulders, arms,
//                        abdomen, pelvis, thigh, adductors, legs, head-neck
//   --layers <a,b>       layers to switch on as well: bones, fat, vessels, skin
//   --depth <mode>       all (default) | no-superficial | deep — peel the muscle layers
//   --title <text>       caption at the bottom (default: the muscle's Arabic name); --no-title for none
//   --color <#hex>       selection colour (default: the body's own, deep red)
//   --theme <name>       zahraafit (cream backdrop, default) | dark
//   --model <name>       ecorche (default) | zanatomy
//   --lite               the lighter phone build of the body (faster to film, a little less detail)
//   --draft              a quick rough cut: the lighter body and the plain look (no soft shadows), several times faster
//   --distance <x>       camera distance factor on the subject (1 = as the atlas frames it; 1.3 = further)
//   --out <file>         .mp4 for a video, .png for one picture (default atlas.mp4)
//   --base <url>         an atlas that is already running (default: this starts `next dev` itself and stops it after)
//   --keep-frames        keep the frame pictures (in <out>.frames/)
//
// Needs: the project's packages (npm ci), Playwright with Chromium, and ffmpeg for videos.
// Filming is slow without a graphics card (a few seconds per frame): 8 s at 24 fps is about
// 190 frames. Use --draft with --size 720x1280 --fps 12 to try a shot, then film it properly.
const { spawn, spawnSync } = require("node:child_process");
const fs = require("node:fs");
const path = require("node:path");
const http = require("node:http");

const args = {};
for (let i = 2; i < process.argv.length; i++) {
  const a = process.argv[i];
  if (!a.startsWith("--")) continue;
  const next = process.argv[i + 1];
  if (next === undefined || next.startsWith("--")) args[a.slice(2)] = true; else { args[a.slice(2)] = next; i++; }
}
if (args.help) { console.log(fs.readFileSync(__filename, "utf8").split("\n").filter((l) => l.startsWith("//")).map((l) => l.slice(3)).join("\n")); process.exit(0); }
const fail = (m) => { console.error(`video: ${m}`); process.exit(1); };

const sex = args.sex ?? "female";
if (!["female", "male"].includes(sex)) fail("--sex is female or male");
const [W, H] = String(args.size ?? "1080x1920").split("x").map(Number);
if (!(W > 0 && H > 0) || W % 2 || H % 2) fail("--size is <width>x<height> in even numbers, e.g. 1080x1920");
const fps = Number(args.fps ?? 24), seconds = Number(args.seconds ?? 8);
const out = path.resolve(String(args.out ?? "atlas.mp4")), still = /\.png$/i.test(out);
const motion = args.motion ?? (args.muscle ? "focus" : "turn");
if (!["focus", "turn", "swing"].includes(motion)) fail("--motion is focus, turn or swing");
const ROOT = path.resolve(__dirname, "..");

const reachable = (url) => new Promise((done) => { const r = http.get(url, (res) => { res.resume(); done(res.statusCode < 500); }); r.on("error", () => done(false)); r.setTimeout(4000, () => { r.destroy(); done(false); }); });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

(async () => {
  // ── the atlas: one that runs already, or our own ──
  let base = args.base ? String(args.base).replace(/\/$/, "") : null, server = null;
  if (!base) {
    const port = 3217;
    base = `http://localhost:${port}`;
    if (!(await reachable(`${base}/atlas`))) {
      console.log("video: starting the atlas (next dev)…");
      server = spawn("npx", ["next", "dev", "-p", String(port)], { cwd: ROOT, detached: true, stdio: "ignore" });
      for (let i = 0; i < 120 && !(await reachable(`${base}/atlas`)); i++) await sleep(2000);
      if (!(await reachable(`${base}/atlas`))) { try { process.kill(-server.pid); } catch {} fail("the atlas did not start (run `npm ci` in muscle-studio first)"); }
    }
  }
  const stop = () => { if (server) { try { process.kill(-server.pid); } catch {} server = null; } };
  process.on("exit", stop);

  let chromium;
  try { ({ chromium } = require("playwright")); } catch { stop(); fail("Playwright is not installed (npm i -D playwright && npx playwright install chromium)"); }
  const browser = await chromium.launch({ args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
  const page = await (await browser.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1 })).newPage();
  page.setDefaultTimeout(600000);
  page.on("pageerror", (e) => console.error("[page]", e.message.slice(0, 200)));
  const T = (fn, a) => page.evaluate(fn, a);
  const done = async (code) => { await browser.close(); stop(); process.exit(code); };

  const theme = args.theme ?? "zahraafit";
  const q = new URLSearchParams({ e2e: "1", refine: "0", sex, model: String(args.model ?? "ecorche"), lite: args.lite || args.draft ? "1" : "0" });
  if (args.draft) q.set("hd", "0");
  if (theme === "zahraafit") q.set("theme", "zahraafit");
  await page.goto(`${base}/atlas?${q}`, { timeout: 600000 });
  await page.waitForFunction(() => window.__backStudioTest?.ready(), null, { timeout: 600000 });

  // ── the stage: only the 3D view, filling the picture ──
  await page.addStyleTag({ content: `
    nextjs-portal { display: none !important; }
    body *:not(canvas):not(:has(canvas)):not([data-video-title]):not([data-video-title] *) { display: none !important; }
    [data-video-title] { position: fixed; left: 0; right: 0; bottom: 7%; z-index: 2147483647; display: flex; justify-content: center; pointer-events: none; }
    [data-video-title] > span { font-family: inherit; font-weight: 700; font-size: ${Math.round(Math.min(W, H) * 0.052)}px; line-height: 1.3; padding: 0.35em 1em; border-radius: 0.6em; direction: rtl;
      color: ${theme === "zahraafit" ? "#050F2C" : "#ffffff"}; background: ${theme === "zahraafit" ? "rgba(255,255,255,0.82)" : "rgba(10,10,12,0.6)"}; border-bottom: 0.14em solid #E8602C; }
  ` });
  const calm = async () => { // the view is centred (no panel to keep clear of) and the camera has come to rest
    let last = "", same = 0;
    for (let i = 0; i < 120 && same < 4; i++) {
      await T(() => { const s = window.__backStudioTest.store.getState(); s.setInsets({ left: 0, right: 0, bottom: 0 }); });
      await sleep(350);
      const now = JSON.stringify(await T(() => window.__backStudioTest.cameraPos()));
      same = now === last ? same + 1 : 0;
      last = now;
    }
  };

  if (args.list) {
    await sleep(6000); // the deep muscles arrive right after the body
    const rows = await T(() => [...window.__backStudioTest.rawModel().units.values()].map((u) => [u.region, u.id, u.ar, u.depth > 1 ? "deep" : ""]));
    rows.sort((a, b) => (a[0] + a[1]).localeCompare(b[0] + b[1]));
    console.log(rows.map((r) => r.join("\t")).join("\n"));
    console.log(`\n${rows.length} muscles (${sex}). Use the id (second column) with --muscle.`);
    await done(0);
  }

  // ── what is shown ──
  await sleep(6000);
  const layers = String(args.layers ?? "").split(",").map((s) => s.trim()).filter(Boolean);
  const state = await T(([layers, depth, region, color]) => {
    const s = window.__backStudioTest.store.getState();
    const unknown = layers.filter((l) => !(l in s.layers));
    for (const l of layers) if (l in s.layers) s.setLayer(l, true);
    if (depth) s.setDepthMode(depth);
    if (color) s.setHighlightColor(color);
    s.setDock(null);
    s.focusRegion(region || null);
    s.view("front");
    return { unknown };
  }, [layers, args.depth && args.depth !== true ? String(args.depth) : null, args.region && args.region !== true ? String(args.region) : null, args.color && args.color !== true ? String(args.color) : null]);
  if (state.unknown.length) { console.error(`video: no such layer: ${state.unknown.join(", ")}`); await done(1); }
  if (layers.length) await page.waitForFunction((n) => Object.keys(window.__backStudioTest.visibleKinds()).length >= n, 2 + layers.length, { timeout: 180000 }).catch(() => {});
  await calm();
  const wide = await T(() => window.__backStudioTest.cameraPose());

  let close = wide, title = args.title && args.title !== true ? String(args.title) : null;
  if (args.muscle) {
    const picked = await T(([id, side]) => {
      const t = window.__backStudioTest, s = t.store.getState();
      s.selectUnit(id, side);
      const sel = t.store.getState().selected, unit = sel && t.rawModel().units.get(sel.id);
      if (!unit) { s.select(null); return { near: [...t.rawModel().units.keys()].filter((k) => k.includes(id.split("-")[0])).slice(0, 12) }; }
      return { id: unit.id, ar: unit.ar };
    }, [String(args.muscle), String(args.side ?? "l")]);
    if (!picked.id) { console.error(`video: no muscle "${args.muscle}" in this body.${picked.near.length ? ` Close: ${picked.near.join(", ")}.` : ""} All ids: --list`); await done(1); }
    await sleep(1500); // the muscles over a deep one fade to a ghost
    await calm();
    close = await T(() => window.__backStudioTest.cameraPose());
    if (!title && !args["no-title"]) title = picked.ar;
    console.log(`video: ${picked.id} (${picked.ar}), ${sex}`);
  }
  if (title && !args["no-title"]) await T((t) => { const d = document.createElement("div"); d.setAttribute("data-video-title", ""); const s = document.createElement("span"); s.textContent = t; d.appendChild(s); document.body.appendChild(d); }, title);

  // ── the camera's path ──
  const polar = (pose) => { const d = pose.position.map((v, i) => v - pose.target[i]); return { r: Math.hypot(d[0], d[2]), az: Math.atan2(d[0], d[2]), h: d[1], target: pose.target }; };
  const fromPolar = (p) => ({ position: [p.target[0] + Math.sin(p.az) * p.r, p.target[1] + p.h, p.target[2] + Math.cos(p.az) * p.r], target: p.target });
  const A = polar(wide), B = polar(close), far = Number(args.distance ?? 1);
  B.r *= far; B.h *= far;
  if (!args.muscle) { A.r *= far; A.h *= far; }
  const ease = (t) => t * t * (3 - 2 * t), mix = (a, b, k) => a + (b - a) * k;
  let turn = B.az - A.az; // the short way round
  while (turn > Math.PI) turn -= 2 * Math.PI;
  while (turn < -Math.PI) turn += 2 * Math.PI;
  const SWING = (22 * Math.PI) / 180, ARRIVE = 0.4;
  const poseAt = (t) => {
    if (motion === "turn") return fromPolar({ ...B, az: B.az + 2 * Math.PI * t });
    if (motion === "swing") return fromPolar({ ...B, az: B.az + SWING * Math.sin(2 * Math.PI * t) });
    if (t < ARRIVE) { const k = ease(t / ARRIVE); return fromPolar({ r: mix(A.r, B.r, k), az: A.az + turn * k, h: mix(A.h, B.h, k), target: A.target.map((v, i) => mix(v, B.target[i], k)) }); }
    return fromPolar({ ...B, az: B.az + SWING * Math.sin((2 * Math.PI * (t - ARRIVE)) / (1 - ARRIVE)) });
  };
  const shoot = async (pose, file) => {
    await T(([p, t]) => { window.__backStudioTest.store.getState().setInsets({ left: 0, right: 0, bottom: 0 }); window.__backStudioTest.setCameraPose(p, t); }, [pose.position, pose.target]);
    await T(() => window.__backStudioTest.nextFrame());
    await page.screenshot({ path: file });
  };

  fs.mkdirSync(path.dirname(out), { recursive: true });
  if (still) {
    await shoot(fromPolar(B), out);
    console.log(`video: wrote ${out}`);
    await done(0);
  }
  if (spawnSync("ffmpeg", ["-version"]).status !== 0) { console.error("video: ffmpeg is not installed"); await done(1); }
  const frames = `${out}.frames`, total = Math.max(2, Math.round(fps * seconds));
  fs.rmSync(frames, { recursive: true, force: true });
  fs.mkdirSync(frames, { recursive: true });
  const began = Date.now();
  for (let f = 0; f < total; f++) {
    await shoot(poseAt(f / total), path.join(frames, `f-${String(f).padStart(5, "0")}.png`));
    if (f === 4 || (f && f % 24 === 0)) console.log(`video: frame ${f + 1} of ${total} (about ${Math.round(((Date.now() - began) / (f + 1)) * (total - f - 1) / 1000)} s left)`);
  }
  const enc = spawnSync("ffmpeg", ["-y", "-loglevel", "error", "-framerate", String(fps), "-i", path.join(frames, "f-%05d.png"), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-movflags", "+faststart", out], { stdio: "inherit" });
  if (enc.status !== 0) { console.error(`video: ffmpeg failed; the frames are in ${frames}`); await done(1); }
  if (!args["keep-frames"]) fs.rmSync(frames, { recursive: true, force: true });
  console.log(`video: wrote ${out} (${total} frames, ${seconds} s, ${W}×${H}, ${(fs.statSync(out).size / 1e6).toFixed(1)} MB)`);
  await done(0);
})().catch((e) => { console.error("video:", e.message); process.exit(1); });
