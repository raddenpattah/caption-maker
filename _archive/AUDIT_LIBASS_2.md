# Audit Libass 2

## 1. Library, versi, dan lokasi worker/.wasm yang dipakai app utama

Perintah: `ls -R src\vendor`

```text
    Directory: E:\Projects\caption-maker\src\vendor


Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d-----        11/28/2026   9:49 AM                libass-wasm


    Directory: E:\Projects\caption-maker\src\vendor\libass-wasm


Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a----        10/26/1985   3:15 PM          48917 COPYRIGHT
-a----        10/26/1985   3:15 PM         145972 default.woff2
-a----        10/26/1985   3:15 PM           1101 LICENSE
-a----        10/26/1985   3:15 PM          11865 README.md
-a----        10/26/1985   3:15 PM        4811290 subtitles-octopus-worker-legacy.js
-a----        10/26/1985   3:15 PM         413023 subtitles-octopus-worker.js
-a----        10/26/1985   3:15 PM        2280979 subtitles-octopus-worker.wasm
-a----        10/26/1985   3:15 PM          95883 subtitles-octopus.js
```

Perintah: `ls -R src\poc\libass-wasm-preview\vendor`

```text
    Directory: E:\Projects\caption-maker\src\poc\libass-wasm-preview\vendor


Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d-----        11/24/2026   3:32 PM                jellyfin-4.2.4


    Directory: E:\Projects\caption-maker\src\poc\libass-wasm-preview\vendor\jellyfin-4.2.4


Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a----        10/26/1985   3:15 PM          48917 COPYRIGHT
-a----        10/26/1985   3:15 PM         145972 default.woff2
-a----        10/26/1985   3:15 PM           1101 LICENSE
-a----        10/26/1985   3:15 PM          11865 README.md
-a----        10/26/1985   3:15 PM        4811290 subtitles-octopus-worker-legacy.js
-a----        10/26/1985   3:15 PM         413023 subtitles-octopus-worker.js
-a----        10/26/1985   3:15 PM        2280979 subtitles-octopus-worker.wasm
-a----        10/26/1985   3:15 PM          95883 subtitles-octopus.js
```

Perintah:
```powershell
$a = Get-ChildItem src\vendor -File -Recurse | ForEach-Object { [pscustomobject]@{ Name = $_.Name; Hash = (Get-FileHash $_.FullName -Algorithm SHA256).Hash } } | Sort-Object Name; $b = Get-ChildItem src\poc\libass-wasm-preview\vendor -File -Recurse | ForEach-Object { [pscustomobject]@{ Name = $_.Name; Hash = (Get-FileHash $_.FullName -Algorithm SHA256).Hash } } | Sort-Object Name; $diff = Compare-Object $a $b -Property Name,Hash; if (!$diff) { 'same=True'; $a | ForEach-Object { '{0}: identical' -f $_.Name } } else { 'same=False'; $diff }
```

```text
same=True
COPYRIGHT: identical
default.woff2: identical
LICENSE: identical
README.md: identical
subtitles-octopus.js: identical
subtitles-octopus-worker.js: identical
subtitles-octopus-worker.wasm: identical
subtitles-octopus-worker-legacy.js: identical
```

Perintah: `rg -n "vendor|SubtitlesOctopus|subtitles-octopus" src\index.html src\js\preview.js src\poc\libass-wasm-preview\index.html src\poc\libass-wasm-preview\poc.js`

```text
src/index.html:9:    <script src="./vendor/libass-wasm/subtitles-octopus.js"></script>
src/js/preview.js:402:      if (typeof window.SubtitlesOctopus !== "function") {
src/js/preview.js:403:        throw new Error("SubtitlesOctopus belum dimuat. Cek <script> libass-wasm di index.html.");
src/js/preview.js:406:      const workerUrl = new URL("../vendor/libass-wasm/subtitles-octopus-worker.js", import.meta.url).href;
src/js/preview.js:407:      const legacyWorkerUrl = new URL("../vendor/libass-wasm/subtitles-octopus-worker-legacy.js", import.meta.url).href;
src/js/preview.js:421:      libassRenderer = new window.SubtitlesOctopus({
src/poc/libass-wasm-preview/poc.js:9:  "./vendor/jellyfin-4.2.4/subtitles-octopus-worker.js",
src/poc/libass-wasm-preview/poc.js:68:    const SubtitlesOctopus = window.SubtitlesOctopus;
src/poc/libass-wasm-preview/poc.js:69:    if (typeof SubtitlesOctopus !== "function") {
src/poc/libass-wasm-preview/poc.js:70:      throw new Error("Entry point SubtitlesOctopus tidak tersedia.");
src/poc/libass-wasm-preview/poc.js:76:        renderer = new SubtitlesOctopus({
src/poc/libass-wasm-preview/index.html:44:    <script src="./vendor/jellyfin-4.2.4/subtitles-octopus.js"></script>
src/poc/libass-wasm-preview/poc.js:9:  "./vendor/jellyfin-4.2.4/subtitles-octopus-worker.js",
```

Perintah: `rg -l "http" src\js src\index.html src\vendor -g "*.{js,html}"`

```text
E:\Projects\caption-maker\src\vendor\libass-wasm\subtitles-octopus-worker.js
E:\Projects\caption-maker\src\vendor\libass-wasm\subtitles-octopus.js
E:\Projects\caption-maker\src\vendor\libass-wasm\subtitles-octopus-worker-legacy.js
```

## 2. Kode inisialisasi renderer libass di `src/js/preview.js`

Perintah: `Get-Content src\js\preview.js | Select-Object -Skip 388 -First 114`

```javascript
let libassRenderer = null;
let libassReady = false;
let libassInitPromise = null;
let currentAssContent = null;

export async function initLibassPreview(canvasId = "preview-canvas") {
  if (libassInitPromise) return libassInitPromise;

  libassInitPromise = (async () => {
    try {
      const canvas = document.getElementById(canvasId);
      if (!canvas) throw new Error("Canvas tidak ditemukan: " + canvasId);

      if (typeof window.SubtitlesOctopus !== "function") {
        throw new Error("SubtitlesOctopus belum dimuat. Cek <script> libass-wasm di index.html.");
      }

      const workerUrl = new URL("../vendor/libass-wasm/subtitles-octopus-worker.js", import.meta.url).href;
      const legacyWorkerUrl = new URL("../vendor/libass-wasm/subtitles-octopus-worker-legacy.js", import.meta.url).href;
      const fontUrl = new URL("../assets/fonts/Poppins-ExtraBold.ttf", import.meta.url).href;
      const emptyAssTrack = `[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Poppins ExtraBold,104,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,8,4,2,80,80,450,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text`;

      libassRenderer = new window.SubtitlesOctopus({
        canvas,
        workerUrl,
        legacyWorkerUrl,
        subContent: emptyAssTrack,
        fonts: [fontUrl],
        availableFonts: {
          "poppins extrabold": fontUrl,
          "poppins": fontUrl,
          "anton": fontUrl,
          "bangers": fontUrl,
        },
        onReady: () => {
          libassReady = true;
          canvas.classList.add("is-active");
          console.log("libass-wasm siap.");
          if (currentAssContent) {
            libassRenderer.setTrack(currentAssContent);
          }
        },
        onError: (err) => {
          console.error("libass-wasm error:", err);
          libassReady = false;
          canvas.classList.remove("is-active");
        },
      });

      return libassRenderer;
    } catch (err) {
      console.error("Gagal inisialisasi libass-wasm:", err);
      libassReady = false;
      throw err;
    }
  })();

  return libassInitPromise;
}

export function isLibassReady() {
  return libassReady;
}

export function setAssContent(assText) {
  currentAssContent = assText;
  if (!libassRenderer || !libassReady) return;
  try {
    libassRenderer.setTrack(assText);
  } catch (err) {
    console.error("Gagal setSubtitles:", err);
  }
}

export function setCurrentTime(seconds) {
  if (!libassRenderer || !libassReady) return;
  try {
    libassRenderer.setCurrentTime(seconds);
  } catch (err) {
    // Abaikan error kecil saat transisi
  }
}

export function resizeLibassCanvas(width, height) {
  const canvas = document.getElementById("preview-canvas");
  if (!canvas) return;
  if (canvas.width !== width || canvas.height !== height) {
    canvas.width = width;
    canvas.height = height;
    if (libassRenderer && libassRenderer.resize) {
      try { libassRenderer.resize(width, height, 0); } catch (e) {}
    }
  }
}

export function disposeLibass() {
  if (libassRenderer && libassRenderer.dispose) {
    try { libassRenderer.dispose(); } catch (e) {}
  }
  libassRenderer = null;
  libassReady = false;
  libassInitPromise = null;
  currentAssContent = null;
}
```

## 3. Font renderer dan `Fontname` ASS

Perintah: `Get-ChildItem src\assets\fonts -File | Select-Object Name,Length`

```text
Name                  Length
----                  ------
Anton-OFL.txt           4391
Anton-Regular.ttf     170812
Bangers-OFL.txt         4388
Bangers-Regular.ttf    93148
OFL.txt                13256
Poppins-Bold.ttf      155996
Poppins-ExtraBold.ttf 154836
Poppins-OFL.txt         4385
```

Perintah:
`Get-Content caption-core\presets\baris-neon-mint.json | Select-Object -First 8`

```json
{
  "id": "baris-neon-mint",
  "name": "Baris Neon Mint",
  "category": "baris_bergaya",
  "font": { "family": "Poppins ExtraBold", "file": "Poppins-ExtraBold.ttf", "size": 72, "bold": false, "italic": false, "uppercase": true, "letter_spacing": 2 },
  "colors": { "text": "#5CFFC0", "highlight": "#FFFFFF", "outline": "#003820", "shadow": "#00000000" },
  "outline": 6, "shadow": 0, "blur": 0,
```

Perintah:
`Get-Content caption-core\presets\kata-kotak-merah.json | Select-Object -First 9`

```json
{
  "id": "kata-kotak-merah",
  "name": "Kata Kotak Merah",
  "category": "kata_per_kata",
  "font": {
    "family": "Poppins ExtraBold",
    "file": "Poppins-ExtraBold.ttf",
    "size": 88,
    "bold": false,
```

Perintah: `Get-Content caption-core\src\preset_render.rs | Select-Object -Skip 138 -First 32`

```rust
/// Gaya global dari preset (dipakai di baris Style).
fn build_style_line(preset: &StylePreset, geom: &VideoGeometry) -> String {
    let scale = geom.scale();
    let font_size = (f64::from(preset.font.size) * scale).round() as u32;
    let outline = (f64::from(preset.outline) * scale).round() as u32;
    let shadow = (f64::from(preset.shadow) * scale).round() as u32;
    let margin_v = if geom.is_portrait() {
        (f64::from(preset.margin_v) * scale).round() as u32
    } else {
        (f64::from(geom.height) * 0.08).round() as u32
    };
    let margin_lr = (f64::from(preset.margin_lr) * scale).round() as u32;
    let primary = ass_color_from_hex(&preset.colors.text).unwrap_or("&H00FFFFFF&".into());
    let secondary = primary.clone();
    let (border_style, outline_color, outline_thickness) = if let Some(b) = &preset.box_ {
        let c = ass_color_from_hex(&b.color).unwrap_or("&H00000000&".into());
        (3u32, c, (f64::from(b.padding) * scale).round() as u32)
    } else {
        let c = ass_color_from_hex(&preset.colors.outline).unwrap_or("&H00000000&".into());
        (1u32, c, outline)
    };
    let back = ass_color_from_hex(&preset.colors.shadow).unwrap_or("&H80000000&".into());
    let bold = if preset.font.bold { -1 } else { 0 };
    let italic = if preset.font.italic { -1 } else { 0 };
    let spacing = (f64::from(preset.font.letter_spacing) * scale).round() as i32;
    format!(
        "Style: Default,{},{},{},{},{},{},{bold},{italic},0,0,100,100,{spacing},0,{border_style},{outline_thickness},{shadow},{},{},{},{},1",
        preset.font.family,
        font_size,
        primary,
        secondary,
        outline_color,
```

## 4. Sinkronisasi waktu dan resize canvas

Perintah:
`rg -n 'addEventListener\("(timeupdate|seeking|seeked|pause|play|ratechange|ended)"' src\js\main.js`

```text
E:\Projects\caption-maker\src\js\main.js:1581:  mediaElement.addEventListener("timeupdate", onMediaTimeUpdate);
E:\Projects\caption-maker\src\js\main.js:1582:  mediaElement.addEventListener("play", () => {
E:\Projects\caption-maker\src\js\main.js:1586:  mediaElement.addEventListener("pause", () => {
E:\Projects\caption-maker\src\js\main.js:1591:  mediaElement.addEventListener("ended", () => {
```

Perintah: `Get-Content src\js\main.js | Select-Object -Skip 1572 -First 24`

```javascript
for (const mediaElement of [video, audio]) {
  mediaElement.addEventListener("loadedmetadata", () => {
    if (mediaElement.tagName === "VIDEO") {
      updateStageAspectRatio(mediaElement);
    }
    updateMediaDuration(mediaElement);
  });
  mediaElement.addEventListener("durationchange", () => updateMediaDuration(mediaElement));
  mediaElement.addEventListener("timeupdate", onMediaTimeUpdate);
  mediaElement.addEventListener("play", () => {
    state.update({ isPlaying: true });
    updatePlayButton(true);
  });
  mediaElement.addEventListener("pause", () => {
    if (rowPlayback?.media === mediaElement) stopRowPlayback();
    state.update({ isPlaying: false });
    updatePlayButton(false);
  });
  mediaElement.addEventListener("ended", () => {
    if (rowPlayback?.media === mediaElement) stopRowPlayback();
    state.update({ isPlaying: false });
    updatePlayButton(false);
  });
  mediaElement.addEventListener("error", () => {
```

Perintah: `rg -n 'addEventListener\("(seeking|seeked|ratechange)"' src\js\main.js`

```text
no matches
```

Perintah: `Get-Content src\js\main.js | Select-Object -Skip 548 -First 15`

```javascript
function onMediaTimeUpdate() {
  const element = currentMediaElement();
  if (!element) return;
  const currentMs = Math.round(element.currentTime * 1000);
  state.update({ currentMs });
  updateClock(currentMs);
  // Sinkronisasi waktu dengan libass-wasm
  if (isLibassReady()) {
    setCurrentTime(currentMs / 1000);
  }
}

function pauseInternalTimer() {
```

Perintah: `Get-Content src\js\main.js | Select-Object -Skip 444 -First 14`

```javascript
function seekActiveMedia(offsetSeconds) {
  const element = currentMediaElement();
  if (!element || element.readyState < 1 || !Number.isFinite(element.currentTime)) return;

  stopRowPlayback();
  const duration = Number.isFinite(element.duration) ? element.duration : Number.POSITIVE_INFINITY;
  const nextTime = Math.max(0, Math.min(duration, element.currentTime + offsetSeconds));
  element.currentTime = nextTime;
  const currentMs = Math.round(nextTime * 1000);
  state.update({ currentMs });
  updateClock(currentMs);
}

function stepVideoFrame(direction) {
```

Perintah: `Get-Content src\js\main.js | Select-Object -Skip 1625 -First 17`

```javascript
byId("seek-slider").addEventListener("input", (event) => {
  stopRowPlayback();
  const currentMs = Math.round(Number(event.target.value) * 1000);
  const element = currentMediaElement();
  if (element) element.currentTime = currentMs / 1000;
  state.update({ currentMs });
  updateClock(currentMs);
});

previewStage.addEventListener("pointerdown", beginCaptionDrag);
previewStage.addEventListener("pointermove", moveCaptionDrag);
previewStage.addEventListener("pointerup", endCaptionDrag);
previewStage.addEventListener("pointercancel", endCaptionDrag);
```

Perintah: `rg -n "observePreviewStageResize|resizeLibassCanvas" src\js`

```text
E:\Projects\caption-maker\src\js\preview.js:482:export function resizeLibassCanvas(width, height) {
E:\Projects\caption-maker\src\js\main.js:25:  resizeLibassCanvas,
E:\Projects\caption-maker\src\js\main.js:421:function observePreviewStageResize() {
E:\Projects\caption-maker\src\js\main.js:1672:observePreviewStageResize();
```

Perintah: `Get-Content src\js\main.js | Select-Object -Skip 418 -First 12`

```javascript
function observePreviewStageResize() {
  if (previewStageResizeObserver) return;
  previewStageResizeObserver = new ResizeObserver(() => {
    if (!burnedPreviewActive && selectedPreset()) renderPreviewText();
  });
  previewStageResizeObserver.observe(byId("preview-stage"));
}

function updateClock(milliseconds) {
```

## 5. Kondisi fallback CSS dan pemakaian libass

Perintah: `Get-Content src\js\main.js | Select-Object -Skip 249 -First 76`

```javascript
function currentMediaElement() {
  if (burnedPreviewActive) return video;
  const media = state.get().media;
  return media?.kind === "video" ? video : media?.kind === "audio" ? audio : null;
}

function renderPreviewText() {
  if (burnedPreviewActive) {
    previewSubtitle.hidden = true;
    return;
  }

  const { words, currentMs, settings } = state.get();
  const preset = selectedPreset();
  const font = preset?.font;
  const fontKey = font ? `${preset.id}:${font.size}px "${font.family}"` : null;
  if (fontKey && loadedPreviewFontKey !== fontKey) {
    if (pendingPreviewFontKey !== fontKey) {
      const fontLoad = loadPreviewFont(preset);
      pendingPreviewFontKey = fontKey;
      pendingPreviewFont = fontLoad;
      fontLoad.then(
        () => {
          if (pendingPreviewFont !== fontLoad || pendingPreviewFontKey !== fontKey) return;
          pendingPreviewFont = null;
          pendingPreviewFontKey = null;
          loadedPreviewFontKey = fontKey;
          if (!burnedPreviewActive && selectedPreset()?.id === preset.id) {
            renderPreviewText();
          }
        },
        (error) => {
          console.error("Gagal memuat font pratinjau:", error);
          if (pendingPreviewFont !== fontLoad || pendingPreviewFontKey !== fontKey) return;
          pendingPreviewFont = null;
          pendingPreviewFontKey = null;
          loadedPreviewFontKey = fontKey;
          if (!burnedPreviewActive && selectedPreset()?.id === preset.id) {
            renderPreviewText();
          }
        },
      );
    }
    return;
  }

  const hasActiveGroup = renderPreview(previewSubtitle, words, currentMs, {
    ...settings,
    preset,
    wordsPerLine: effectiveWordsPerLine(),
    captionPosition: preset ? captionPositions.get(preset.id) ?? null : null,
  });
  if (hasActiveGroup && preset) syncRenderedCaptionPosition(preset, settings);
  if (!hasActiveGroup) {
    const placeholder = document.createElement("span");
    placeholder.className = "preview-placeholder";
    placeholder.textContent = words.length
      ? "Putar atau geser waktu untuk melihat subtitle"
      : "Pratinjau subtitle akan tampil di sini";
    previewSubtitle.append(placeholder);
  }
}

function getPreviewVideoBounds() {
```

Perintah: `Get-Content src\js\main.js | Select-Object -Skip 53 -First 28`

```javascript
// Render ASS dari backend dan kirim ke libass-wasm
async function renderAssForLibass(words) {
  if (!words || words.length === 0) return;
  const preset = selectedPreset();
  if (!preset) return;
  try {
    const result = await invoke("render_ass_from_words", {
      req: {
        words: words.map((w) => ({
          text: w.text,
          start_ms: w.start_ms,
          end_ms: w.end_ms,
        })),
        preset_id: preset.id,
        width: 1080,
        height: 1920,
        words_per_line: effectiveWordsPerLine(),
        caption_position: null,
      },
    });
    if (result?.ass) {
      setAssContent(result.ass);
    }
  } catch (err) {
    console.warn("[main] Gagal generate ASS untuk libass:", err);
  }
}
```

Perintah: `Get-Content src\js\main.js | Select-Object -Skip 914 -First 13`

```javascript
      originalWords: resetWords(words),
      edited: false,
      generated: true});
    renderPreviewText();
    // Update libass-wasm saat transkripsi selesai
    if (isLibassReady()) {
      renderAssForLibass(words).catch((err) =>
        console.warn("[main] Gagal render ASS ke libass:", err),
      );
    }
    renderWordEditor();
    updatePreviewTag();
    updateAvailability();
```

Perintah: `Get-Content src\css\app.css | Select-Object -Skip 1572 -First 22`

```css
/* ---------- Canvas overlay untuk libass-wasm ---------- */
.preview-canvas {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  z-index: 5;
  display: none; /* disembunyikan sampai libass-wasm siap */
}

.preview-canvas.is-active {
  display: block;
}

/* Sembunyikan CSS subtitle saat canvas aktif */
.preview-canvas.is-active ~ #preview-subtitle {
  display: none;
}
```

Perintah:
`Get-Content src\js\main.js | Select-Object -Skip 1679 -First 10`

```javascript
loadModels();
loadPresets();

// Inisialisasi libass-wasm untuk preview (fallback ke CSS jika gagal)
initLibassPreview()
  .then(() => console.log('[main] libass-wasm siap untuk preview'))
  .catch((err) => console.warn('[main] libass-wasm gagal, fallback ke CSS:', err));
```

## 6. THIRD_PARTY_NOTICES.md

Perintah:
`Select-String -Path THIRD_PARTY_NOTICES.md -Pattern 'JavascriptSubtitlesOctopus|SubtitlesOctopus|Jellyfin|Brotli|Expat|FreeType|FriBidi|fontconfig|HarfBuzz|libass'`

```text
29:- Lisensi: **GPL v3** (karena `--enable-gpl --enable-libx264 --enable-libass`)
```

Perintah:
`Select-String -Path THIRD_PARTY_NOTICES.md -Pattern 'JavascriptSubtitlesOctopus|SubtitlesOctopus|Jellyfin|Brotli|Expat|FreeType|FriBidi|fontconfig|HarfBuzz'`

```text
belum ada
```

Perintah: `Get-Content src\vendor\libass-wasm\COPYRIGHT | Select-Object -First 18`

```text
# The following lists all copyright notices and licenses for the
# work contained in JavascriptSubtitlesOctopus per project.

# Project: subtitlesoctopus
License: Expat
Copyright: 2017-2021 JavascriptSubtitlesOctopus contributors

# Project: brotli
License: Expat
Copyright: 2009, 2010, 2013-2016 by the Brotli Authors
  2010 Google Inc.
  2013 Google Inc.
  2014 Google Inc.
  2015 Google Inc.
  2015 The Chromium Authors.
  2016 Google Inc.
  2017 Google Inc.
```

Perintah: `rg -n "# Project:|^License:" src\vendor\libass-wasm\COPYRIGHT`

```text
4:# Project: subtitlesoctopus
5:License: Expat
8:# Project: brotli
9:License: Expat
20:# Project: expat
21:License: Expat
109:# Project: freetype
110:License: BSL-1.0
113:License: Expat
130:License: FTL
202:License: Zlib
205:License: public-domain
208:# Project: fribidi
209:License: LGPL-2.1+
224:# Project: fontconfig
225:License: Expat
228:License: MIT~old
233:License: NTP~disclaimer
263:License: public-domain
271:# Project: harfbuzz
272:License: MIT~old
301:License: NTP~disclaimer
305:# Project: libass
306:License: BSD-2-clause
310:License: ISC
335:License: NTP
340:License: public-domain
356:License: BSD-2-clause
379:License: Expat
399:License: FTL
405:License: ISC
418:License: MIT~old
437:License: NTP
446:License: NTP~disclaimer
465:License: Zlib
482:License: BSL-1
507:License: LGPL-2.1
```

## 7. Working-tree diff

Perintah: `git diff --stat`

```text
warning: in the working copy of 'src/css/app.css', CRLF will be replaced by LF the next time Git touches it
warning: in the working copy of 'src/index.html', CRLF will be replaced by LF the next time Git touches it
warning: in the working copy of 'src/js/main.js', CRLF will be replaced by LF the next time Git touches it
warning: in the working copy of 'src/js/preview.js', CRLF will be replaced by LF the next time Git touches it
 src/css/app.css                         |  21 ++++++
 src/index.html                          |   2 +
 src/js/main.js                          |  51 +++++++++++++-
 src/js/preview.js                       | 121 ++++++++++++++++++++++++++++++++
 src/poc/libass-wasm-preview/fixture.ass |   4 +-
 5 files changed, 197 insertions(+), 2 deletions(-)
```

Perintah: `git diff -- src\js\preview.js`

```diff
warning: in the working copy of 'src/js/preview.js', CRLF will be replaced by LF the next time Git touches it
diff --git a/src/js/preview.js b/src/js/preview.js
index dbd37f4..eb53c80 100644
--- a/src/js/preview.js
+++ b/src/js/preview.js
@@ -379,3 +379,124 @@ export function renderPreview(container, words, currentMs, settings) {
 
 
 
+
+// ============================================================
+// libass-wasm Preview Renderer (POC Integration)
+// ============================================================
+// Renderer ini menggunakan libass-wasm (Jellyfin) untuk menampilkan
+// subtitle ASS secara akurat. Fallback ke CSS jika wasm gagal load.
+
+let libassRenderer = null;
+let libassReady = false;
+let libassInitPromise = null;
+let currentAssContent = null;
+
+export async function initLibassPreview(canvasId = "preview-canvas") {
+  if (libassInitPromise) return libassInitPromise;
+
+  libassInitPromise = (async () => {
+    try {
+      const canvas = document.getElementById(canvasId);
+      if (!canvas) throw new Error("Canvas tidak ditemukan: " + canvasId);
+
+      if (typeof window.SubtitlesOctopus !== "function") {
+        throw new Error("SubtitlesOctopus belum dimuat. Cek <script> libass-wasm di index.html.");
+      }
+
+      const workerUrl = new URL("../vendor/libass-wasm/subtitles-octopus-worker.js", import.meta.url).href;
+      const legacyWorkerUrl = new URL("../vendor/libass-wasm/subtitles-octopus-worker-legacy.js", import.meta.url).href;
+      const fontUrl = new URL("../assets/fonts/Poppins-ExtraBold.ttf", import.meta.url).href;
+      const emptyAssTrack = `[Script Info]
+ScriptType: v4.00+
+PlayResX: 1080
+PlayResY: 1920
+
+[V4+ Styles]
+Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
+Style: Default,Poppins ExtraBold,104,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,8,4,2,80,80,450,1
+
+[Events]
+Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text`;
+
+      libassRenderer = new window.SubtitlesOctopus({
+        canvas,
+        workerUrl,
+        legacyWorkerUrl,
+        subContent: emptyAssTrack,
+        fonts: [fontUrl],
+        availableFonts: {
+          "poppins extrabold": fontUrl,
+          "poppins": fontUrl,
+          "anton": fontUrl,
+          "bangers": fontUrl,
+        },
+        onReady: () => {
+          libassReady = true;
+          canvas.classList.add("is-active");
+          console.log("libass-wasm siap.");
+          if (currentAssContent) {
+            libassRenderer.setTrack(currentAssContent);
+          }
+        },
+        onError: (err) => {
+          console.error("libass-wasm error:", err);
+          libassReady = false;
+          canvas.classList.remove("is-active");
+        },
+      });
+
+      return libassRenderer;
+    } catch (err) {
+      console.error("Gagal inisialisasi libass-wasm:", err);
+      libassReady = false;
+      throw err;
+    }
+  })();
+
+  return libassInitPromise;
+}
+
+export function isLibassReady() {
+  return libassReady;
+}
+
+export function setAssContent(assText) {
+  currentAssContent = assText;
+  if (!libassRenderer || !libassReady) return;
+  try {
+    libassRenderer.setTrack(assText);
+  } catch (err) {
+    console.error("Gagal setSubtitles:", err);
+  }
+}
+
+export function setCurrentTime(seconds) {
+  if (!libassRenderer || !libassReady) return;
+  try {
+    libassRenderer.setCurrentTime(seconds);
+  } catch (err) {
+    // Abaikan error kecil saat transisi
+  }
+}
+
+export function resizeLibassCanvas(width, height) {
+  const canvas = document.getElementById("preview-canvas");
+  if (!canvas) return;
+  if (canvas.width !== width || canvas.height !== height) {
+    canvas.width = width;
+    canvas.height = height;
+    if (libassRenderer && libassRenderer.resize) {
+      try { libassRenderer.resize(width, height, 0); } catch (e) {}
+    }
+  }
+}
+
+export function disposeLibass() {
+  if (libassRenderer && libassRenderer.dispose) {
+    try { libassRenderer.dispose(); } catch (e) {}
+  }
+  libassRenderer = null;
+  libassReady = false;
+  libassInitPromise = null;
+  currentAssContent = null;
+}
\ No newline at end of file
```

## Tidak bisa dijalankan / tidak diverifikasi

```text
Tidak ada perintah inspeksi yang gagal.
Perilaku runtime renderer, worker, dan WASM tidak diverifikasi; sesi ini hanya membaca file serta menjalankan perintah inspeksi, tanpa menjalankan atau membuka aplikasi.
```
