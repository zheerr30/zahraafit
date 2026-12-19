# ZahraaFit

Two things live in this repository:

- `index.html` — the ZahraaFit training program (one page, Arabic), deployed from `main`.
- `muscle-studio/` — **MUSCLE STUDIO 3D**, a 3D anatomy atlas (Next.js, React Three Fiber,
  Arabic, right-to-left). The ZahraaFit program and app embed it. It is also the owner's
  **library of 3D bodies**: whenever she asks for a picture or a video of the body, a muscle
  or an exercise's muscles, use it — do not draw a body from scratch or look for another model.

The owner writes in Arabic (Saudi dialect) and is not a programmer: answer in Arabic, in plain
words, and show her pictures of the result rather than describing it.

## The 3D library

`muscle-studio/public/models/` holds the bodies as compressed glTF (meshopt + quantization,
WebP textures). Each structure is a separate named mesh; its node `extras` carry `id`, `kind`
(unit = muscle, tendon, bone, fat, vessel, skin), `side` (l, r, m), Arabic `ar` and English
`en` names, `region` and `depth`.

| Body | Folder | Notes |
|---|---|---|
| **Écorché Male & Female** (the default, bought by the owner) | `ecorche/<female\|male>/` | sculpted, textured; real male and female shapes |
| Z-Anatomy (open, CC BY-SA 4.0) | `zanatomy/<female\|male>/` | the body used before; still under `?model=zanatomy` |

Files of the Écorché body, each with a lighter `-lite` build for phones:
`core` (muscles, tendons, cartilages, eyes, the female breast), `deep` (50 deep muscles fitted
in from Z-Anatomy), `bones`, `fat`, `vessels`, `skin`, and `skin-morph` (skin and garments with
two morph targets, 0 `thin` and 1 `overweight`, for body-shape views).

Muscle ids look like `gluteus-maximus-muscle`, `rectus-abdominis-muscle`,
`transversus-abdominis-muscle`. List them with `node tools/video.cjs --list`. A part id of a
muscle this body has as one piece resolves to it (`long-head-of-biceps-brachii` →
`biceps-brachii`: `data/exercises/aliases.ts`).

Details: `muscle-studio/docs/ECORCHE.md`.

### Rules for the model files

- The Écorché model is under a purchased licence. **Never commit or upload its original files**
  (Blender scenes, source textures) — to this repository or anywhere public. Only the
  compressed web build in `public/models/ecorche/` belongs here.
- The deep muscles come from Z-Anatomy (CC BY-SA 4.0). Where the body is shown with them, the
  credit must stay (the atlas shows it under the model; in a video, put it in the description
  or the end card): «العضلات العميقة: Z-Anatomy، CC BY-SA 4.0».
- The genital area is removed from the model on purpose, and the skin is shown with its
  garments. Keep it so.

## Pictures and videos of the body

`muscle-studio/tools/video.cjs` films the atlas itself (same body, materials, lighting and
selection colour) without its interface: it opens the atlas in a headless browser, moves the
camera frame by frame and joins the frames with ffmpeg. An output ending in `.png` gives one
picture instead.

```bash
cd muscle-studio && npm ci        # once per machine
node tools/video.cjs --muscle gluteus-maximus-muscle --sex female --out glutes.mp4
node tools/video.cjs --motion turn --sex male --seconds 6 --size 1920x1080 --out body.mp4
node tools/video.cjs --muscle transversus-abdominis-muscle --out deep.png
node tools/video.cjs --help       # every option
```

What it can show: a muscle in the selection colour (deep ones seen through the muscles over
them), either sex, a region, extra layers (`--layers bones,skin,fat,vessels`), peeled layers
(`--depth no-superficial`), an Arabic caption (the muscle's name by default). Motions: `focus`
(from the whole body in to the muscle, then a gentle swing), `turn` (one full turn), `swing`.
Default size is 1080×1920 (upright, for phones).

Without a graphics card a full-quality frame takes about 5 s at 540×960 and more at full
size, so: try the shot first with `--draft --size 540x960 --fps 12` (about 1 s a frame), show
her a frame or the draft, then film the final. Write outputs to a scratch folder and send her
the file; do not commit videos unless she asks.

Longer videos (several muscles, an exercise's muscles one after another, text between shots)
are made by filming each shot with this tool and joining them with ffmpeg. For something the
tool cannot do yet (a new camera move, two muscles lit at once, the body-shape morphs), extend
the tool or drive the atlas the same way it does: the page exposes `window.__backStudioTest`
with `?e2e=1` (`store`, `cameraPose`, `setCameraPose`, `nextFrame`).

## The atlas on the web

- Preview: `https://muscle-studio-3d-preview.netlify.app/atlas/`
- Links: `?muscle=<id>` opens a muscle, `?sex=female|male` the body, `?theme=zahraafit` the
  light theme of the ZahraaFit app, `?panel=details|exercises` its panel, `?lite=1` the phone
  build, `?model=zanatomy` the previous body.

## Working here

- `cd muscle-studio`: `npm ci`, `npm run dev`, `npm test` (unit tests), `npm run typecheck`.
  End-to-end checks are the scripts in `e2e/` (they need the dev server on port 3001).
- `muscle-studio/AGENTS.md`: this Next.js version differs from older ones — read it before
  changing app code.
- Interface text is Arabic without diacritics (`python3 pipeline/strip-tashkeel.py --check`)
  and gender-neutral.
- `main` is what the ZahraaFit program and app build from. Work on a branch and merge to
  `main` only when the owner says so. Nothing about a model or a look is adopted before she
  has seen pictures of it and agreed.
