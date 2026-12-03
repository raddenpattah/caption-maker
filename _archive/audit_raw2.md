# Catatan Perubahan Preview dan Validasi

## Ruang lingkup

Catatan ini merekam perubahan yang dibuat pada permintaan perbaikan posisi dan skala preview, beserta diff perubahan tugas ini dan keluaran validasi. File yang diubah pada tugas ini:

- `src/js/preview.js`
- `src-tauri/src/commands.rs`
- `src/js/api.js`
- `src/tests/preview.test.mjs`

Sebelum perubahan ini, `src/js/preview.js`, `src-tauri/src/commands.rs`, dan `src/js/api.js` sudah berstatus modified di worktree. Karena itu diff penuh Git terhadap HEAD juga memuat perubahan yang sudah ada sebelumnya; diff di bawah hanya menunjukkan perubahan incremental tugas ini. Tidak ada file lain yang diedit untuk tugas ini.

## Rincian implementasi

### Geometri video dan audio

`getVideoRect(stage, video)` diekspor dari `src/js/preview.js`. Fungsi menghitung:

```text
scale = min(stage.clientWidth / videoWidth, stage.clientHeight / videoHeight)
left  = (stageWidth - width) / 2
top   = (stageHeight - height) / 2
width = videoWidth * scale
height = videoHeight * scale
```

Jika salah satu dimensi video tidak positif atau video tidak tersedia (mis. audio), kedua dimensi acuan menjadi `1080x1920`, lalu memakai rumus contain yang sama.

### Render dan margin gaya ASS

- `renderPreview()` memakai `videoRect.scale`; tidak lagi menghitung skala hanya dari lebar stage dibagi `videoWidth`.
- Container diposisikan dengan `left`, `top`, `width`, dan `height` dari rect video.
- `container.style.cssText` tidak lagi di-reset.
- Transformasi tengah dihapus. Container memakai layout bawah-tengah (`alignItems: flex-end`, `justifyContent: center`) yang sesuai alignment ASS 2.
- `margin_v` dan `margin_lr` diskalakan lalu diterapkan sebagai padding bawah dan kiri/kanan; `boxSizing: border-box` menjaga dimensi container tetap sama dengan rect.
- Video tersembunyi/tidak aktif tidak dipakai sebagai dimensi; jalur tersebut memakai ukuran acuan audio.

### Margin preset melalui API

- DTO `PresetSummary` di `src-tauri/src/commands.rs` kini berisi `margin_v` dan `margin_lr`, dan `list_presets_impl()` menyalin keduanya dari preset.
- 12 preset mock di `src/js/api.js` mendapat `margin_v: 450` dan `margin_lr: 80`, sama dengan data preset bawaan.

### Tes yang ditambahkan

`src/tests/preview.test.mjs` mengimpor `getVideoRect` dan menguji:

1. video portrait pada stage landscape;
2. video landscape;
3. `videoWidth = 0`, dengan fallback ke acuan portrait.

## Diff incremental tugas ini

```diff
diff --git a/src/js/preview.js b/src/js/preview.js
@@
 const fontAvailability = new Map();
-const stageObservers = new WeakMap();
 
@@
-function fitSubtitleLayerToVideo(container) {
-  const stage = container.parentElement;
-  const video = stage?.querySelector("video.media-player");
-  if (!stage || !video || video.hidden || !video.videoWidth || !video.videoHeight) {
-    container.style.removeProperty("--subtitle-video-left");
-    container.style.removeProperty("--subtitle-video-width");
-    return;
-  }
-
+export function getVideoRect(stage, video) {
   const stageWidth = stage.clientWidth;
   const stageHeight = stage.clientHeight;
-  if (!stageWidth || !stageHeight) return;
-
-  const scale = Math.min(stageWidth / video.videoWidth, stageHeight / video.videoHeight);
-  const renderedWidth = video.videoWidth * scale;
-  container.style.setProperty(
-    "--subtitle-video-left",
-    `${(stageWidth - renderedWidth) / 2}px`,
-  );
-  container.style.setProperty("--subtitle-video-width", `${renderedWidth}px`);
-}
-
-function observePreviewStage(container) {
-  const stage = container.parentElement;
-  if (!stage || typeof ResizeObserver === "undefined" || stageObservers.has(container)) return;
-
-  const observer = new ResizeObserver(() => fitSubtitleLayerToVideo(container));
-  observer.observe(stage);
-  stageObservers.set(container, observer);
+  const hasVideoDimensions = video?.videoWidth > 0 && video?.videoHeight > 0;
+  const videoWidth = hasVideoDimensions ? video.videoWidth : 1080;
+  const videoHeight = hasVideoDimensions ? video.videoHeight : 1920;
+  const scale = Math.min(stageWidth / videoWidth, stageHeight / videoHeight);
+  const width = videoWidth * scale;
+  const height = videoHeight * scale;
+
+  return {
+    left: (stageWidth - width) / 2,
+    top: (stageHeight - height) / 2,
+    width,
+    height,
+    scale,
+  };
 }
 
@@
   const stage = document.getElementById('preview-stage');
   const video = document.getElementById('video-player');
-
-  let scale = 1;
-  if (video && video.videoWidth > 0 && stage && stage.clientWidth > 0) {
-    scale = stage.clientWidth / video.videoWidth;
-  }
+  const videoRect = getVideoRect(stage, video && !video.hidden ? video : null);
+  const scale = videoRect.scale;
+  const marginV = (preset.margin_v ?? 0) * scale;
+  const marginLr = (preset.margin_lr ?? 0) * scale;
@@
-  // --- Reset & Posisi Tengah ---
-  container.style.cssText = '';
+  // --- Ukuran dan posisi area video ---
   container.style.position = "absolute";
-  container.style.top = "50%";
-  container.style.left = "50%";
-  container.style.transform = "translate(-50%, -50%)";
-  container.style.width = "100%";
+  container.style.left = `${videoRect.left}px`;
+  container.style.top = `${videoRect.top}px`;
+  container.style.width = `${videoRect.width}px`;
+  container.style.height = `${videoRect.height}px`;
+  container.style.right = "auto";
+  container.style.bottom = "auto";
+  container.style.transform = "none";
+  container.style.boxSizing = "border-box";
   container.style.display = "flex";
   container.style.justifyContent = "center";
-  container.style.alignItems = "center";
+  container.style.alignItems = "flex-end";
   container.style.textAlign = "center";
+  container.style.padding = `0 ${marginLr}px ${marginV}px`;
   container.style.pointerEvents = "none";
   container.style.zIndex = "10";
```

```diff
diff --git a/src-tauri/src/commands.rs b/src-tauri/src/commands.rs
@@
     pub colors: PresetColors,
     pub outline: u32,
     pub shadow: u32,
+    pub margin_v: u32,
+    pub margin_lr: u32,
     #[serde(rename = "box")]
     pub box_: Option<PresetBox>,
@@
             colors: p.colors,
             outline: p.outline,
             shadow: p.shadow,
+            margin_v: p.margin_v,
+            margin_lr: p.margin_lr,
             box_: p.box_,
```

```diff
diff --git a/src/js/api.js b/src/js/api.js
@@
-      outline: 8, shadow: 4, box: null,
+      outline: 8, shadow: 4, box: null, margin_v: 450, margin_lr: 80,
@@
-      outline: 18, shadow: 0, box: { color: "#8B0A3C", padding: 22 },
+      outline: 18, shadow: 0, box: { color: "#8B0A3C", padding: 22 }, margin_v: 450, margin_lr: 80,
@@
-      outline: 8, shadow: 5, box: null,
+      outline: 8, shadow: 5, box: null, margin_v: 450, margin_lr: 80,
@@
-      outline: 7, shadow: 4, box: null,
+      outline: 7, shadow: 4, box: null, margin_v: 450, margin_lr: 80,
@@
-      outline: 14, shadow: 0, box: { color: "#000000", padding: 20 },
+      outline: 14, shadow: 0, box: { color: "#000000", padding: 20 }, margin_v: 450, margin_lr: 80,
@@
-      outline: 14, shadow: 0, box: { color: "#FFE14D", padding: 20 },
+      outline: 14, shadow: 0, box: { color: "#FFE14D", padding: 20 }, margin_v: 450, margin_lr: 80,
@@
-      outline: 6, shadow: 0, box: null,
+      outline: 6, shadow: 0, box: null, margin_v: 450, margin_lr: 80,
@@
-      outline: 7, shadow: 3, box: null,
+      outline: 7, shadow: 3, box: null, margin_v: 450, margin_lr: 80,
@@
-      outline: 7, shadow: 4, box: null,
+      outline: 7, shadow: 4, box: null, margin_v: 450, margin_lr: 80,
@@
-      outline: 6, shadow: 3, box: null,
+      outline: 6, shadow: 3, box: null, margin_v: 450, margin_lr: 80,
@@
-      outline: 7, shadow: 4, box: null,
+      outline: 7, shadow: 4, box: null, margin_v: 450, margin_lr: 80,
@@
-      outline: 16, shadow: 0, box: { color: "#141414", padding: 18 },
+      outline: 16, shadow: 0, box: { color: "#141414", padding: 18 }, margin_v: 450, margin_lr: 80,
```

```diff
diff --git a/src/tests/preview.test.mjs b/src/tests/preview.test.mjs
@@
-import { groupWords } from "../js/preview.js";
+import { getVideoRect, groupWords } from "../js/preview.js";
@@
 test("menolak jumlah kata per baris di luar 1 sampai 3", () => {
   assert.throws(() => groupWords(words, 4), RangeError);
 });
+
+test("menghitung rect video portrait di stage landscape", () => {
+  assert.deepEqual(
+    getVideoRect(
+      { clientWidth: 1600, clientHeight: 900 },
+      { videoWidth: 1080, videoHeight: 1920 },
+    ),
+    { left: 546.875, top: 0, width: 506.25, height: 900, scale: 0.46875 },
+  );
+});
+
+test("menghitung rect video landscape", () => {
+  assert.deepEqual(
+    getVideoRect(
+      { clientWidth: 1200, clientHeight: 900 },
+      { videoWidth: 1920, videoHeight: 1080 },
+    ),
+    { left: 0, top: 112.5, width: 1200, height: 675, scale: 0.625 },
+  );
+});
+
+test("memakai ukuran referensi portrait jika videoWidth nol", () => {
+  assert.deepEqual(
+    getVideoRect(
+      { clientWidth: 1600, clientHeight: 900 },
+      { videoWidth: 0, videoHeight: 0 },
+    ),
+    { left: 546.875, top: 0, width: 506.25, height: 900, scale: 0.46875 },
+  );
+});
```

## Keluaran validasi

### Percobaan awal

Node tidak ditemukan di PATH sistem:

```text
node : The term 'node' is not recognized as the name of a cmdlet, function, script file, or operable program. Check
the spelling of the name, or if a path was included, verify that the path is correct and try again.
```

VS Code juga tidak memiliki test controller terdaftar untuk menjalankan file tersebut:

```text
No VS Code tests matched the requested files.
The request has not been validated.
Registered VS Code test controllers: 0.
E:\Projects\caption-maker\src\tests\preview.test.mjs: path exists.
No discovered test items match this file; discovery: unknown.
VS Code test discovery is unavailable without a registered test controller. Use the repository's configured test command instead of repeatedly checking the same paths.
```

### Perintah Node yang diminta

Node v22.14.0 diunduh sementara dari distribusi resmi, checksum SHA256 diverifikasi terhadap `SHASUMS256.txt`, lalu runtime sementara dihapus setelah tes.

Perintah:

```text
node --test src/tests/preview.test.mjs
```

Output mentah:

```text
v22.14.0
TAP version 13
# Subtest: mengelompokkan satu kata per baris
ok 1 - mengelompokkan satu kata per baris
  ---
  duration_ms: 3.6405
  ...
# Subtest: mengelompokkan dua kata per baris
ok 2 - mengelompokkan dua kata per baris
  ---
  duration_ms: 0.3642
  ...
# Subtest: mengelompokkan tiga kata per baris
ok 3 - mengelompokkan tiga kata per baris
  ---
  duration_ms: 0.4369
  ...
# Subtest: mengembalikan array kosong untuk masukan kosong
ok 4 - mengembalikan array kosong untuk masukan kosong
  ---
  duration_ms: 0.2284
  ...
# Subtest: mempertahankan urutan kata dan tidak mengubah masukan
ok 5 - mempertahankan urutan kata dan tidak mengubah masukan
  ---
  duration_ms: 1.2551
  ...
# Subtest: menolak jumlah kata per baris di luar 1 sampai 3
ok 6 - menolak jumlah kata per baris di luar 1 sampai 3
  ---
  duration_ms: 1.0394
  ...
# Subtest: menghitung rect video portrait di stage landscape
ok 7 - menghitung rect video portrait di stage landscape
  ---
  duration_ms: 0.3782
  ...
# Subtest: menghitung rect video landscape
ok 8 - menghitung rect video landscape
  ---
  duration_ms: 0.1709
  ...
# Subtest: memakai ukuran referensi portrait jika videoWidth nol
ok 9 - memakai ukuran referensi portrait jika videoWidth nol
  ---
  duration_ms: 0.5247
  ...
1..9
# tests 9
# suites 0
# pass 9
# fail 0
# cancelled 0
# skipped 0
# todo 0
# duration_ms 259.652
```

### Validasi Rust

`cargo fmt --all -- --check` selesai dengan exit code `0` dan tanpa output.

`cargo test --manifest-path src-tauri\Cargo.toml --no-run` berhasil:

```text
Compiling caption-tauri v0.1.0 (E:\Projects\caption-maker\src-tauri)
Finished `test` profile [unoptimized + debuginfo] target(s) in 5m 21s
Executable unittests src\lib.rs (target\debug\build\caption-tauri/76495b20971d4d75\out\caption_tauri_lib-76495b20971d4d75.exe)
Executable unittests src\main.rs (target\debug\build\caption-tauri/fdb267b475a0c72d\out\caption_tauri-fdb267b475a0c72d.exe)
```

Perintah `--no-run` mengompilasi test executable, tetapi tidak menjalankan test Rust.
