# REPORT_PREVIEW_B2B

## 7. Highlight kata aktif hanya untuk emphasis

### File dan baris

- `src/js/preview.js:213–231` — cabang active word tidak lagi memakai `settings.highlight`; tanpa mode emphasis aktif, warna aktif tetap `textColor`.

### Diff incremental mentah

```diff
@@
       } else if (emphasis === 'color_active') {
         span.style.color = preset.colors?.highlight ?? highlightColor;
         span.style.webkitTextFillColor = highlightColor;
-      } else if (settings.highlight) {
-        span.style.color = preset.colors?.highlight ?? highlightColor;
-        span.style.webkitTextFillColor = highlightColor;
       } else {
         span.style.color = textColor;
         span.style.webkitTextFillColor = textColor;
       }
```

## 8. Subtitle saat preview hasil burn

### File dan baris

- `src/js/main.js:195–215` — `renderPreviewText()` menyembunyikan subtitle dan keluar lebih awal ketika `burnedPreviewActive`.
- `src/js/main.js:217–223` — `updateClock()` tidak memanggil `renderPreviewText()` ketika preview burn aktif.
- `src/js/main.js:389–415` — `showBurnedPreview()` sudah menyetel `previewSubtitle.hidden = true`; fungsi ini tidak diubah pada tugas ini.

### Diff incremental mentah

```diff
@@ function renderPreviewText() {
+  if (burnedPreviewActive) {
+    previewSubtitle.hidden = true;
+    return;
+  }
+
   const { words, currentMs, settings } = state.get();
@@ function updateClock(milliseconds) {
   byId("current-time").textContent = formatTime(milliseconds);
   byId("total-time").textContent = formatTime(durationMs);
   byId("seek-slider").value = String(Math.min(milliseconds, durationMs) / 1000);
-  renderPreviewText();
+  if (!burnedPreviewActive) renderPreviewText();
 }
```

### `renderPreviewText()` terkini

```javascript
function renderPreviewText() {
  if (burnedPreviewActive) {
    previewSubtitle.hidden = true;
    return;
  }

  const { words, currentMs, settings } = state.get();
  const hasActiveGroup = renderPreview(previewSubtitle, words, currentMs, {
    ...settings,
    preset: selectedPreset(),
    wordsPerLine: effectiveWordsPerLine(),
  });
  if (!hasActiveGroup) {
    const placeholder = document.createElement("span");
    placeholder.className = "preview-placeholder";
    placeholder.textContent = words.length
      ? "Putar atau geser waktu untuk melihat subtitle"
      : "Pratinjau subtitle akan tampil di sini";
    previewSubtitle.append(placeholder);
  }
}
```

### `showBurnedPreview()` terkini

```javascript
function showBurnedPreview(path) {
  const convertFileSrc = window.__TAURI__?.core?.convertFileSrc;
  if (typeof convertFileSrc !== "function") return false;

  let source;
  try {
    source = convertFileSrc(path);
  } catch (error) {
    console.error("Video tersimpan, tetapi path pratinjau tidak dapat dikonversi:", error);
    return false;
  }

  pauseInternalTimer();
  video.pause();
  audio.pause();
  burnedPreviewActive = true;
  burnedVideoPath = path;
  video.hidden = false;
  audio.hidden = true;
  previewSubtitle.hidden = true;
  document.querySelector(".preview-tag").hidden = true;
  byId("show-source-video").hidden = false;
  video.src = source;
  video.load();
  state.update({ currentMs: 0, isPlaying: false });
  updatePlayButton(false);
  updateClock(0);
  return true;
}
```

## 9. Log geometri sementara

### File dan baris

- `src/js/preview.js:87–108` — membuat `activeVideo`, lalu mencatat `videoWidth`, `videoHeight`, ukuran stage, `scale`, dan `scaledFontSize` pada setiap render.
- `console.log` ini sementara dan belum dikomit.

### Diff incremental mentah

```diff
@@
   const stage = document.getElementById('preview-stage');
   const video = document.getElementById('video-player');
-  const videoRect = getVideoRect(stage, video && !video.hidden ? video : null);
+  const activeVideo = video && !video.hidden ? video : null;
+  const videoRect = getVideoRect(stage, activeVideo);
   const scale = videoRect.scale;
   const marginV = (preset.margin_v ?? 0) * scale;
   const marginLr = (preset.margin_lr ?? 0) * scale;
@@
   const rawFontSize = Number(font?.size ?? settings.fontSize);
   const baseFontSize = Number.isFinite(rawFontSize) && rawFontSize > 0 ? rawFontSize : 20;
   const scaledFontSize = Math.max(12, baseFontSize * scale);
 
+  console.log("renderPreview geometry", {
+    videoWidth: activeVideo?.videoWidth ?? 0,
+    videoHeight: activeVideo?.videoHeight ?? 0,
+    stageClientWidth: stage.clientWidth,
+    stageClientHeight: stage.clientHeight,
+    scale,
+    scaledFontSize,
+  });
+
   const rawOutline = Number(preset.outline ?? settings.outline);
```

## Output mentah validasi

### `node --test src/tests/preview.test.mjs`

Node tidak tersedia di PATH sistem. Untuk menjalankan perintah, Node v22.14.0 diunduh sementara dari distribusi resmi, checksum SHA256 diverifikasi terhadap `SHASUMS256.txt`, lalu file runtime sementara dihapus setelah tes.

```text
v22.14.0
TAP version 13
# Subtest: mengelompokkan satu kata per baris
ok 1 - mengelompokkan satu kata per baris
  ---
  duration_ms: 2.5655
  ...
# Subtest: mengelompokkan dua kata per baris
ok 2 - mengelompokkan dua kata per baris
  ---
  duration_ms: 0.2953
  ...
# Subtest: mengelompokkan tiga kata per baris
ok 3 - mengelompokkan tiga kata per baris
  ---
  duration_ms: 0.4456
  ...
# Subtest: mengembalikan array kosong untuk masukan kosong
ok 4 - mengembalikan array kosong untuk masukan kosong
  ---
  duration_ms: 0.1747
  ...
# Subtest: mempertahankan urutan kata dan tidak mengubah masukan
ok 5 - mempertahankan urutan kata dan tidak mengubah masukan
  ---
  duration_ms: 0.5058
  ...
# Subtest: menolak jumlah kata per baris di luar 1 sampai 3
ok 6 - menolak jumlah kata per baris di luar 1 sampai 3
  ---
  duration_ms: 0.6097
  ...
# Subtest: menghitung rect video portrait di stage landscape
ok 7 - menghitung rect video portrait di stage landscape
  ---
  duration_ms: 0.4166
  ...
# Subtest: menghitung rect video landscape
ok 8 - menghitung rect video landscape
  ---
  duration_ms: 0.2038
  ...
# Subtest: memakai ukuran referensi portrait jika videoWidth nol
ok 9 - memakai ukuran referensi portrait jika videoWidth nol
  ---
  duration_ms: 0.5254
  ...
1..9
# tests 9
# suites 0
# pass 9
# fail 0
# cancelled 0
# skipped 0
# todo 0
# duration_ms 242.7706
```

### `cargo fmt --all -- --check`

Output mentah: tidak ada stdout atau stderr. Exit code: `0`.

## Tidak bisa dijalankan / tidak diverifikasi

- Node sistem tidak tersedia di PATH; tes dijalankan menggunakan Node v22.14.0 sementara yang checksum-nya diverifikasi. Runtime sementara sudah dihapus.
- Preview burn dan kemunculan log belum diuji secara visual di aplikasi Tauri/WebView.
- Tes Node yang dijalankan tidak mencakup DOM rendering untuk mode emphasis atau guard `burnedPreviewActive`; output di atas hanya menunjukkan sembilan test yang ada di `src/tests/preview.test.mjs`.
- Test suite Rust tidak dijalankan pada tugas ini; hanya `cargo fmt --all -- --check` yang diminta dan dijalankan.

## Lanjutan permintaan poin 7–12

Laporan ini melanjutkan catatan di atas dan mempertahankan seluruh isinya. Perubahan baru pada lanjutan ini hanya `src/js/main.js` untuk observer ukuran stage; poin lain di bawah mencatat kode yang sudah ada atau audit read-only.

### 7. Highlight kata aktif hanya jika `preset.emphasis` bukan `"none"`

#### File dan baris

- `src/js/preview.js:209–235` — cabang active word memakai highlight untuk `fill`, `scale_active`, `underline_active`, dan `color_active`; cabang default menetapkan `textColor`. Tidak ada cabang `else if (settings.highlight)` untuk preset aktif.
- Tidak ada perubahan kode baru pada poin ini; kondisi tersebut sudah ada.

#### Diff terkait yang tercatat sebelumnya

```diff
@@
       } else if (emphasis === 'color_active') {
         span.style.color = preset.colors?.highlight ?? highlightColor;
         span.style.webkitTextFillColor = highlightColor;
-      } else if (settings.highlight) {
-        span.style.color = preset.colors?.highlight ?? highlightColor;
-        span.style.webkitTextFillColor = highlightColor;
       } else {
         span.style.color = textColor;
         span.style.webkitTextFillColor = textColor;
       }
```

### 8. Subtitle overlay disembunyikan saat preview burn

#### File dan baris

- `src/js/main.js:196–199` — `renderPreviewText()` menyembunyikan `#preview-subtitle` lalu keluar ketika `burnedPreviewActive`.
- `src/js/main.js:226–232` — `updateClock()` hanya memanggil `renderPreviewText()` saat preview burn tidak aktif.
- `src/js/main.js:398–425` — `showBurnedPreview()` menyembunyikan `#preview-subtitle`.
- Tidak ada perubahan kode baru pada poin ini; guard dan visibilitas tersebut sudah ada.

#### Diff terkait yang tercatat sebelumnya

```diff
@@ function renderPreviewText() {
+  if (burnedPreviewActive) {
+    previewSubtitle.hidden = true;
+    return;
+  }
+
   const { words, currentMs, settings } = state.get();
@@ function updateClock(milliseconds) {
   byId("current-time").textContent = formatTime(milliseconds);
   byId("total-time").textContent = formatTime(durationMs);
   byId("seek-slider").value = String(Math.min(milliseconds, durationMs) / 1000);
-  renderPreviewText();
+  if (!burnedPreviewActive) renderPreviewText();
 }
```

### 9. ResizeObserver untuk perubahan ukuran stage

#### File dan baris yang diubah

- `src/js/main.js:53` — simpan satu handle observer.
- `src/js/main.js:218–224` — observer dipasang secara idempoten; callback merender ulang bila preview sumber dan preset aktif.
- `src/js/main.js:1311` — setup dipanggil satu kali saat inisialisasi modul.

#### Diff mentah

```diff
@@
 let installedModelIds = new Set();
 let presetCache = [];
 let selectedPresetId = null;
+let previewStageResizeObserver = null;
@@
 function renderPreviewText() {
   if (burnedPreviewActive) {
     previewSubtitle.hidden = true;
@@
   }
 }
 
+function observePreviewStageResize() {
+  if (previewStageResizeObserver) return;
+  previewStageResizeObserver = new ResizeObserver(() => {
+    if (!burnedPreviewActive && selectedPreset()) renderPreviewText();
+  });
+  previewStageResizeObserver.observe(byId("preview-stage"));
+}
+
 function updateClock(milliseconds) {
@@
 updateSettingsFromControls();
 updatePreviewTag();
+observePreviewStageResize();
 byId("model-menu-status").textContent = isTauri()
```

### 10. PlayRes dan perbandingan skala preview/burn

#### File dan baris

- `caption-core/src/video.rs:101–116` — `parse_ffprobe_json()` membaca `width`/`height` dari stream video dan menukar dimensi untuk rotasi 90/270. File ini tidak menulis `PlayResX` atau `PlayResY`.
- `src-tauri/src/commands.rs:1484–1491` — jalur burn meneruskan `info.width` dan `info.height` ke `RenderRequest`.
- `caption-core/src/preset_render.rs:19–24` — faktor skala preset dihitung dari sisi pendek video relatif terhadap 1080.
- `caption-core/src/preset_render.rs:172–178` — renderer ASS menulis `PlayResX` dan `PlayResY` sama dengan `geometry.width` dan `geometry.height`.
- `src/js/preview.js:26–43` — preview memakai contain, dengan `scale = min(stageWidth / videoWidth, stageHeight / videoHeight)`.

#### Kode `caption-core/src/video.rs` apa adanya

```rust
    let mut width = vs
        .get("width")
        .and_then(|x| x.as_u64())
        .ok_or("ffprobe JSON: lebar video tidak ada")? as u32;
    let mut height = vs
        .get("height")
        .and_then(|x| x.as_u64())
        .ok_or("ffprobe JSON: tinggi video tidak ada")? as u32;

    // Rotasi: side_data displaymatrix rotation, atau tags.rotate.
    let rotation = detect_rotation(vs);
    if rotation == 90 || rotation == 270 {
        std::mem::swap(&mut width, &mut height);
    }
```

#### Kode jalur burn di `src-tauri/src/commands.rs` apa adanya

```rust
    let render_request = RenderRequest {
        words: request.words,
        preset_id: request.preset_id,
        width: info.width,
        height: info.height,
        words_per_line: Some(WordsPerLineWire::from(words_per_line)),
    };
    let ass = render_ass_impl(&render_request)?.ass;
```

#### Kode `VideoGeometry::scale()` di `caption-core/src/preset_render.rs` apa adanya

```rust
impl VideoGeometry {
    /// Skala terhadap acuan sisi pendek 1080.
    pub fn scale(&self) -> f64 {
        f64::from(self.width.min(self.height)) / 1080.0
    }
    pub fn is_portrait(&self) -> bool {
        self.height > self.width
    }
}
```

#### Kode pembentukan PlayRes di `caption-core/src/preset_render.rs` apa adanya

```rust
    let mut out = String::new();
    out.push_str("[Script Info]\n");
    out.push_str("; Script generated by Caption Maker (preset)\n");
    out.push_str("ScriptType: v4.00+\n");
    out.push_str(&format!("PlayResX: {}\n", geometry.width));
    out.push_str(&format!("PlayResY: {}\n", geometry.height));
    out.push_str("WrapStyle: 0\n");
    out.push_str("ScaledBorderAndShadow: yes\n\n");
```

#### Perbandingan yang diminta

`PlayResX/PlayResY` pada jalur burn adalah dimensi video hasil probe (setelah koreksi rotasi), bukan nilai tetap `1080x1920`. `previewScale` adalah rasio ukuran tampil contain terhadap ukuran sumber; `VideoGeometry::scale()` adalah `min(width, height) / 1080`. Keduanya berada pada ruang ukuran berbeda dan bukan nilai numerik yang sama. Pada preset render, ukuran font ASS juga dikalikan `VideoGeometry::scale()`; CSS preview mengalikan ukuran font preset dengan `previewScale`. Karena itu ukuran hasil burn yang ditampilkan kembali pada ukuran stage sama dengan preview hanya ketika sisi pendek input 1080, berdasarkan faktor font tersebut; pada dimensi sumber lain ada faktor tambahan `min(width, height) / 1080` pada burn. Poin ini merupakan perbandingan kode, bukan hasil pengukuran visual aplikasi.

#### Kode `getVideoRect()` preview apa adanya

```javascript
export function getVideoRect(stage, video) {
  const stageWidth = stage.clientWidth;
  const stageHeight = stage.clientHeight;
  const hasVideoDimensions = video?.videoWidth > 0 && video?.videoHeight > 0;
  const videoWidth = hasVideoDimensions ? video.videoWidth : 1080;
  const videoHeight = hasVideoDimensions ? video.videoHeight : 1920;
  const scale = Math.min(stageWidth / videoWidth, stageHeight / videoHeight);
  const width = videoWidth * scale;
  const height = videoHeight * scale;

  return {
    left: (stageWidth - width) / 2,
    top: (stageHeight - height) / 2,
    width,
    height,
    scale,
  };
}
```

### 11. Log geometri sementara

#### File dan baris

- `src/js/preview.js:99–106` — log mencetak `videoWidth`, `videoHeight`, `stage.clientWidth`, `stage.clientHeight`, `scale`, dan `scaledFontSize`.
- Tidak ada perubahan kode baru pada poin ini; log sementara sudah ada.

#### Diff terkait yang tercatat sebelumnya

```diff
@@
   const rawFontSize = Number(font?.size ?? settings.fontSize);
   const baseFontSize = Number.isFinite(rawFontSize) && rawFontSize > 0 ? rawFontSize : 20;
   const scaledFontSize = Math.max(12, baseFontSize * scale);
 
+  console.log("renderPreview geometry", {
+    videoWidth: activeVideo?.videoWidth ?? 0,
+    videoHeight: activeVideo?.videoHeight ?? 0,
+    stageClientWidth: stage.clientWidth,
+    stageClientHeight: stage.clientHeight,
+    scale,
+    scaledFontSize,
+  });
+
   const rawOutline = Number(preset.outline ?? settings.outline);
```

### 12. Fungsi DOM subtitle dan pemanggil `renderPreview()`

#### File dan baris

- `src/index.html:70–75` — elemen stage dan placeholder awal.
- `src/js/preview.js:74–242` — fungsi `renderPreview()` membuat `.subtitle-content` dan `.karaoke-word`.
- `src/js/main.js:196–215` — fungsi `renderPreviewText()` mengisi overlay dan membuat placeholder.
- Pencarian `renderPreview(` pada file aktif `src/js/*.js` menemukan satu pemanggilan, di `src/js/main.js:203`, dari dalam `renderPreviewText()`.
- Fungsi `showBurnedPreview()` mengaktifkan jalur video hasil burn dan menyembunyikan overlay; `showSourcePreview()` mengembalikan preview sumber dan menampilkan overlay.

#### Markup awal di `src/index.html` apa adanya

```html
            <div class="preview-stage" id="preview-stage">
              <video id="video-player" class="media-player" playsinline hidden aria-label="Pratinjau video lokal"></video>
              <audio id="audio-player" hidden aria-label="Pemutar audio lokal"></audio>
              <div id="preview-subtitle" class="subtitle-layer" aria-live="polite">
                <span class="preview-placeholder">Pratinjau subtitle akan tampil di sini</span>
              </div>
              <div class="stage-watermark" aria-hidden="true">CAPTION MAKER</div>
            </div>
```

#### `renderPreviewText()` di `src/js/main.js` apa adanya

```javascript
function renderPreviewText() {
  if (burnedPreviewActive) {
    previewSubtitle.hidden = true;
    return;
  }

  const { words, currentMs, settings } = state.get();
  const hasActiveGroup = renderPreview(previewSubtitle, words, currentMs, {
    ...settings,
    preset: selectedPreset(),
    wordsPerLine: effectiveWordsPerLine(),
  });
  if (!hasActiveGroup) {
    const placeholder = document.createElement("span");
    placeholder.className = "preview-placeholder";
    placeholder.textContent = words.length
      ? "Putar atau geser waktu untuk melihat subtitle"
      : "Pratinjau subtitle akan tampil di sini";
    previewSubtitle.append(placeholder);
  }
}
```

#### `renderPreview()` di `src/js/preview.js` apa adanya

```javascript
export function renderPreview(container, words, currentMs, settings) {
  const preset = settings.preset;
  if (!preset) return false;

  const font = preset.font;
  const textColor = preset.colors?.text ?? settings.textColor;
  const highlightColor = preset.colors?.highlight ?? settings.highlightColor;
  const outlineColor = preset.colors?.outline ?? "#000000";
  const shadowColor = preset.colors?.shadow ?? "#000000";
  const glow = preset.glow;
  const emphasis = preset.emphasis;
  const hasBox = Boolean(preset.box);

  const stage = document.getElementById('preview-stage');
  const video = document.getElementById('video-player');
  const activeVideo = video && !video.hidden ? video : null;
  const videoRect = getVideoRect(stage, activeVideo);
  const scale = videoRect.scale;
  const marginV = (preset.margin_v ?? 0) * scale;
  const marginLr = (preset.margin_lr ?? 0) * scale;

  const rawFontSize = Number(font?.size ?? settings.fontSize);
  const baseFontSize = Number.isFinite(rawFontSize) && rawFontSize > 0 ? rawFontSize : 20;
  const scaledFontSize = Math.max(12, baseFontSize * scale);

  console.log("renderPreview geometry", {
    videoWidth: activeVideo?.videoWidth ?? 0,
    videoHeight: activeVideo?.videoHeight ?? 0,
    stageClientWidth: stage.clientWidth,
    stageClientHeight: stage.clientHeight,
    scale,
    scaledFontSize,
  });

  const rawOutline = Number(preset.outline ?? settings.outline);
  const validOutline = Number.isFinite(rawOutline) && rawOutline >= 0 ? rawOutline : 0;
  const scaledOutline = Math.max(0, validOutline * scale);

  const shadow = preset.shadow ?? settings.shadow;

  // --- Ukuran dan posisi area video ---
  container.style.position = "absolute";
  container.style.left = `${videoRect.left}px`;
  container.style.top = `${videoRect.top}px`;
  container.style.width = `${videoRect.width}px`;
  container.style.height = `${videoRect.height}px`;
  container.style.right = "auto";
  container.style.bottom = "auto";
  container.style.transform = "none";
  container.style.boxSizing = "border-box";
  container.style.display = "flex";
  container.style.justifyContent = "center";
  container.style.alignItems = "flex-end";
  container.style.textAlign = "center";
  container.style.padding = `0 ${marginLr}px ${marginV}px`;
  container.style.pointerEvents = "none";
  container.style.zIndex = "10";

  // --- Font & Warna Dasar ---
  container.style.fontFamily = font ? `"${font.family}", Arial, sans-serif` : settings.font;
  container.style.fontSize = `${scaledFontSize}px`;
  container.style.fontWeight = font ? (font.bold ? "700" : "400") : "";
  container.style.fontStyle = font ? (font.italic ? "italic" : "normal") : "";
  container.style.letterSpacing = font ? `${(font.letter_spacing || 0) * scale}px` : "";
  container.style.color = preset.colors?.text ?? textColor;
  container.style.textTransform = font?.uppercase ? "uppercase" : "none";

  // --- Outline & Glow (Hanya jika tidak ada kotak) ---
  if (!hasBox) {
    container.style.webkitTextStroke = `${scaledOutline}px ${preset.colors?.outline ?? outlineColor}`;
    if (glow) { container.style.textShadow = `0 0 ${Math.max(4, glow.radius * scale)}px ${glow.color}`; } else if (shadow > 0) {
      container.style.textShadow = `0 ${shadow * scale}px ${shadow * 2 * scale}px ${shadowColor}`;
    } else {
      container.style.textShadow = "none";
    }
  } else {
    container.style.webkitTextStroke = "0px";
    container.style.textShadow = "none";
  }

  // --- Cari Grup Kata Aktif ---
  const wpl = preset.words_per_line || 1;
  let activeGroup = null;

  if (wpl === 1) {
    // Mode kata per kata
    activeGroup = words.find(w => currentMs >= w.start_ms && currentMs <= w.end_ms);
  } else {
    // Mode baris: cari grup yang mencakup currentMs
    for (let i = 0; i < words.length; i += wpl) {
      const group = words.slice(i, i + wpl);
      if (group.length > 0 && currentMs >= group[0].start_ms && currentMs <= group[group.length - 1].end_ms) {
        activeGroup = group;
        break;
      }
    }
  }

  if (!activeGroup) {
    container.innerHTML = '';
    return false;
  }

  const displayWords = Array.isArray(activeGroup) ? activeGroup : [activeGroup];

  // --- Buat Konten (Kotak atau Teks Biasa) ---
  const content = document.createElement("span");
  content.className = "subtitle-content";
  content.style.display = "inline-block";
  content.style.position = "relative";
  content.style.zIndex = "2";

  if (hasBox) {
    content.style.backgroundColor = preset.box.color;
    content.style.padding = `${Math.max(4, (preset.box.padding ?? 0) * scale)}px ${Math.max(8, (preset.box.padding ?? 0) * 1.5 * scale)}px`;
    content.style.borderRadius = "4px";
  }

  container.innerHTML = '';
  container.appendChild(content);

  // --- Render Setiap Kata ---
  displayWords.forEach((word, index) => {
    if (index > 0) content.append(document.createTextNode(" "));
    const span = document.createElement("span");
    span.className = "karaoke-word";

    let wordText = word.text;
    if (font?.uppercase) wordText = wordText.toUpperCase();
    span.textContent = wordText;

    span.style.display = "inline-block";
    span.style.position = "relative";
    span.style.zIndex = "3";

    const isActive = currentMs >= word.start_ms && currentMs <= word.end_ms;

    // --- Logika Emphasis (Penekanan) ---
    if (isActive) {
      if (emphasis === 'fill') {
        span.style.color = preset.colors?.highlight ?? highlightColor;
        span.style.webkitTextFillColor = highlightColor;
      } else if (emphasis === 'scale_active') {
        const scaleFactor = (preset.emphasis_scale || 118) / 100;
        span.style.transform = `scale(${scaleFactor})`;
        span.style.color = preset.colors?.highlight ?? highlightColor;
        span.style.webkitTextFillColor = highlightColor;
      } else if (emphasis === 'underline_active') {
        span.style.textDecoration = "underline";
        span.style.textDecorationColor = highlightColor;
        span.style.color = preset.colors?.highlight ?? highlightColor;
        span.style.webkitTextFillColor = highlightColor;
      } else if (emphasis === 'color_active') {
        span.style.color = preset.colors?.highlight ?? highlightColor;
        span.style.webkitTextFillColor = highlightColor;
      } else {
        span.style.color = textColor;
        span.style.webkitTextFillColor = textColor;
      }
    } else {
      span.style.color = textColor;
      span.style.webkitTextFillColor = textColor;
    }

    content.appendChild(span);
  });

  return true;
}
```

#### `showBurnedPreview()` di `src/js/main.js` apa adanya

```javascript
function showBurnedPreview(path) {
  const convertFileSrc = window.__TAURI__?.core?.convertFileSrc;
  if (typeof convertFileSrc !== "function") return false;

  let source;
  try {
    source = convertFileSrc(path);
  } catch (error) {
    console.error("Video tersimpan, tetapi path pratinjau tidak dapat dikonversi:", error);
    return false;
  }

  pauseInternalTimer();
  video.pause();
  audio.pause();
  burnedPreviewActive = true;
  burnedVideoPath = path;
  video.hidden = false;
  audio.hidden = true;
  previewSubtitle.hidden = true;
  document.querySelector(".preview-tag").hidden = true;
  byId("show-source-video").hidden = false;
  video.src = source;
  video.load();
  state.update({ currentMs: 0, isPlaying: false });
  updatePlayButton(false);
  updateClock(0);
  return true;
}
```

#### `showSourcePreview()` di `src/js/main.js` apa adanya

```javascript
function showSourcePreview() {
  if (!burnedPreviewActive) return;

  const media = state.get().media;
  video.pause();
  audio.pause();
  burnedPreviewActive = false;
  burnedVideoPath = null;
  video.removeAttribute("src");
  video.load();
  previewSubtitle.hidden = false;
  document.querySelector(".preview-tag").hidden = false;
  byId("show-source-video").hidden = true;

  if (media?.kind === "video") {
    video.hidden = false;
    audio.hidden = true;
    video.src = sourcePlaybackSrc;
    video.load();
  } else {
    video.removeAttribute("src");
    video.load();
    video.hidden = true;
    audio.hidden = !media;
    if (media?.kind === "audio") {
      audio.load();
    }
  }

  state.update({ currentMs: 0, isPlaying: false });
  updatePlayButton(false);
  const sourceElement = currentMediaElement();
  if (sourceElement?.readyState >= 1) updateMediaDuration(sourceElement);
  else updateClock(0);
}
```

#### Apakah dua jalur caption dapat tampil sekaligus?

Ada dua jalur yang dapat menampilkan caption pada waktu berbeda: teks yang dibakar ke video hasil burn, dan overlay DOM `#preview-subtitle` pada video/audio sumber. Pada jalur preview burn, `showBurnedPreview()` menyetel `burnedPreviewActive = true` dan `previewSubtitle.hidden = true`; `renderPreviewText()` juga langsung keluar jika flag aktif, sedangkan `updateClock()` tidak memanggil fungsi render tersebut. Pada jalur kembali ke sumber, `showSourcePreview()` menonaktifkan flag, menghapus sumber video burn, dan menampilkan kembali overlay. Berdasarkan kode tersebut, dua jalur tidak dimaksudkan tampil bersamaan.

### Output mentah validasi pada lanjutan ini

#### `node --test src/tests/preview.test.mjs`

Node sistem tidak tersedia di PATH. Node v22.14.0 sementara diunduh dari distribusi resmi, checksum SHA256 diverifikasi terhadap `SHASUMS256.txt`, tes dijalankan, lalu runtime sementara dihapus.

```text
TAP version 13
# Subtest: mengelompokkan satu kata per baris
ok 1 - mengelompokkan satu kata per baris
  ---
  duration_ms: 3.741
  ...
# Subtest: mengelompokkan dua kata per baris
ok 2 - mengelompokkan dua kata per baris
  ---
  duration_ms: 0.2648
  ...
# Subtest: mengelompokkan tiga kata per baris
ok 3 - mengelompokkan tiga kata per baris
  ---
  duration_ms: 0.3539
  ...
# Subtest: mengembalikan array kosong untuk masukan kosong
ok 4 - mengembalikan array kosong untuk masukan kosong
  ---
  duration_ms: 0.1513
  ...
# Subtest: mempertahankan urutan kata dan tidak mengubah masukan
ok 5 - mempertahankan urutan kata dan tidak mengubah masukan
  ---
  duration_ms: 0.4241
  ...
# Subtest: menolak jumlah kata per baris di luar 1 sampai 3
ok 6 - menolak jumlah kata per baris di luar 1 sampai 3
  ---
  duration_ms: 0.5338
  ...
# Subtest: menghitung rect video portrait di stage landscape
ok 7 - menghitung rect video portrait di stage landscape
  ---
  duration_ms: 0.3288
  ...
# Subtest: menghitung rect video landscape
ok 8 - menghitung rect video landscape
  ---
  duration_ms: 0.1603
  ...
# Subtest: memakai ukuran referensi portrait jika videoWidth nol
ok 9 - memakai ukuran referensi portrait jika videoWidth nol
  ---
  duration_ms: 0.4249
  ...
1..9
# tests 9
# suites 0
# pass 9
# fail 0
# cancelled 0
# skipped 0
# todo 0
# duration_ms 2612.2062
```

#### `cargo fmt --all -- --check`

```text
```

Proses selesai dengan exit code `0`; stdout dan stderr kosong.

## Tidak bisa dijalankan / tidak diverifikasi

- Node tidak tersedia di PATH sistem. `node --test src/tests/preview.test.mjs` dijalankan menggunakan Node v22.14.0 sementara; checksum SHA256 diverifikasi dan file runtime sementara dihapus.
- Tes Node tidak menguji DOM `ResizeObserver`, guard preview burn, atau render caption secara visual.
- Aplikasi Tauri/WebView tidak dijalankan untuk memverifikasi resize stage atau dua jalur preview secara visual.
- `cargo fmt --all -- --check` berhasil tanpa stdout/stderr. Test suite Rust tidak dijalankan karena tidak diminta.
- `console.log` geometri di `src/js/preview.js` tetap ada sebagai log sementara; tidak ada commit yang dibuat.
