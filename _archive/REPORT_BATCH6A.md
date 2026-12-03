# REPORT BATCH 6A

## 0. Pembacaan API libass-wasm dan urutan elemen preview-stage

File dibaca (read-only):

- `src/vendor/libass-wasm/subtitles-octopus.js`, baris 1031-1058, 1083,
  1152-1153, 1181-1205, 1228-1292, 1872-1916, 1938-1984.
- `src/index.html`, baris 72-80.

Perintah:
`rg -n 'self\.canvas = options\.canvas|self\.renderMode =|self\.dropAllAnimations =|self\.libassMemoryLimit =|self\.libassGlyphLimit =|self\.targetFps =|self\.prescaleFactor =|self\.prescaleHeightLimit =|self\.maxRenderHeight =|self\.resizeVariation =|self\.renderAhead =|self\.video = options\.video|self\.fonts =|self\.availableFonts =|self\.fallbackFont =|self\.lazyFileLoading =|self\.onReadyEvent =|options\.workerUrl|options\.legacyWorkerUrl|self\.subUrl =|self\.subContent =|self\.onErrorEvent =|self\.debug =|options\.timeOffset|options\.preMain' src\vendor\libass-wasm\subtitles-octopus.js`

```text
1031:    self.canvas = options.canvas; // HTML canvas element (optional if video specified)
1032:    self.renderMode = options.renderMode || (options.lossyRender ? 'lossy' : 'wasm-blend');
1033:    self.dropAllAnimations = options.dropAllAnimations || false;
1034:    self.libassMemoryLimit = options.libassMemoryLimit || 0;
1035:    self.libassGlyphLimit = options.libassGlyphLimit || 0;
1036:    self.targetFps = options.targetFps || 24;
1037:    self.prescaleFactor = options.prescaleFactor || 1.0;
1038:    self.prescaleHeightLimit = options.prescaleHeightLimit || 1080;
1039:    self.maxRenderHeight = options.maxRenderHeight || 0; // 0 - no limit
1040:    self.resizeVariation = options.resizeVariation || 0.2; // by how many a size can vary before it would cause clearance of prerendered buffer
1041:    self.renderAhead = options.renderAhead || 0; // how many MiB to render ahead and store; 0 to disable (approximate)
1043:    self.video = options.video; // HTML video element (optional if canvas specified)
1045:    self.fonts = options.fonts || []; // Array with links to fonts used in sub (optional)
1046:    self.availableFonts = options.availableFonts || []; // Object with all available fonts (optional). Key is font name in lower case, value is link: {"arial": "/font1.ttf"}
1047:    self.fallbackFont = options.fallbackFont || 'default.woff2'; // URL to override fallback font, for example, with a CJK one. Default fallback font is Liberation Sans (Optional)
1048:    self.lazyFileLoading = options.lazyFileLoading || false; // Load fonts in a lazy way. Requires Access-Control-Expose-Headers for Accept-Ranges, Content-Length, and Content-Encoding. If Content-Encoding is compressed, file will be fully fetched instead of just a HEAD request.
1049:    self.onReadyEvent = options.onReady; // Function called when SubtitlesOctopus is ready (optional)
1051:        self.workerUrl = options.workerUrl || 'subtitles-octopus-worker.js'; // Link to WebAssembly worker
1053:        self.workerUrl = options.legacyWorkerUrl || 'subtitles-octopus-worker-legacy.js'; // Link to non-WebAssembly worker
1055:    self.subUrl = options.subUrl; // Link to sub file (optional if subContent specified)
1056:    self.subContent = options.subContent || null; // Sub content (optional if subUrl specified)
1057:    self.onErrorEvent = options.onError; // Function called in case of critical error meaning sub wouldn't be shown and you should use alternative method (for instance it occurs if browser doesn't support web workers).
1058:    self.debug = options.debug || false; // When debug enabled, some performance info printed to console.
1083:    var _timeOffset = options.timeOffset || 0; // Time offset would be applied to currentTime from video (option)
1934:            preMain: options.preMain
```

Perintah:
`rg -n 'self\.setVideo\(options\.video\)|self\.createCanvas =|if \(self\.video\)|self\.setVideo =|self\.resize = function|self\.setCurrentTime = function|self\.setIsPaused = function|self\.setRate = function' src\vendor\libass-wasm\subtitles-octopus.js`

```text
1152:        self.setVideo(options.video);
1181:    self.createCanvas = function () {
1183:            if (self.video) {
1262:    self.setVideo = function (video) {
1264:        if (self.video) {
1872:    self.resize = function (width, height, top, left) {
1938:    self.setCurrentTime = function (currentTime) {
1971:    self.setIsPaused = function (isPaused, currentTime) {
1979:    self.setRate = function (rate) {
```

Perintah:
`Get-Content src\vendor\libass-wasm\subtitles-octopus.js | Select-Object -Skip 1227 -First 66`

```javascript
    function onTimeUpdate() {
        self.setCurrentTime(self.video.currentTime + _timeOffset);
    };

    function onPlaying() {
        self.setIsPaused(false, self.video.currentTime + _timeOffset);
    }

    function onPause() {
        self.setIsPaused(true, self.video.currentTime + _timeOffset);
    }

    function onSeeking() {
        self.video.removeEventListener('timeupdate', onTimeUpdate, false);
    }

    function onSeeked() {
        self.video.addEventListener('timeupdate', onTimeUpdate, false);
        _afterSeek();
    }

    function onRateChange() {
        self.setRate(self.video.playbackRate);
    }

    function onWaiting() {
        self.setIsPaused(true, self.video.currentTime + _timeOffset);
    }

    function onLoadedMetadata(e) {
        e.target.removeEventListener(e.type, onLoadedMetadata, false);
        self.resize();
    }

    self.setVideo = function (video) {
        self.video = video;
        if (self.video) {
            self.video.addEventListener('timeupdate', onTimeUpdate, false);
            self.video.addEventListener('playing', onPlaying, false);
            self.video.addEventListener('pause', onPause, false);
            self.video.addEventListener('seeking', onSeeking, false);
            self.video.addEventListener('seeked', onSeeked, false);
            self.video.addEventListener('ratechange', onRateChange, false);
            self.video.addEventListener('waiting', onWaiting, false);

            document.addEventListener("fullscreenchange", self.resizeWithTimeout, false);
            document.addEventListener("mozfullscreenchange", self.resizeWithTimeout, false);
            document.addEventListener("webkitfullscreenchange", self.resizeWithTimeout, false);
            document.addEventListener("msfullscreenchange", self.resizeWithTimeout, false);
            window.addEventListener("resize", self.resizeWithTimeout, false);

            // Support Element Resize Observer
            if (typeof ResizeObserver !== "undefined") {
                self.ro = new ResizeObserver(self.resizeWithTimeout);
                self.ro.observe(self.video);
            }

            if (self.video.videoWidth > 0) {
                self.resize();
            }
            else {
                self.video.addEventListener('loadedmetadata', onLoadedMetadata, false);
            }
        }
    };
```

Perintah:
`Get-Content src\vendor\libass-wasm\subtitles-octopus.js | Select-Object -Skip 1871 -First 45`

```javascript
    self.resize = function (width, height, top, left) {
        var videoSize = null;
        top = top || 0;
        left = left || 0;
        if ((!width || !height) && self.video) {
            videoSize = self.getVideoPosition();
            var newSize = _computeCanvasSize(videoSize.width * self.pixelRatio, videoSize.height * self.pixelRatio);
            width = newSize.width;
            height = newSize.height;
            var offset = self.canvasParent.getBoundingClientRect().top - self.video.getBoundingClientRect().top;
            top = videoSize.y - offset;
            left = videoSize.x;
        }
        if (!width || !height) {
            if (!self.video) {
                console.error('width or height is 0. You should specify width & height for resize.');
            }
            return;
        }

        if (videoSize != null) {
            self.canvasParent.style.position = 'relative';
            self.canvas.style.display = 'block';
            self.canvas.style.position = 'absolute';
            self.canvas.style.width = videoSize.width + 'px';
            self.canvas.style.height = videoSize.height + 'px';
            self.canvas.style.top = top + 'px';
            self.canvas.style.left = left + 'px';
            self.canvas.style.pointerEvents = 'none';
        }

        if (targetWidth !== width || targetHeight !== height) {
            self.canvas.width = width;
            self.canvas.height = height;
            targetWidth = width;
            targetHeight = height;

            self.worker.postMessage({
```

Perintah:
`Get-Content src\vendor\libass-wasm\subtitles-octopus.js | Select-Object -Skip 1937 -First 48`

```javascript
    self.setCurrentTime = function (currentTime) {
        self.worker.postMessage({
            target: 'video',
            currentTime: currentTime
        });
    };

    self.setTrackByUrl = function (url) {
        self.worker.postMessage({
            target: 'set-track-by-url',
            url: url
        });
        self.resetRenderAheadCache(false);
    };

    self.setTrack = function (content) {
        self.worker.postMessage({
            target: 'set-track',
            content: content
        });
        self.resetRenderAheadCache(false);
    };

    self.freeTrack = function (content) {
        self.worker.postMessage({
            target: 'free-track'
        });
        self.resetRenderAheadCache(false);
    };


    self.render = self.setCurrentTime;

    self.setIsPaused = function (isPaused, currentTime) {
        self.worker.postMessage({
            target: 'video',
            isPaused: isPaused,
            currentTime: currentTime
        });
    };

    self.setRate = function (rate) {
        self.worker.postMessage({
            target: 'video',
            rate: rate
        });
    };
```

Hasil bacaan:

```text
Opsi yang dibaca langsung dari penggunaan options dalam constructor: canvas, renderMode, lossyRender, dropAllAnimations, libassMemoryLimit, libassGlyphLimit, targetFps, prescaleFactor, prescaleHeightLimit, maxRenderHeight, resizeVariation, renderAhead, video, fonts, availableFonts, fallbackFont, lazyFileLoading, onReady, workerUrl, legacyWorkerUrl, subUrl, subContent, onError, debug, timeOffset, preMain.

resize(width, height, top, left): semua argumen opsional pada deklarasi. Bila width atau height tidak diberikan dan ada video, library menghitung ukuran dari video dan mengatur posisi canvas parent. Tanpa video, pemanggilan resize tanpa width/height mencetak error "width or height is 0. You should specify width & height for resize." lalu return. Bila width/height diberikan, ukuran bitmap dan pesan resize worker diatur; posisi CSS canvas diatur library hanya pada cabang videoSize != null.

setCurrentTime(currentTime): mengirim pesan worker target 'video' dengan properti currentTime.
setIsPaused(isPaused, currentTime): mengirim target 'video' dengan properti isPaused dan currentTime.
setRate(rate): mengirim target 'video' dengan properti rate.

Tanpa opsi video, init() tetap memanggil setVideo(options.video), tetapi setVideo hanya memasang event timeupdate/playing/pause/seeking/seeked/ratechange/waiting dan ResizeObserver di dalam if (self.video). Dengan canvas eksplisit yang diberikan aplikasi, createCanvas memakai canvas itu; tidak ada elemen video untuk memperoleh waktu otomatis atau ukuran video. Pemanggil harus memasok waktu lewat setCurrentTime dan ukuran lewat resize(width, height, top, left).

Lokasi app utama memuat vendor dari src/vendor/libass-wasm. Nama folder POC menyebut jellyfin-4.2.4; hash file vendor app dan folder POC sebelumnya dibandingkan identik. Folder app tidak memiliki file penanda versi yang diverifikasi di pemeriksaan ini; angka 4.2.4 di atas berasal dari nama folder POC, bukan metadata versi di vendor app.
```

Perintah:
`Get-Content src\index.html | Select-Object -Skip 71 -First 9`

```html
            <div class="preview-stage" id="preview-stage">
              <video id="video-player" class="media-player" playsinline hidden aria-label="Pratinjau video lokal"></video>
              <canvas id="preview-canvas" class="preview-canvas" aria-hidden="true"></canvas>
              <audio id="audio-player" hidden aria-label="Pemutar audio lokal"></audio>
              <div id="preview-subtitle" class="subtitle-layer" aria-live="polite">
                <span class="preview-placeholder">Pratinjau subtitle akan tampil di sini</span>
              </div>
              <div class="stage-watermark" aria-hidden="true">CAPTION MAKER</div>
            </div>
```

Tidak ada perubahan kode pada poin 0.

## 1. Error handler dan log detail worker

File/baris diubah: `src/js/preview.js`, fungsi `deactivateLibassPreview` baris 422-428, callback `onError` baris 491-503.

Diff mentah terkait:

```diff
         onError: (event) => {
-          console.error("libass-wasm error:", err);
-          libassReady = false;
-          canvas.classList.remove("is-active");
+          console.error("libass-wasm error:", {
+            type: event?.type,
+            message: event?.message,
+            filename: event?.filename,
+            lineno: event?.lineno,
+            colno: event?.colno,
+            stack: event?.error?.stack,
+          });
+          deactivateLibassPreview();
+          reject(event instanceof Error ? event : new Error(event?.message || "Worker libass-wasm gagal."));
         },
```

## 2. Font

File/baris diubah: `src/js/preview.js`, fungsi `buildLibassFontOptions` baris 78-95 dan opsi constructor baris 444-445, 462-464; `src/tests/preview.test.mjs`, baris 110-133.

Diff mentah terkait:

```diff
+export function buildLibassFontOptions(baseUrl) {
+  const fontEntries = [
+    ["poppins extrabold", "Poppins-ExtraBold.ttf"],
+    ["poppins", "Poppins-Bold.ttf"],
+    ["anton", "Anton-Regular.ttf"],
+    ["bangers", "Bangers-Regular.ttf"],
+  ];
+  const fonts = [];
+  const availableFonts = {};
+
+  for (const [family, filename] of fontEntries) {
+    const url = new URL(filename, baseUrl).href;
+    fonts.push(url);
+    availableFonts[family] = url;
+  }
+
+  return { fonts, availableFonts };
+}
```

```diff
-      const fontUrl = new URL("../assets/fonts/Poppins-ExtraBold.ttf", import.meta.url).href;
+      const fontsBaseUrl = new URL("../assets/fonts/", import.meta.url);
+      const { fonts, availableFonts } = buildLibassFontOptions(fontsBaseUrl);
...
-        fonts: [fontUrl],
-        availableFonts: {
-          "poppins extrabold": fontUrl,
-          "poppins": fontUrl,
-          "anton": fontUrl,
-          "bangers": fontUrl,
-        },
+        fonts,
+        availableFonts,
```

```diff
+test("memetakan setiap family libass ke file font yang sesuai", () => {
+  assert.deepEqual(
+    buildLibassFontOptions(new URL("https://example.test/assets/fonts/")),
+    {
+      fonts: [
+        "https://example.test/assets/fonts/Poppins-ExtraBold.ttf",
+        "https://example.test/assets/fonts/Poppins-Bold.ttf",
+        "https://example.test/assets/fonts/Anton-Regular.ttf",
+        "https://example.test/assets/fonts/Bangers-Regular.ttf",
+      ],
+      availableFonts: {
+        "poppins extrabold": "https://example.test/assets/fonts/Poppins-ExtraBold.ttf",
+        "poppins": "https://example.test/assets/fonts/Poppins-Bold.ttf",
+        "anton": "https://example.test/assets/fonts/Anton-Regular.ttf",
+        "bangers": "https://example.test/assets/fonts/Bangers-Regular.ttf",
+      },
+    },
+  );
+});
```

## 3. Geometri dan ukuran canvas

File/baris diubah: `src/js/preview.js`, fungsi `getLibassCanvasSize` baris 67-76 dan `resizeLibassCanvas` baris 559-594; `src/js/main.js`, `resizeLibassPreviewCanvas` baris 262-266, observer baris 432-435, metadata baris 1633-1640, dan setelah renderer siap baris 1771-1779; `src/css/app.css`, `.preview-canvas` baris 1574-1581; `src/tests/preview.test.mjs`, baris 89-108.

Diff mentah terkait:

```diff
+export function getLibassCanvasSize(rect, devicePixelRatio = 1) {
+  const dpr = Number.isFinite(devicePixelRatio) && devicePixelRatio > 0
+    ? Math.min(devicePixelRatio, 2)
+    : 1;
+
+  return {
+    width: Math.round(rect.width * dpr),
+    height: Math.round(rect.height * dpr),
+  };
+}
```

```diff
-export function resizeLibassCanvas(width, height) {
+export function resizeLibassCanvas(rect) {
   const canvas = document.getElementById("preview-canvas");
-  if (!canvas) return;
+  if (
+    !canvas ||
+    !Number.isFinite(rect?.left) ||
+    !Number.isFinite(rect?.top) ||
+    !Number.isFinite(rect?.width) ||
+    !Number.isFinite(rect?.height) ||
+    rect.width <= 0 ||
+    rect.height <= 0
+  ) {
+    return;
+  }
+
+  const { width, height } = getLibassCanvasSize(rect, window.devicePixelRatio || 1);
+  if (width <= 0 || height <= 0) return;
+
+  canvas.style.left = `${rect.left}px`;
+  canvas.style.top = `${rect.top}px`;
+  canvas.style.width = `${rect.width}px`;
+  canvas.style.height = `${rect.height}px`;
+
+  if (canvas.width !== width || canvas.height !== height) {
+    canvas.width = width;
+    canvas.height = height;
+  }
+
+  if (libassRenderer && libassReady && typeof libassRenderer.resize === "function") {
+    try {
+      libassRenderer.resize(width, height, rect.top, rect.left);
+    } catch (error) {
+      deactivateLibassPreview();
+      console.error("Gagal mengubah ukuran canvas libass-wasm:", error);
+    }
   }
 }
```

```diff
+function resizeLibassPreviewCanvas() {
+  if (!previewStage) return;
+  const activeVideo = video && !video.hidden ? video : null;
+  resizeLibassCanvas(getVideoRect(previewStage, activeVideo));
+}
...
   previewStageResizeObserver = new ResizeObserver(() => {
+    resizeLibassPreviewCanvas();
     if (!burnedPreviewActive && selectedPreset()) renderPreviewText();
   });
...
     if (mediaElement.tagName === "VIDEO") {
       updateStageAspectRatio(mediaElement);
+      resizeLibassPreviewCanvas();
     }
...
 initLibassPreview()
   .then(() => {
     console.log('[main] libass-wasm siap untuk preview');
+    resizeLibassPreviewCanvas();
     const mediaElement = currentMediaElement();
     if (mediaElement) syncLibassPlaybackState(mediaElement);
   })
```

```diff
 .preview-canvas {
   position: absolute;
   top: 0;
   left: 0;
-  width: 100%;
-  height: 100%;
   pointer-events: none;
```

## 4. Sinkronisasi waktu

File/baris diubah: `src/js/preview.js`, wrapper `setCurrentTime`, `setIsPaused`, `setRate` baris 529-557; `src/js/main.js`, sinkronisasi dan rAF baris 562-621, media event baris 1642-1680.

Diff mentah terkait:

```diff
 function onMediaTimeUpdate() {
   const element = currentMediaElement();
   if (!element) return;
   const currentMs = Math.round(element.currentTime * 1000);
   state.update({ currentMs });
   updateClock(currentMs);
-  // Sinkronisasi waktu dengan libass-wasm
-  if (isLibassReady()) {
-    setCurrentTime(currentMs / 1000);
-  }
+  syncLibassCurrentTime(element);
 }
+
+function stopLibassPlaybackSync() {
+  if (libassPlaybackFrame !== null) {
+    cancelAnimationFrame(libassPlaybackFrame);
+    libassPlaybackFrame = null;
+  }
+}
+
+function syncLibassCurrentTime(mediaElement) {
+  if (mediaElement !== currentMediaElement() || !isLibassReady()) return;
+  setCurrentTime(mediaElement.currentTime);
+}
+
+function syncLibassPlaybackState(mediaElement) {
+  if (!isLibassReady()) {
+    stopLibassPlaybackSync();
+    return;
+  }
+  if (mediaElement !== currentMediaElement()) return;
+
+  setIsPaused(mediaElement.paused, mediaElement.currentTime);
+  setRate(mediaElement.playbackRate);
+  syncLibassCurrentTime(mediaElement);
+  if (!isLibassReady()) return;
+
+  if (mediaElement.paused) {
+    stopLibassPlaybackSync();
+    return;
+  }
+
+  if (libassPlaybackFrame !== null) return;
+
+  const syncFrame = () => {
+    libassPlaybackFrame = null;
+    const activeMedia = currentMediaElement();
+    if (!isLibassReady() || !activeMedia || activeMedia.paused) {
+      stopLibassPlaybackSync();
+      return;
+    }
+
+    setCurrentTime(activeMedia.currentTime);
+    if (!isLibassReady()) return;
+    libassPlaybackFrame = requestAnimationFrame(syncFrame);
+  };
+
+  libassPlaybackFrame = requestAnimationFrame(syncFrame);
+}
```

```diff
   mediaElement.addEventListener("play", () => {
     state.update({ isPlaying: true });
     updatePlayButton(true);
+    syncLibassPlaybackState(mediaElement);
   });
   mediaElement.addEventListener("pause", () => {
...
+    if (mediaElement === currentMediaElement()) {
+      stopLibassPlaybackSync();
+      if (isLibassReady()) {
+        setIsPaused(true, mediaElement.currentTime);
+        syncLibassCurrentTime(mediaElement);
+      }
+    }
   });
+  mediaElement.addEventListener("seeking", () => {
+    syncLibassCurrentTime(mediaElement);
+  });
+  mediaElement.addEventListener("seeked", () => {
+    syncLibassCurrentTime(mediaElement);
+  });
+  mediaElement.addEventListener("ratechange", () => {
+    if (mediaElement !== currentMediaElement() || !isLibassReady()) return;
+    setRate(mediaElement.playbackRate);
+    syncLibassCurrentTime(mediaElement);
+  });
```

## 5. Fallback renderer

File/baris diubah: `src/js/preview.js`, `deactivateLibassPreview` baris 422-428, pemanggil dari kegagalan init/worker/render/waktu/rate/pause/resize baris 482-588; `src/js/main.js`, `handleLibassError` baris 616-622 dan listener baris 1730; `src/css/app.css`, selector `.preview-canvas.is-active` dan selector sibling baris 1583-1590.

Diff mentah terkait:

```diff
+function deactivateLibassPreview() {
+  libassReady = false;
+  const canvas = document.getElementById("preview-canvas");
+  if (!canvas) return;
+  canvas.classList.remove("is-active");
+  canvas.dispatchEvent(new Event("libass-error"));
+}
...
+function handleLibassError() {
+  stopLibassPlaybackSync();
+  if (!burnedPreviewActive) {
+    previewSubtitle.hidden = false;
+    renderPreviewText();
+  }
+}
...
+previewCanvas.addEventListener("libass-error", handleLibassError);
```

Kondisi apa adanya:

```javascript
function renderPreviewText() {
  if (burnedPreviewActive) {
    previewSubtitle.hidden = true;
    return;
  }
...
}
```

```javascript
function handleLibassError() {
  stopLibassPlaybackSync();
  if (!burnedPreviewActive) {
    previewSubtitle.hidden = false;
    renderPreviewText();
  }
}
```

```css
.preview-canvas {
  display: none;
}

.preview-canvas.is-active {
  display: block;
}

.preview-canvas.is-active ~ #preview-subtitle {
  display: none;
}
```

```javascript
initLibassPreview()
  .then(() => {
    console.log('[main] libass-wasm siap untuk preview');
    resizeLibassPreviewCanvas();
    const mediaElement = currentMediaElement();
    if (mediaElement) syncLibassPlaybackState(mediaElement);
  })
  .catch((err) => console.warn('[main] libass-wasm gagal, fallback ke CSS:', err));
```

Pembuatan ASS setelah transkripsi tidak lagi dibatasi oleh status siap worker; `setAssContent` menyimpan ASS sebelum siap dan callback `onReady` memasang track yang tersimpan:

```diff
-    if (isLibassReady()) {
-      renderAssForLibass(words).catch((err) =>
-        console.warn("[main] Gagal render ASS ke libass:", err),
-      );
-    }
+    renderAssForLibass(words).catch((err) =>
+      console.warn("[main] Gagal render ASS ke libass:", err),
+    );
```

## 6. Validasi dan diff working tree

Perintah:
`node --check src\js\preview.js; $a=$LASTEXITCODE; node --check src\js\main.js; $b=$LASTEXITCODE; node --check src\tests\preview.test.mjs; $c=$LASTEXITCODE; Write-Output "exit codes: preview.js=$a main.js=$b preview.test.mjs=$c"; if ($a -ne 0 -or $b -ne 0 -or $c -ne 0) { exit 1 }`

```text
exit codes: preview.js=0 main.js=0 preview.test.mjs=0
```

Perintah:
`node --test src\tests\*.test.mjs`

```text
✔ mengelompokkan satu kata per baris (3.6713ms)
✔ mengelompokkan dua kata per baris (0.5368ms)
✔ mengelompokkan tiga kata per baris (0.2707ms)
✔ mengembalikan array kosong untuk masukan kosong (0.4954ms)
✔ mempertahankan urutan kata dan tidak mengubah masukan (3.6271ms)
✔ menolak jumlah kata per baris di luar 1 sampai 3 (0.6361ms)
✔ menghitung rect video portrait di stage landscape (0.3281ms)
✔ menghitung rect video landscape (0.1859ms)
✔ memakai ukuran referensi portrait jika videoWidth nol (0.2514ms)
✔ menghitung bitmap canvas untuk rect portrait (0.3675ms)
✔ menghitung bitmap canvas untuk rect landscape (0.2352ms)
✔ menghitung bitmap canvas dengan DPR 2 (0.1601ms)
✔ memetakan setiap family libass ke file font yang sesuai (2.2565ms)
✔ menghitung anchor tengah caption relatif terhadap videoRect (0.3642ms)
✔ membatasi anchor agar seluruh blok dan efeknya berada di area video (0.3839ms)
✔ mengubah drag pixel menjadi persen dan membatasi posisi akhir (0.3126ms)
✔ memuat preset font dan memeriksa semua family sebelum menyelesaikan (0.9721ms)
✔ menghitung preview metrics pada geometri 1080x1920 (0.3225ms)
✔ memakai ukuran referensi portrait untuk mode audio (0.1249ms)
✔ menghitung assScale 0.6667 pada video 720x1280 (0.1476ms)
✔ marginV landscape memakai 8 persen tinggi rect (0.2559ms)
✔ video persegi memakai aturan marginV landscape (0.1699ms)
✔ mengedit teks memangkas spasi tepi tanpa mengubah masukan (2.4002ms)
✔ menggabungkan dengan kata berikutnya tanpa spasi (1.5634ms)
✔ menghapus kata menghasilkan daftar baru (0.3222ms)
✔ teks dengan spasi dipecah proporsional tanpa celah atau tumpang tindih (60.6803ms)
✔ teks kosong pada edit menghapus kata (0.2939ms)
✔ mengembalikan hasil asli dengan salinan objek baru (0.3591ms)
✔ mengganti satu kata dengan kata lain tanpa mengubah waktunya (1.2511ms)
✔ mempertahankan waktu token yang sama saat jumlah kata tidak berubah (0.3781ms)
✔ menyisipkan kata di tengah dengan membagi jeda tetangga (0.4847ms)
✔ menyisipkan kata di ujung kelompok tanpa mengubah waktu token yang sama (0.599ms)
✔ menghapus kata tengah atau ujung tanpa menggeser waktu kata yang tersisa (0.2685ms)
✔ mengganti beberapa kata dengan satu kata dalam rentang waktu yang sama (0.4781ms)
✔ mengganti satu kata dengan beberapa kata secara proporsional (0.3987ms)
✔ membagi waktu pengganti menurut jumlah huruf Unicode (2.6545ms)
✔ teks kelompok kosong menghapus semua kata kelompok (0.2221ms)
✔ tokenisasi mengabaikan spasi ganda dan spasi tepi (0.2029ms)
✔ rentang kelompok pengganti mempertahankan waktu total dan tidak tumpang tindih (0.1782ms)
✔ applyGroupText tidak memutasi daftar kata masukan (0.277ms)
✔ menolak gabung kata terakhir dan indeks yang tidak valid (0.6061ms)
ℹ tests 41
ℹ suites 0
ℹ pass 41
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 816.3192
```

Perintah:
`cargo fmt --all -- --check; $code=$LASTEXITCODE; Write-Output "exit code: $code"; exit $code`

```text
exit code: 0
```

Perintah: `git diff --stat`

```text
 src/css/app.css            |   2 -
 src/js/main.js             | 112 ++++++++++++++++++++++++++---
 src/js/preview.js          | 174 ++++++++++++++++++++++++++++++++++++---------
 src/tests/preview.test.mjs |  43 +++++++++++
 4 files changed, 285 insertions(+), 46 deletions(-)
```

Perintah: `git diff -- src\js\preview.js src\js\main.js src\css\app.css src\tests\preview.test.mjs`

```diff
diff --git a/src/css/app.css b/src/css/app.css
index de75f22..a95be01 100644
--- a/src/css/app.css
+++ b/src/css/app.css
@@ -1575,8 +1575,6 @@ details.advanced-settings .advanced-content {
   position: absolute;
   top: 0;
   left: 0;
-  width: 100%;
-  height: 100%;
   pointer-events: none;
   z-index: 5;
   display: none; /* disembunyikan sampai libass-wasm siap */
diff --git a/src/js/main.js b/src/js/main.js
index c86f087..c2941a2 100644
--- a/src/js/main.js
+++ b/src/js/main.js
@@ -22,6 +22,8 @@ import {
   isLibassReady,
   setAssContent,
   setCurrentTime,
+  setIsPaused,
+  setRate,
   resizeLibassCanvas,
   loadPreviewFont,
   moveCaptionPosition,
@@ -83,6 +85,7 @@ const byId = (id) => document.getElementById(id);
 const video = byId("video-player");
 const audio = byId("audio-player");
 const previewStage = byId("preview-stage");
+const previewCanvas = byId("preview-canvas");
 const previewSubtitle = byId("preview-subtitle");
 const wordEditorList = byId("word-editor-list");
 const progressBar = byId("progress-bar");
@@ -98,6 +101,7 @@ let transcribeCancelRequested = false;
 let burnedPreviewActive = false;
 let burnedVideoPath = null;
 let internalTimer = null;
+let libassPlaybackFrame = null;
 let mediaPlayPending = false;
 let installedModelIds = new Set();
 let presetCache = [];
@@ -255,6 +259,12 @@ function currentMediaElement() {
   return media?.kind === "video" ? video : media?.kind === "audio" ? audio : null;
 }
 
+function resizeLibassPreviewCanvas() {
+  if (!previewStage) return;
+  const activeVideo = video && !video.hidden ? video : null;
+  resizeLibassCanvas(getVideoRect(previewStage, activeVideo));
+}
+
 function renderPreviewText() {
   if (burnedPreviewActive) {
     previewSubtitle.hidden = true;
@@ -421,6 +431,7 @@ function endCaptionDrag(event) {
 function observePreviewStageResize() {
   if (previewStageResizeObserver) return;
   previewStageResizeObserver = new ResizeObserver(() => {
+    resizeLibassPreviewCanvas();
     if (!burnedPreviewActive && selectedPreset()) renderPreviewText();
   });
   previewStageResizeObserver.observe(byId("preview-stage"));
@@ -554,9 +565,61 @@ function onMediaTimeUpdate() {
   const currentMs = Math.round(element.currentTime * 1000);
   state.update({ currentMs });
   updateClock(currentMs);
-  // Sinkronisasi waktu dengan libass-wasm
-  if (isLibassReady()) {
-    setCurrentTime(currentMs / 1000);
+  syncLibassCurrentTime(element);
+}
+
+function stopLibassPlaybackSync() {
+  if (libassPlaybackFrame !== null) {
+    cancelAnimationFrame(libassPlaybackFrame);
+    libassPlaybackFrame = null;
   }
 }
 
+function syncLibassCurrentTime(mediaElement) {
+  if (mediaElement !== currentMediaElement() || !isLibassReady()) return;
+  setCurrentTime(mediaElement.currentTime);
+}
+
+function syncLibassPlaybackState(mediaElement) {
+  if (!isLibassReady()) {
+    stopLibassPlaybackSync();
+    return;
+  }
+  if (mediaElement !== currentMediaElement()) return;
+
+  setIsPaused(mediaElement.paused, mediaElement.currentTime);
+  setRate(mediaElement.playbackRate);
+  syncLibassCurrentTime(mediaElement);
+  if (!isLibassReady()) return;
+
+  if (mediaElement.paused) {
+    stopLibassPlaybackSync();
+    return;
+  }
+
+  if (libassPlaybackFrame !== null) return;
+
+  const syncFrame = () => {
+    libassPlaybackFrame = null;
+    const activeMedia = currentMediaElement();
+    if (!isLibassReady() || !activeMedia || activeMedia.paused) {
+      stopLibassPlaybackSync();
+      return;
+    }
+
+    setCurrentTime(activeMedia.currentTime);
+    if (!isLibassReady()) return;
+    libassPlaybackFrame = requestAnimationFrame(syncFrame);
+  };
+
+  libassPlaybackFrame = requestAnimationFrame(syncFrame);
+}
+
+function handleLibassError() {
+  stopLibassPlaybackSync();
+  if (!burnedPreviewActive) {
+    previewSubtitle.hidden = false;
+    renderPreviewText();
+  }
+}
+
 function pauseInternalTimer() {
   if (internalTimer !== null) {
     window.clearInterval(internalTimer);
@@ -917,11 +978,9 @@ async function generateSubtitles() {
       generated: true});
     renderPreviewText();
     // Update libass-wasm saat transkripsi selesai
-    if (isLibassReady()) {
-      renderAssForLibass(words).catch((err) =>
-        console.warn("[main] Gagal render ASS ke libass:", err),
-      );
-    }
+    renderAssForLibass(words).catch((err) =>
+      console.warn("[main] Gagal render ASS ke libass:", err),
+    );
     renderWordEditor();
     updatePreviewTag();
     updateAvailability();
@@ -1574,6 +1633,7 @@ for (const mediaElement of [video, audio]) {
   mediaElement.addEventListener("loadedmetadata", () => {
     if (mediaElement.tagName === "VIDEO") {
       updateStageAspectRatio(mediaElement);
+      resizeLibassPreviewCanvas();
     }
     updateMediaDuration(mediaElement);
   });
@@ -1582,16 +1642,42 @@ for (const mediaElement of [video, audio]) {
   mediaElement.addEventListener("play", () => {
     state.update({ isPlaying: true });
     updatePlayButton(true);
+    syncLibassPlaybackState(mediaElement);
   });
   mediaElement.addEventListener("pause", () => {
     if (rowPlayback?.media === mediaElement) stopRowPlayback();
     state.update({ isPlaying: false });
     updatePlayButton(false);
+    if (mediaElement === currentMediaElement()) {
+      stopLibassPlaybackSync();
+      if (isLibassReady()) {
+        setIsPaused(true, mediaElement.currentTime);
+        syncLibassCurrentTime(mediaElement);
+      }
+    }
+  });
+  mediaElement.addEventListener("seeking", () => {
+    syncLibassCurrentTime(mediaElement);
+  });
+  mediaElement.addEventListener("seeked", () => {
+    syncLibassCurrentTime(mediaElement);
+  });
+  mediaElement.addEventListener("ratechange", () => {
+    if (mediaElement !== currentMediaElement() || !isLibassReady()) return;
+    setRate(mediaElement.playbackRate);
+    syncLibassCurrentTime(mediaElement);
   });
   mediaElement.addEventListener("ended", () => {
     if (rowPlayback?.media === mediaElement) stopRowPlayback();
     state.update({ isPlaying: false });
     updatePlayButton(false);
+    if (mediaElement === currentMediaElement()) {
+      stopLibassPlaybackSync();
+      if (isLibassReady()) {
+        setIsPaused(true, mediaElement.currentTime);
+        syncLibassCurrentTime(mediaElement);
+      }
+    }
   });
   mediaElement.addEventListener("error", () => {
     if (mediaElement === video && burnedPreviewActive) {
@@ -1641,6 +1727,7 @@ previewStage.addEventListener("pointermove", moveCaptionDrag);
 previewStage.addEventListener("pointerup", endCaptionDrag);
 previewStage.addEventListener("pointercancel", endCaptionDrag);
 previewStage.addEventListener("lostpointercapture", endCaptionDrag);
+previewCanvas.addEventListener("libass-error", handleLibassError);
 
 for (const control of document.querySelectorAll(
   'input[name="words-per-line"], #highlight-toggle, #font-select, #font-size, #text-color, #highlight-color, #position-select, #outline-size, #shadow-size',
@@ -1682,7 +1769,12 @@ loadPresets();
 
 // Inisialisasi libass-wasm untuk preview (fallback ke CSS jika gagal)
 initLibassPreview()
-  .then(() => console.log('[main] libass-wasm siap untuk preview'))
+  .then(() => {
+    console.log('[main] libass-wasm siap untuk preview');
+    resizeLibassPreviewCanvas();
+    const mediaElement = currentMediaElement();
+    if (mediaElement) syncLibassPlaybackState(mediaElement);
+  })
   .catch((err) => console.warn('[main] libass-wasm gagal, fallback ke CSS:', err));
 
 
diff --git a/src/js/preview.js b/src/js/preview.js
index eb53c80..952c5d1 100644
--- a/src/js/preview.js
+++ b/src/js/preview.js
@@ -64,6 +64,36 @@ export function getVideoRect(stage, video) {
   };
 }
 
+export function getLibassCanvasSize(rect, devicePixelRatio = 1) {
+  const dpr = Number.isFinite(devicePixelRatio) && devicePixelRatio > 0
+    ? Math.min(devicePixelRatio, 2)
+    : 1;
+
+  return {
+    width: Math.round(rect.width * dpr),
+    height: Math.round(rect.height * dpr),
+  };
+}
+
+export function buildLibassFontOptions(baseUrl) {
+  const fontEntries = [
+    ["poppins extrabold", "Poppins-ExtraBold.ttf"],
+    ["poppins", "Poppins-Bold.ttf"],
+    ["anton", "Anton-Regular.ttf"],
+    ["bangers", "Bangers-Regular.ttf"],
+  ];
+  const fonts = [];
+  const availableFonts = {};
+
+  for (const [family, filename] of fontEntries) {
+    const url = new URL(filename, baseUrl).href;
+    fonts.push(url);
+    availableFonts[family] = url;
+  }
+
+  return { fonts, availableFonts };
+}
+
 function validateCaptionRect(videoRect, blockRect) {
   if (
     !Number.isFinite(videoRect?.left) ||
@@ -381,20 +411,26 @@ export function renderPreview(container, words, currentMs, settings) {
 
 
 // ============================================================
-// libass-wasm Preview Renderer (POC Integration)
+// libass-wasm Preview Renderer
 // ============================================================
-// Renderer ini menggunakan libass-wasm (Jellyfin) untuk menampilkan
-// subtitle ASS secara akurat. Fallback ke CSS jika wasm gagal load.
 
 let libassRenderer = null;
 let libassReady = false;
 let libassInitPromise = null;
 let currentAssContent = null;
 
-export async function initLibassPreview(canvasId = "preview-canvas") {
+function deactivateLibassPreview() {
+  libassReady = false;
+  const canvas = document.getElementById("preview-canvas");
+  if (!canvas) return;
+  canvas.classList.remove("is-active");
+  canvas.dispatchEvent(new Event("libass-error"));
+}
+
+export function initLibassPreview(canvasId = "preview-canvas") {
   if (libassInitPromise) return libassInitPromise;
 
-  libassInitPromise = (async () => {
+  libassInitPromise = new Promise((resolve, reject) => {
     try {
       const canvas = document.getElementById(canvasId);
       if (!canvas) throw new Error("Canvas tidak ditemukan: " + canvasId);
@@ -405,7 +441,8 @@ export async function initLibassPreview(canvasId = "preview-canvas") {
 
       const workerUrl = new URL("../vendor/libass-wasm/subtitles-octopus-worker.js", import.meta.url).href;
       const legacyWorkerUrl = new URL("../vendor/libass-wasm/subtitles-octopus-worker-legacy.js", import.meta.url).href;
-      const fontUrl = new URL("../assets/fonts/Poppins-ExtraBold.ttf", import.meta.url).href;
+      const fontsBaseUrl = new URL("../assets/fonts/", import.meta.url);
+      const { fonts, availableFonts } = buildLibassFontOptions(fontsBaseUrl);
       const emptyAssTrack = `[Script Info]
 ScriptType: v4.00+
 PlayResX: 1080
@@ -423,35 +460,53 @@ Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text`
         workerUrl,
         legacyWorkerUrl,
         subContent: emptyAssTrack,
-        fonts: [fontUrl],
-        availableFonts: {
-          "poppins extrabold": fontUrl,
-          "poppins": fontUrl,
-          "anton": fontUrl,
-          "bangers": fontUrl,
-        },
+        fonts,
+        availableFonts,
         onReady: () => {
-          libassReady = true;
-          canvas.classList.add("is-active");
-          console.log("libass-wasm siap.");
-          if (currentAssContent) {
-            libassRenderer.setTrack(currentAssContent);
+          try {
+            libassReady = true;
+            if (currentAssContent) {
+              libassRenderer.setTrack(currentAssContent);
+            }
+
+            const stage = document.getElementById("preview-stage");
+            const video = document.getElementById("video-player");
+            if (
+              stage &&
+              !resizeLibassCanvas(getVideoRect(stage, video && !video.hidden ? video : null))
+            ) {
+              reject(new Error("Gagal mengubah ukuran canvas libass-wasm."));
+              return;
+            }
+
+            canvas.classList.add("is-active");
+            console.log("libass-wasm siap.");
+            resolve(libassRenderer);
+          } catch (error) {
+            deactivateLibassPreview();
+            console.error("Gagal menyiapkan preview libass-wasm:", error);
+            reject(error);
           }
         },
-        onError: (err) => {
-          console.error("libass-wasm error:", err);
-          libassReady = false;
-          canvas.classList.remove("is-active");
+        onError: (event) => {
+          console.error("libass-wasm error:", {
+            type: event?.type,
+            message: event?.message,
+            filename: event?.filename,
+            lineno: event?.lineno,
+            colno: event?.colno,
+            stack: event?.error?.stack,
+          });
+          deactivateLibassPreview();
+          reject(event instanceof Error ? event : new Error(event?.message || "Worker libass-wasm gagal."));
         },
       });
-
-      return libassRenderer;
-    } catch (err) {
-      console.error("Gagal inisialisasi libass-wasm:", err);
-      libassReady = false;
-      throw err;
+    } catch (error) {
+      console.error("Gagal inisialisasi libass-wasm:", error);
+      deactivateLibassPreview();
+      reject(error);
     }
-  })();
+  });
 
   return libassInitPromise;
 }
@@ -466,6 +521,7 @@ export function setAssContent(assText) {
   try {
     libassRenderer.setTrack(assText);
   } catch (err) {
+    deactivateLibassPreview();
     console.error("Gagal setSubtitles:", err);
   }
 }
@@ -474,21 +530,69 @@ export function setCurrentTime(seconds) {
   try {
     libassRenderer.setCurrentTime(seconds);
-  } catch (err) {
-    // Abaikan error kecil saat transisi
+  } catch (error) {
+    deactivateLibassPreview();
+    console.error("Gagal menyinkronkan waktu libass-wasm:", error);
+  }
+}
+
+export function setIsPaused(isPaused, currentTime) {
+  if (!libassRenderer || !libassReady || typeof libassRenderer.setIsPaused !== "function") return;
+  try {
+    libassRenderer.setIsPaused(isPaused, currentTime);
+  } catch (error) {
+    deactivateLibassPreview();
+    console.error("Gagal mengubah status pause libass-wasm:", error);
+  }
+}
+
+export function setRate(rate) {
+  if (!libassRenderer || !libassReady || typeof libassRenderer.setRate !== "function") return;
+  try {
+    libassRenderer.setRate(rate);
+  } catch (error) {
+    deactivateLibassPreview();
+    console.error("Gagal mengubah playback rate libass-wasm:", error);
   }
 }
 
-export function resizeLibassCanvas(width, height) {
+export function resizeLibassCanvas(rect) {
   const canvas = document.getElementById("preview-canvas");
-  if (!canvas) return;
+  if (
+    !canvas ||
+    !Number.isFinite(rect?.left) ||
+    !Number.isFinite(rect?.top) ||
+    !Number.isFinite(rect?.width) ||
+    !Number.isFinite(rect?.height) ||
+    rect.width <= 0 ||
+    rect.height <= 0
+  ) {
+    return true;
+  }
+
+  const { width, height } = getLibassCanvasSize(rect, window.devicePixelRatio || 1);
+  if (width <= 0 || height <= 0) return true;
+
+  canvas.style.left = `${rect.left}px`;
+  canvas.style.top = `${rect.top}px`;
+  canvas.style.width = `${rect.width}px`;
+  canvas.style.height = `${rect.height}px`;
+
   if (canvas.width !== width || canvas.height !== height) {
     canvas.width = width;
     canvas.height = height;
-    if (libassRenderer && libassRenderer.resize) {
-      try { libassRenderer.resize(width, height, 0); } catch (e) {}
+  }
+
+  if (libassRenderer && libassReady && typeof libassRenderer.resize === "function") {
+    try {
+      libassRenderer.resize(width, height, rect.top, rect.left);
+    } catch (error) {
+      deactivateLibassPreview();
+      console.error("Gagal mengubah ukuran canvas libass-wasm:", error);
+      return false;
+    }
+  }
+  return true;
 }
diff --git a/src/tests/preview.test.mjs b/src/tests/preview.test.mjs
index 6ca711b..8dde6d6 100644
--- a/src/tests/preview.test.mjs
+++ b/src/tests/preview.test.mjs
@@ -2,9 +2,11 @@ import assert from "node:assert/strict";
 import test from "node:test";
 
 import {
+  buildLibassFontOptions,
   clampCaptionPosition,
   computePreviewMetrics,
   getCaptionPosition,
+  getLibassCanvasSize,
   getVideoRect,
   groupWords,
   loadPreviewFont,
@@ -84,6 +86,47 @@ test("memakai ukuran referensi portrait jika videoWidth nol", () => {
   );
 });
 
+test("menghitung bitmap canvas untuk rect portrait", () => {
+  assert.deepEqual(
+    getLibassCanvasSize({ width: 506.25, height: 900 }, 1),
+    { width: 506, height: 900 },
+  );
+});
+
+test("menghitung bitmap canvas untuk rect landscape", () => {
+  assert.deepEqual(
+    getLibassCanvasSize({ width: 1200, height: 675 }, 1),
+    { width: 1200, height: 675 },
+  );
+});
+
+test("menghitung bitmap canvas dengan DPR 2", () => {
+  assert.deepEqual(
+    getLibassCanvasSize({ width: 506.25, height: 900 }, 2),
+    { width: 1013, height: 1800 },
+  );
+});
+
+test("memetakan setiap family libass ke file font yang sesuai", () => {
+  assert.deepEqual(
+    buildLibassFontOptions(new URL("https://example.test/assets/fonts/")),
+    {
+      fonts: [
+        "https://example.test/assets/fonts/Poppins-ExtraBold.ttf",
+        "https://example.test/assets/fonts/Poppins-Bold.ttf",
+        "https://example.test/assets/fonts/Anton-Regular.ttf",
+        "https://example.test/assets/fonts/Bangers-Regular.ttf",
+      ],
+      availableFonts: {
+        "poppins extrabold": "https://example.test/assets/fonts/Poppins-ExtraBold.ttf",
+        "poppins": "https://example.test/assets/fonts/Poppins-Bold.ttf",
+        "anton": "https://example.test/assets/fonts/Anton-Regular.ttf",
+        "bangers": "https://example.test/assets/fonts/Bangers-Regular.ttf",
+      },
+    },
+  );
+});
+
 test("menghitung anchor tengah caption relatif terhadap videoRect", () => {
   assert.deepEqual(
     getCaptionPosition(
```

Perintah: `git diff --check`

```text
warning: in the working copy of 'src/css/app.css', CRLF will be replaced by LF the next time Git touches it
warning: in the working copy of 'src/js/main.js', CRLF will be replaced by LF the next time Git touches it
warning: in the working copy of 'src/js/preview.js', CRLF will be replaced by LF the next time Git touches it
```

## Tidak bisa dijalankan / tidak diverifikasi

```text
Aplikasi desktop berhasil dijalankan dengan build release:
cargo run -p caption-tauri --release

Finished `release` profile [optimized] target(s) in 4m 46s
Running `target\release\caption-tauri.exe`

Status setelah sesi runtime:
Process caption-tauri tidak lagi ditemukan setelah proses `cargo run` selesai.
Detached shell berakhir dengan exit code 1 setelah output transkripsi selesai:
audio=28.676s transcribe_elapsed=65.391s rtf=2.280 threads=4

Get-Process verifikasi:
Id              : 30044
ProcessName     : caption-tauri
MainWindowTitle : Caption Maker
Responding      : True
StartTime       : 11/28/2026 7:49:38 PM

Perilaku visual libass di dalam aplikasi desktop, pemuatan file font oleh worker pada runtime desktop, serta transisi fallback visual setelah worker mati belum diverifikasi secara interaktif.
Tidak ditemukan kegagalan pada node --check, node --test, atau cargo fmt --all -- --check.
```
