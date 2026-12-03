# REKAP

## 1. Status repo

### `git status --short`
```text
 M REPORT.md
 M caption-core/src/preset_render.rs
 M caption-core/tests/ass_preset_tests.rs
 M src/js/preview.js
 M src/tests/preview.test.mjs
?? AUDIT_PREVIEW_FINAL.md
?? AUDIT_STATE.md
?? AUDIT_UI.md
?? AUdit_preview_video.md
?? PRESETS.md
?? REPORT_BATCH1.md
?? REPORT_BATCH3.md
?? REPORT_BATCH4.md
?? REPORT_PREVIEW_B2B.md
?? REPORT_backup_20261123_105216.md
?? audit_preset.md
?? audit_raw.md
?? audit_raw2.md
?? fix_api.js
?? fix_api.py
?? src-tauri/capabilities/default.json.bak
?? src-tauri/tauri.conf.json.bak
?? src/css/app.css.bak
?? src/index.html.bak
?? src/js/api.js.bak
?? src/js/main.js.bak
?? src/js/preview.js.bak
```

### `git log --oneline -10`
```text
ecc29a8 wip: preview, preset DTO, fonts, burn UI
7dc2072 docs: update THIRD_PARTY_NOTICES (FFmpeg pin, sidecar path, UTF-8)
06830ed fix(tauri): cari ffmpeg sidecar di samping exe aplikasi (sidecar_path)
e1fde6a chore(packaging): ffprobe sidecar, FFmpeg 9.1 dipin + cek SHA256, job rilis, identifier baru
bb1e4ae fix(tauri): add capabilities for dialog and fs plugins
45ac1c9 fix(config): explicitly list icon files in tauri bundle config
1abdeb0 feat(icon): generate complete icon set with Tauri CLI
ec5db44 fix(icon): use 256x256 icon.ico for WiX MSI bundling
a00a60a chore(icon): add Windows icon.ico for Tauri bundling
7374b7b fix(ci): download FFmpeg sidecar and limit CI to caption-core
```

### File `*.bak`, `fix_api.js`, dan `fix_api.py` yang ditemukan
- fix_api.js
- fix_api.py
- src\css\app.css.bak
- src\index.html.bak
- src\js\api.js.bak
- src\js\main.js.bak
- src\js\preview.js.bak
- src-tauri\capabilities\default.json.bak
- src-tauri\tauri.conf.json.bak
- target\debug\build\caption-tauri\102216296defcb99\out\tauri-codegen-assets\3eecc047574b33296529a6b9d50c7f1b26796a39656239b3b7d6804ce583da38.bak
- target\debug\build\caption-tauri\102216296defcb99\out\tauri-codegen-assets\5201bba7b28cabb2390f50bec71644fd236875353a0b3d3a3fcd1537cff55f00.bak
- target\debug\build\caption-tauri\102216296defcb99\out\tauri-codegen-assets\e048140586384beca94f0fc3e1d47e58ba84245769a55be03f72a7ad615e43ca.bak
- target\debug\build\caption-tauri\102216296defcb99\out\tauri-codegen-assets\ee66c933a00c162e4ff08afafd10a36d8ec9870e940ec366636942878b7a0600.bak
- target\debug\build\caption-tauri\102216296defcb99\out\tauri-codegen-assets\fed77d547bc5d6dc4cf63198cae782f70dceb902afe0223f463193e06fe4ec26.bak
- target\debug\build\caption-tauri\8275b48d9bc19e8b\out\tauri-codegen-assets\3eecc047574b33296529a6b9d50c7f1b26796a39656239b3b7d6804ce583da38.bak
- target\debug\build\caption-tauri\8275b48d9bc19e8b\out\tauri-codegen-assets\5201bba7b28cabb2390f50bec71644fd236875353a0b3d3a3fcd1537cff55f00.bak
- target\debug\build\caption-tauri\8275b48d9bc19e8b\out\tauri-codegen-assets\e048140586384beca94f0fc3e1d47e58ba84245769a55be03f72a7ad615e43ca.bak
- target\debug\build\caption-tauri\8275b48d9bc19e8b\out\tauri-codegen-assets\ee66c933a00c162e4ff08afafd10a36d8ec9870e940ec366636942878b7a0600.bak
- target\debug\build\caption-tauri\a9395d013ecc53d8\out\tauri-codegen-assets\3eecc047574b33296529a6b9d50c7f1b26796a39656239b3b7d6804ce583da38.bak
- target\debug\build\caption-tauri\a9395d013ecc53d8\out\tauri-codegen-assets\5201bba7b28cabb2390f50bec71644fd236875353a0b3d3a3fcd1537cff55f00.bak
- target\debug\build\caption-tauri\a9395d013ecc53d8\out\tauri-codegen-assets\e048140586384beca94f0fc3e1d47e58ba84245769a55be03f72a7ad615e43ca.bak
- target\debug\build\caption-tauri\a9395d013ecc53d8\out\tauri-codegen-assets\ee66c933a00c162e4ff08afafd10a36d8ec9870e940ec366636942878b7a0600.bak
- target\debug\build\caption-tauri\d5077bdfc3b063a0\out\tauri-codegen-assets\3eecc047574b33296529a6b9d50c7f1b26796a39656239b3b7d6804ce583da38.bak
- target\debug\build\caption-tauri\d5077bdfc3b063a0\out\tauri-codegen-assets\5201bba7b28cabb2390f50bec71644fd236875353a0b3d3a3fcd1537cff55f00.bak
- target\debug\build\caption-tauri\d5077bdfc3b063a0\out\tauri-codegen-assets\e048140586384beca94f0fc3e1d47e58ba84245769a55be03f72a7ad615e43ca.bak
- target\debug\build\caption-tauri\d5077bdfc3b063a0\out\tauri-codegen-assets\ee66c933a00c162e4ff08afafd10a36d8ec9870e940ec366636942878b7a0600.bak
- target\debug\build\caption-tauri\dd63f5b490861bee\out\tauri-codegen-assets\3eecc047574b33296529a6b9d50c7f1b26796a39656239b3b7d6804ce583da38.bak
- target\debug\build\caption-tauri\dd63f5b490861bee\out\tauri-codegen-assets\5201bba7b28cabb2390f50bec71644fd236875353a0b3d3a3fcd1537cff55f00.bak
- target\debug\build\caption-tauri\dd63f5b490861bee\out\tauri-codegen-assets\e048140586384beca94f0fc3e1d47e58ba84245769a55be03f72a7ad615e43ca.bak
- target\debug\build\caption-tauri\dd63f5b490861bee\out\tauri-codegen-assets\ee66c933a00c162e4ff08afafd10a36d8ec9870e940ec366636942878b7a0600.bak
- target\debug\build\caption-tauri\dd63f5b490861bee\out\tauri-codegen-assets\fed77d547bc5d6dc4cf63198cae782f70dceb902afe0223f463193e06fe4ec26.bak
- target\debug\build\caption-tauri\e768ab6901342019\out\tauri-codegen-assets\3eecc047574b33296529a6b9d50c7f1b26796a39656239b3b7d6804ce583da38.bak
- target\debug\build\caption-tauri\e768ab6901342019\out\tauri-codegen-assets\5201bba7b28cabb2390f50bec71644fd236875353a0b3d3a3fcd1537cff55f00.bak
- target\debug\build\caption-tauri\e768ab6901342019\out\tauri-codegen-assets\e048140586384beca94f0fc3e1d47e58ba84245769a55be03f72a7ad615e43ca.bak
- target\debug\build\caption-tauri\e768ab6901342019\out\tauri-codegen-assets\ee66c933a00c162e4ff08afafd10a36d8ec9870e940ec366636942878b7a0600.bak
- target\debug\build\caption-tauri\e768ab6901342019\out\tauri-codegen-assets\fed77d547bc5d6dc4cf63198cae782f70dceb902afe0223f463193e06fe4ec26.bak
- target\debug\build\caption-tauri\f1b93e3cb1c6518e\out\tauri-codegen-assets\3eecc047574b33296529a6b9d50c7f1b26796a39656239b3b7d6804ce583da38.bak
- target\debug\build\caption-tauri\f1b93e3cb1c6518e\out\tauri-codegen-assets\5201bba7b28cabb2390f50bec71644fd236875353a0b3d3a3fcd1537cff55f00.bak
- target\debug\build\caption-tauri\f1b93e3cb1c6518e\out\tauri-codegen-assets\e048140586384beca94f0fc3e1d47e58ba84245769a55be03f72a7ad615e43ca.bak
- target\debug\build\caption-tauri\f1b93e3cb1c6518e\out\tauri-codegen-assets\ee66c933a00c162e4ff08afafd10a36d8ec9870e940ec366636942878b7a0600.bak
- target\debug\build\caption-tauri\f497cc522599eed5\out\tauri-codegen-assets\3eecc047574b33296529a6b9d50c7f1b26796a39656239b3b7d6804ce583da38.bak
- target\debug\build\caption-tauri\f497cc522599eed5\out\tauri-codegen-assets\5201bba7b28cabb2390f50bec71644fd236875353a0b3d3a3fcd1537cff55f00.bak
- target\debug\build\caption-tauri\f497cc522599eed5\out\tauri-codegen-assets\e048140586384beca94f0fc3e1d47e58ba84245769a55be03f72a7ad615e43ca.bak
- target\debug\build\caption-tauri\f497cc522599eed5\out\tauri-codegen-assets\ee66c933a00c162e4ff08afafd10a36d8ec9870e940ec366636942878b7a0600.bak

## 2. Kode lengkap (verbatim)

### src/js/preview.js:1-287
```js
const previewFontFamilies = ["Poppins ExtraBold", "Poppins", "Anton", "Bangers"];
const pendingFontLoads = new Map();
let fontChecksPromise = null;
let fontChecksLogged = false;

function loadFontDescriptor(descriptor) {
  const pending = pendingFontLoads.get(descriptor);
  if (pending) return pending;

  const loading = Promise.resolve()
    .then(() => document.fonts.load(descriptor))
    .finally(() => pendingFontLoads.delete(descriptor));
  pendingFontLoads.set(descriptor, loading);
  return loading;
}

export function loadPreviewFont(preset) {
  const family = preset?.font?.family;
  const size = Number(preset?.font?.size);
  if (!family || !Number.isFinite(size) || size <= 0) return Promise.resolve();

  return loadFontDescriptor(`${size}px "${family}"`).then(() => {
    if (fontChecksLogged) return;
    if (!fontChecksPromise) {
      const descriptors = previewFontFamilies
        .filter((name) => name !== family)
        .map((name) => `${size}px "${name}"`);
      fontChecksPromise = Promise.all(descriptors.map(loadFontDescriptor))
        .then(() => {
          const availability = Object.fromEntries(
            previewFontFamilies.map((name) => [
              name,
              document.fonts.check(`${size}px "${name}"`),
            ]),
          );
          console.log("Preview font checks", availability);
          fontChecksLogged = true;
        })
        .catch((error) => {
          fontChecksPromise = null;
          throw error;
        });
    }
    return fontChecksPromise;
  });
}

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

export function computePreviewMetrics({ rect, videoWidth, videoHeight, preset, settings = {} }) {
  const hasVideoDimensions =
    Number.isFinite(videoWidth) &&
    videoWidth > 0 &&
    Number.isFinite(videoHeight) &&
    videoHeight > 0;
  const vw = hasVideoDimensions ? videoWidth : 1080;
  const vh = hasVideoDimensions ? videoHeight : 1920;
  const assScale = Math.min(vw, vh) / 1080;
  const previewScale = rect.scale * assScale;

  const rawFontSize = Number(preset.font?.size ?? settings.fontSize);
  const fontSize = Number.isFinite(rawFontSize) && rawFontSize > 0 ? rawFontSize : 20;
  const rawOutline = Number(preset.outline ?? settings.outline);
  const outline = Number.isFinite(rawOutline) && rawOutline >= 0 ? rawOutline : 0;
  const rawShadow = Number(preset.shadow ?? settings.shadow);
  const shadow = Number.isFinite(rawShadow) && rawShadow > 0 ? rawShadow * previewScale : 0;

  return {
    assScale,
    previewScale,
    fontSize: fontSize * previewScale,
    outline: outline * previewScale,
    shadow,
    letterSpacing: Number(preset.font?.letter_spacing ?? 0) * previewScale,
    boxPadding: Number(preset.box?.padding ?? 0) * previewScale,
    marginLr: Number(preset.margin_lr ?? 0) * previewScale,
    marginV:
      vh > vw
        ? Number(preset.margin_v ?? 0) * previewScale
        : rect.height * 0.08,
    glowRadius: Number(preset.glow?.radius ?? 0) * previewScale,
  };
}

export function groupWords(words, n) {
  if (![1, 2, 3, "sentence"].includes(n)) {
    throw new RangeError("Jumlah kata per baris harus 1, 2, 3, atau sentence.");
  }

  if (n === "sentence") {
    const groups = [];
    let current = [];
    words.forEach((word, index) => {
      current.push(word);
      const endsWithPunctuation = /[.?!]$/.test(word.text.trimEnd());
      const next = words[index + 1];
      const hasLargeGap = next && next.start_ms - word.end_ms >= 700;
      if (endsWithPunctuation || hasLargeGap || current.length >= 8) {
        groups.push(current);
        current = [];
      }
    });
    if (current.length > 0) groups.push(current);
    return groups;
  }

  const groups = [];
  for (let index = 0; index < words.length; index += n) {
    groups.push(words.slice(index, index + n));
  }
  return groups;
}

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
  const metrics = computePreviewMetrics({
    rect: videoRect,
    videoWidth: activeVideo?.videoWidth,
    videoHeight: activeVideo?.videoHeight,
    preset,
    settings,
  });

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
  container.style.padding = `0 ${metrics.marginLr}px ${metrics.marginV}px`;
  container.style.pointerEvents = "none";
  container.style.zIndex = "10";

  // --- Font & Warna Dasar ---
  container.style.fontFamily = font ? `"${font.family}", Arial, sans-serif` : settings.font;
  container.style.fontSize = `${metrics.fontSize}px`;
  container.style.fontWeight = font ? (font.bold ? "700" : "400") : "";
  container.style.fontStyle = font ? (font.italic ? "italic" : "normal") : "";
  container.style.letterSpacing = font ? `${metrics.letterSpacing}px` : "";
  container.style.color = preset.colors?.text ?? textColor;
  container.style.textTransform = font?.uppercase ? "uppercase" : "none";

  // --- Outline & Glow (Hanya jika tidak ada kotak) ---
  if (!hasBox) {
    container.style.webkitTextStroke = `${metrics.outline}px ${preset.colors?.outline ?? outlineColor}`;
    if (glow) { container.style.textShadow = `0 0 ${metrics.glowRadius}px ${glow.color}`; } else if (metrics.shadow > 0) {
      container.style.textShadow = `0 ${metrics.shadow}px ${metrics.shadow * 2}px ${shadowColor}`;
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
    content.style.padding = `${metrics.boxPadding}px`;
    content.style.borderRadius = "0";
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

### caption-core/src/preset.rs:1-259
```rust
//! Skema preset gaya caption dan pemuatan 12 preset bawaan.
//!
//! Semua ukuran dalam piksel pada acuan sisi pendek 1080; renderer yang
//! bertanggung jawab menskalakan sesuai geometri video aktual.

use serde::{Deserialize, Serialize};

use crate::model::WordsPerLine;

/// Keluarga font yang dipakai preset.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct PresetFont {
    pub family: String,
    pub file: String,
    pub size: u32,
    pub bold: bool,
    pub italic: bool,
    pub uppercase: bool,
    pub letter_spacing: i32,
}

/// Warna dalam format `#RRGGBB` atau `#RRGGBBAA`.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct PresetColors {
    pub text: String,
    pub highlight: String,
    pub outline: String,
    pub shadow: String,
}

/// Kotak latar opsional (BorderStyle=3).
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct PresetBox {
    pub color: String,
    pub padding: u32,
}

/// Glow opsional (event layer tambahan dengan outline berwarna).
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct PresetGlow {
    pub color: String,
    pub radius: u32,
}

/// Mode penekanan kata.
#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum Emphasis {
    None,
    Fill,
    ColorActive,
    UnderlineActive,
    ScaleActive,
}

/// Kategori preset (untuk pengelompokan di `--list-presets`).
#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum PresetCategory {
    KataPerKata,
    BarisBergaya,
    PenekananKata,
}

impl PresetCategory {
    pub fn as_str(self) -> &'static str {
        match self {
            Self::KataPerKata => "kata_per_kata",
            Self::BarisBergaya => "baris_bergaya",
            Self::PenekananKata => "penekanan_kata",
        }
    }
}

/// Satu preset gaya caption.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct StylePreset {
    pub id: String,
    pub name: String,
    pub category: PresetCategory,
    pub font: PresetFont,
    pub colors: PresetColors,
    pub outline: u32,
    pub shadow: u32,
    pub blur: u32,
    #[serde(rename = "box")]
    pub box_: Option<PresetBox>,
    pub glow: Option<PresetGlow>,
    pub emphasis: Emphasis,
    pub emphasis_scale: Option<u32>,
    pub words_per_line: u8,
    pub alignment: u8,
    pub margin_v: u32,
    pub margin_lr: u32,
}

// Serde butuh nama JSON "box" tetapi "box" adalah keyword di Rust.
// Solusi: pakai field `box_` di Rust + rename ke "box" di JSON.
impl StylePreset {
    /// Helper untuk tes/CLI: apakah preset valid (dipanggil lewat `validate`).
    pub fn words_per_line_enum(&self) -> Result<WordsPerLine, String> {
        match self.words_per_line {
            1 => Ok(WordsPerLine::One),
            2 => Ok(WordsPerLine::Two),
            3 => Ok(WordsPerLine::Three),
            other => Err(format!("words_per_line harus 1..=3, dapat {other}")),
        }
    }
}

/// 12 preset bawaan, ditanam ke binary lewat `include_str!`.
const PRESETS_JSON: &[&str] = &[
    include_str!("../presets/kata-tebal-putih.json"),
    include_str!("../presets/kata-kotak-merah.json"),
    include_str!("../presets/kata-anton-kuning.json"),
    include_str!("../presets/kata-bangers.json"),
    include_str!("../presets/baris-kotak-hitam.json"),
    include_str!("../presets/baris-kotak-kuning.json"),
    include_str!("../presets/baris-neon-mint.json"),
    include_str!("../presets/baris-isi-kuning.json"),
    include_str!("../presets/tekan-warna-kuning.json"),
    include_str!("../presets/tekan-garis-bawah.json"),
    include_str!("../presets/tekan-besar.json"),
    include_str!("../presets/tekan-ungu-kotak-gelap.json"),
];

/// Muat semua preset bawaan. Gagal hanya jika JSON tertanam rusak (bug build).
pub fn builtin_presets() -> Result<Vec<StylePreset>, String> {
    let mut out = Vec::with_capacity(PRESETS_JSON.len());
    for (i, raw) in PRESETS_JSON.iter().enumerate() {
        let p: StylePreset = serde_json::from_str(raw)
            .map_err(|e| format!("preset ke-{i} JSON tidak valid: {e}"))?;
        validate_preset(&p)?;
        out.push(p);
    }
    // Cek id unik.
    for i in 0..out.len() {
        for j in (i + 1)..out.len() {
            if out[i].id == out[j].id {
                return Err(format!("id preset duplikat: {}", out[i].id));
            }
        }
    }
    Ok(out)
}

/// Cari preset berdasarkan id.
pub fn find_preset(id: &str) -> Result<StylePreset, String> {
    builtin_presets()?
        .into_iter()
        .find(|p| p.id == id)
        .ok_or_else(|| format!("preset '{id}' tidak ditemukan"))
}

/// Validasi semua field dengan pesan error yang menyebut nama field.
pub fn validate_preset(p: &StylePreset) -> Result<(), String> {
    if p.id.is_empty() {
        return Err("field 'id' tidak boleh kosong".into());
    }
    if p.name.is_empty() {
        return Err(format!("field 'name' pada preset '{}' kosong", p.id));
    }
    if p.font.family.is_empty() {
        return Err(format!("field 'font.family' pada preset '{}' kosong", p.id));
    }
    if p.font.file.is_empty() {
        return Err(format!("field 'font.file' pada preset '{}' kosong", p.id));
    }
    if p.font.size == 0 || p.font.size > 400 {
        return Err(format!(
            "field 'font.size' pada preset '{}' harus 1..=400, dapat {}",
            p.id, p.font.size
        ));
    }
    if !(-50..=50).contains(&p.font.letter_spacing) {
        return Err(format!(
            "field 'font.letter_spacing' pada preset '{}' di luar -50..=50",
            p.id
        ));
    }
    for (field, value) in [
        ("colors.text", &p.colors.text),
        ("colors.highlight", &p.colors.highlight),
        ("colors.outline", &p.colors.outline),
        ("colors.shadow", &p.colors.shadow),
    ] {
        validate_color(field, value, &p.id)?;
    }
    if let Some(b) = &p.box_ {
        validate_color("box.color", &b.color, &p.id)?;
        if b.padding > 200 {
            return Err(format!("field 'box.padding' pada preset '{}' > 200", p.id));
        }
    }
    if let Some(g) = &p.glow {
        validate_color("glow.color", &g.color, &p.id)?;
        if g.radius == 0 || g.radius > 100 {
            return Err(format!(
                "field 'glow.radius' pada preset '{}' harus 1..=100",
                p.id
            ));
        }
    }
    if p.outline > 100 {
        return Err(format!("field 'outline' pada preset '{}' > 100", p.id));
    }
    if p.shadow > 100 {
        return Err(format!("field 'shadow' pada preset '{}' > 100", p.id));
    }
    if p.blur > 100 {
        return Err(format!("field 'blur' pada preset '{}' > 100", p.id));
    }
    if !(1..=3).contains(&p.words_per_line) {
        return Err(format!(
            "field 'words_per_line' pada preset '{}' harus 1..=3",
            p.id
        ));
    }
    if !(1..=9).contains(&p.alignment) {
        return Err(format!(
            "field 'alignment' pada preset '{}' harus 1..=9 (numpad)",
            p.id
        ));
    }
    if p.margin_v > 2000 {
        return Err(format!("field 'margin_v' pada preset '{}' > 2000", p.id));
    }
    if p.margin_lr > 2000 {
        return Err(format!("field 'margin_lr' pada preset '{}' > 2000", p.id));
    }
    if p.emphasis == Emphasis::ScaleActive {
        let s = p.emphasis_scale.ok_or_else(|| {
            format!(
                "field 'emphasis_scale' wajib diisi saat emphasis=scale_active (preset '{}')",
                p.id
            )
        })?;
        if !(100..=200).contains(&s) {
            return Err(format!(
                "field 'emphasis_scale' pada preset '{}' harus 100..=200",
                p.id
            ));
        }
    }
    Ok(())
}

fn validate_color(field: &str, value: &str, preset_id: &str) -> Result<(), String> {
    let ok = (value.len() == 7 || value.len() == 9)
        && value.starts_with('#')
        && value[1..].chars().all(|c| c.is_ascii_hexdigit());
    if ok {
        Ok(())
    } else {
        Err(format!(
            "field '{field}' pada preset '{preset_id}' bukan '#RRGGBB' atau '#RRGGBBAA': {value}"
        ))
    }
}
```

### caption-core/src/preset_render.rs:1-297
```rust
//! Renderer ASS berbasis preset gaya.
//!
//! Tidak mengubah `ass.rs` lama: modul ini menyediakan jalur baru
//! `render_ass_with_preset` untuk mode emphasis dan fitur preset.
//! Semua ukuran preset dalam piksel acuan sisi pendek 1080.

use crate::model::{Group, WordsPerLine};
use crate::preset::{Emphasis, StylePreset};

/// Geometri video sebenarnya (setelah rotasi).
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct VideoGeometry {
    pub width: u32,
    pub height: u32,
}

impl VideoGeometry {
    /// Skala terhadap acuan sisi pendek 1080.
    pub fn scale(&self) -> f64 {
        f64::from(self.width.min(self.height)) / 1080.0
    }
    pub fn is_portrait(&self) -> bool {
        self.height > self.width
    }
}

/// Opsi tambahan untuk render preset.
#[derive(Debug, Clone, Copy, Default)]
pub struct PresetOptions {
    /// Override `words_per_line` dari preset (None = pakai preset).
    pub words_per_line: Option<WordsPerLine>,
}

/// Karakter teks yang harus di-escape di ASS.
fn escape_text(s: &str) -> String {
    s.replace('\\', "\\\\")
        .replace('{', "\\{")
        .replace('}', "\\}")
        .replace('\n', "\\N")
}

/// Konversi "#RRGGBB" / "#RRGGBBAA" ke `&HAABBGGRR&`.
/// Alpha ASS terbalik: input AA (0=transparan..FF=opak) → ASS AA (00=opak..FF=transparan).
pub fn ass_color_from_hex(hex: &str) -> Result<String, String> {
    let h = hex.strip_prefix('#').unwrap_or(hex);
    let (rgb, aa) = match h.len() {
        6 => (h, "FF"),
        8 => (&h[..6], &h[6..]),
        _ => return Err(format!("warna tidak valid: {hex}")),
    };
    let r = u8::from_str_radix(&rgb[0..2], 16).map_err(|_| format!("warna tidak valid: {hex}"))?;
    let g = u8::from_str_radix(&rgb[2..4], 16).map_err(|_| format!("warna tidak valid: {hex}"))?;
    let b = u8::from_str_radix(&rgb[4..6], 16).map_err(|_| format!("warna tidak valid: {hex}"))?;
    let a_in = u8::from_str_radix(aa, 16).map_err(|_| format!("warna tidak valid: {hex}"))?;
    let a_ass = 255 - a_in;
    Ok(format!("&H{a_ass:02X}{b:02X}{g:02X}{r:02X}&"))
}

/// Format timestamp ASS `H:MM:SS.cc`.
fn timestamp(ms: u32) -> String {
    let cs = ms / 10;
    let h = cs / 360_000;
    let m = (cs % 360_000) / 6_000;
    let s = (cs % 6_000) / 100;
    let centi = cs % 100;
    format!("{h}:{m:02}:{s:02}.{centi:02}")
}

/// Bangun teks satu grup dengan seluruh kata, kata ke-`active` diberi override.
fn build_group_text(preset: &StylePreset, group: &Group, active: Option<usize>) -> String {
    let mut out = String::new();
    for (i, w) in group.words.iter().enumerate() {
        if i > 0 {
            out.push(' ');
        }
        let text = if preset.font.uppercase {
            w.text.to_uppercase()
        } else {
            w.text.clone()
        };
        let text = escape_text(&text);
        match active {
            Some(a) if a == i => {
                let mut tags = String::new();
                match preset.emphasis {
                    Emphasis::ColorActive => {
                        let c = ass_color_from_hex(&preset.colors.highlight).unwrap_or_default();
                        tags.push_str(&format!("\\c{c}"));
                    }
                    Emphasis::UnderlineActive => {
                        let c = ass_color_from_hex(&preset.colors.highlight).unwrap_or_default();
                        tags.push_str(&format!("\\c{c}\\u1"));
                    }
                    Emphasis::ScaleActive => {
                        let c = ass_color_from_hex(&preset.colors.highlight).unwrap_or_default();
                        let s = preset.emphasis_scale.unwrap_or(100);
                        tags.push_str(&format!("\\c{c}\\fscx{s}\\fscy{s}"));
                    }
                    _ => {}
                }
                out.push_str(&format!("{{{tags}}}{text}"));
            }
            _ => out.push_str(&text),
        }
    }
    out
}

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
        back,
        preset.alignment,
        margin_lr,
        margin_lr,
        margin_v
    )
}

/// Render ASS lengkap berdasarkan preset.
pub fn render_ass_with_preset(
    groups: &[Group],
    preset: &StylePreset,
    geometry: VideoGeometry,
    options: &PresetOptions,
) -> String {
    let per_line = options.words_per_line.or(preset.words_per_line_enum().ok());

    let regrouped: Vec<Group> = match per_line {
        Some(WordsPerLine::Sentence) => groups.to_vec(),
        Some(per_line) => groups
            .iter()
            .flat_map(|g| g.words.iter().cloned())
            .collect::<Vec<_>>()
            .chunks(per_line.get())
            .map(|chunk| Group {
                words: chunk.to_vec(),
            })
            .collect(),
        None => Vec::new(),
    };

    let mut out = String::new();
    out.push_str("[Script Info]\n");
    out.push_str("; Script generated by Caption Maker (preset)\n");
    out.push_str("ScriptType: v4.00+\n");
    out.push_str(&format!("PlayResX: {}\n", geometry.width));
    out.push_str(&format!("PlayResY: {}\n", geometry.height));
    out.push_str("WrapStyle: 0\n");
    out.push_str("ScaledBorderAndShadow: yes\n\n");
    out.push_str("[V4+ Styles]\n");
    out.push_str("Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n");
    out.push_str(&build_style_line(preset, &geometry));
    out.push('\n');
    out.push_str("\n[Events]\n");
    out.push_str(
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n",
    );

    let glow_layer = preset.glow.is_some();

    for group in &regrouped {
        if group.words.is_empty() {
            continue;
        }
        match preset.emphasis {
            Emphasis::None | Emphasis::Fill => {
                if glow_layer {
                    render_glow_events(&mut out, preset, group, &geometry);
                }
                let text = match preset.emphasis {
                    Emphasis::Fill => build_fill_text(preset, group, &geometry),
                    _ => build_group_text(preset, group, None),
                };
                out.push_str(&format!(
                    "Dialogue: 1,{},{},Default,,0,0,0,,{}\n",
                    timestamp(group.start_ms()),
                    timestamp(group.end_ms()),
                    text
                ));
            }
            Emphasis::ColorActive | Emphasis::UnderlineActive | Emphasis::ScaleActive => {
                for (i, _) in group.words.iter().enumerate() {
                    let start = group.words[i].start_ms;
                    let end = if i + 1 < group.words.len() {
                        group.words[i + 1].start_ms
                    } else {
                        group.words.last().unwrap().end_ms
                    };
                    if glow_layer {
                        render_glow_single(&mut out, preset, group, start, end, &geometry);
                    }
                    let text = build_group_text(preset, group, Some(i));
                    out.push_str(&format!(
                        "Dialogue: 1,{},{},Default,,0,0,0,,{}\n",
                        timestamp(start),
                        timestamp(end),
                        text
                    ));
                }
            }
        }
    }
    out
}

fn build_fill_text(preset: &StylePreset, group: &Group, _geom: &VideoGeometry) -> String {
    let mut out = String::new();
    let mut cumulative_cs = 0_i64;
    let group_start = i64::from(group.start_ms());
    for w in &group.words {
        let start = i64::from(w.start_ms);
        let end = i64::from(w.end_ms);
        let gap_cs = (start - group_start).max(0) / 10 - cumulative_cs;
        if gap_cs > 0 {
            out.push_str(&format!("{{\\k{gap_cs}}}"));
            cumulative_cs += gap_cs;
        }
        let end_cs = (end - group_start).max(0) / 10;
        let word_cs = (end_cs - cumulative_cs).max(0);
        out.push_str(&format!("{{\\kf{word_cs}}}"));
        let text = if preset.font.uppercase {
            w.text.to_uppercase()
        } else {
            w.text.clone()
        };
        out.push_str(&escape_text(&text));
        out.push(' ');
        cumulative_cs += word_cs;
    }
    out.trim_end().to_owned()
}

fn render_glow_events(
    out: &mut String,
    preset: &StylePreset,
    group: &Group,
    geometry: &VideoGeometry,
) {
    let g = preset.glow.as_ref().unwrap();
    let c = ass_color_from_hex(&g.color).unwrap_or("&H00000000&".into());
    let r = (f64::from(g.radius) * geometry.scale()).round() as u32;
    let text = build_group_text(preset, group, None);
    out.push_str(&format!(
        "Dialogue: 0,{},{},Default,,0,0,0,,{{\\bord{r}\\blur{r}\\c{c}\\3c{c}}}{text}\n",
        timestamp(group.start_ms()),
        timestamp(group.end_ms()),
    ));
}

fn render_glow_single(
    out: &mut String,
    preset: &StylePreset,
    group: &Group,
    start: u32,
    end: u32,
    geometry: &VideoGeometry,
) {
    let g = preset.glow.as_ref().unwrap();
    let c = ass_color_from_hex(&g.color).unwrap_or("&H00000000&".into());
    let r = (f64::from(g.radius) * geometry.scale()).round() as u32;
    let text = build_group_text(preset, group, None);
    out.push_str(&format!(
        "Dialogue: 0,{},{},Default,,0,0,0,,{{\\bord{r}\\blur{r}\\c{c}\\3c{c}}}{text}\n",
        timestamp(start),
        timestamp(end),
    ));
}
```

### src/js/main.js:113-115
```js
function selectedPreset() {
  return presetCache.find((preset) => preset.id === selectedPresetId);
}
```

### src/js/main.js:138-147
```js
function selectPreset(id) {
  if (taskBusy()) return;
  showSourcePreview();
  selectedPresetId = id;
  document.querySelectorAll("#preset-gallery .preset-item").forEach((el) => {
    el.classList.toggle("active", el.dataset.presetId === id);
  });
  syncWordsPerLineControl();
  renderPreviewText();
}
```

### src/js/main.js:199-252
```js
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

### src/js/main.js:117-119
```js
function effectiveWordsPerLine() {
  return selectedPreset()?.words_per_line ?? state.get().settings.wordsPerLine;
}
```

### src/js/main.js:383-389
```js
function onMediaTimeUpdate() {
  const element = currentMediaElement();
  if (!element) return;
  const currentMs = Math.round(element.currentTime * 1000);
  state.update({ currentMs });
  updateClock(currentMs);
}
```

### src/js/main.js:367-381
```js
function updateMediaDuration(element) {
  if (element !== currentMediaElement()) {
    return;
  }
  updateAvailability();
  if (!Number.isFinite(element.duration) || element.duration <= 0) {
    byId("file-duration").textContent = "Durasi: tidak tersedia";
    return;
  }
  const durationMs = Math.round(element.duration * 1000);
  state.update({ durationMs, currentMs: 0 });
  byId("file-duration").textContent = `Durasi: ${formatTime(durationMs)}`;
  byId("seek-slider").max = String(durationMs / 1000);
  updateClock(0);
}
```

### src/js/main.js:193-197
```js
function currentMediaElement() {
  if (burnedPreviewActive) return video;
  const media = state.get().media;
  return media?.kind === "video" ? video : media?.kind === "audio" ? audio : null;
}
```

### src/js/main.js:254-260
```js
function observePreviewStageResize() {
  if (previewStageResizeObserver) return;
  previewStageResizeObserver = new ResizeObserver(() => {
    if (!burnedPreviewActive && selectedPreset()) renderPreviewText();
  });
  previewStageResizeObserver.observe(byId("preview-stage"));
}
```

### src-tauri/src/commands.rs:75-91
```rust
pub struct PresetSummary {
    pub id: String,
    pub name: String,
    pub category: String,
    pub words_per_line: u8,
    pub font: PresetFont,
    pub colors: PresetColors,
    pub outline: u32,
    pub shadow: u32,
    pub margin_v: u32,
    pub margin_lr: u32,
    pub glow: Option<PresetGlow>,
    pub emphasis: Emphasis,
    pub emphasis_scale: Option<u32>,
    #[serde(rename = "box")]
    pub box_: Option<PresetBox>,
}
```

### src-tauri/src/commands.rs:456-477
```rust
pub fn list_presets_impl() -> Result<Vec<PresetSummary>, String> {
    let presets = caption_core::builtin_presets()?;
    Ok(presets
        .into_iter()
        .map(|p| PresetSummary {
            id: p.id,
            name: p.name,
            category: p.category.as_str().to_string(),
            words_per_line: p.words_per_line,
            font: p.font,
            colors: p.colors,
            outline: p.outline,
            shadow: p.shadow,
            margin_v: p.margin_v,
            margin_lr: p.margin_lr,
            glow: p.glow,
            emphasis: p.emphasis,
            emphasis_scale: p.emphasis_scale,
            box_: p.box_,
        })
        .collect())
}
```

## 3. CSS

### Keluaran `rg -n "karaoke-word|subtitle-layer|subtitle-content|text-shadow|text-stroke|text-fill|!important" src/css/app.css`
```text
219:  min-height: 0 !important;
220:  justify-content: initial !important;
221:  gap: 10px !important;
222:  padding: 0 !important;
223:  border: 0 !important;
224:  border-radius: 0 !important;
225:  background: transparent !important;
226:  text-align: left !important;
230:  flex: 1 1 auto !important;
231:  min-width: 0 !important;
235:  width: auto !important;
236:  flex-shrink: 0 !important;
244:  border-color: var(--accent) !important;
245:  background: #29261e !important;
522:.subtitle-layer {
544:.subtitle-layer[data-position="top"] {
548:.subtitle-layer[data-position="middle"] {
553:.subtitle-layer[data-position="bottom"] {
557:.karaoke-word {
562:.subtitle-content {
576:  text-shadow: 0 1px 5px #000;
1172:  display: flex !important;
1173:  flex-direction: column !important;
1175:  min-height: 0 !important;
1181:  display: flex !important;
1182:  flex-direction: row !important;
1183:  align-items: center !important;
1184:  justify-content: flex-start !important;
1185:  gap: 0.75rem !important;
1186:  padding: 0.6rem 0.85rem !important;
1187:  border: 1px dashed #333 !important;
1188:  border-radius: 8px !important;
1189:  background: #141414 !important;
1190:  min-height: 0 !important;
1191:  height: auto !important;
1192:  text-align: left !important;
1196:  font-size: 1.1rem !important;
1197:  width: 30px !important;
1198:  height: 30px !important;
1199:  display: flex !important;
1200:  align-items: center !important;
1201:  justify-content: center !important;
1202:  background: #2a2a2a !important;
1203:  border-radius: 50% !important;
1204:  flex-shrink: 0 !important;
1205:  margin: 0 !important;
1209:  flex: 1 1 auto !important;
1210:  display: flex !important;
1211:  flex-direction: column !important;
1212:  gap: 0.1rem !important;
1213:  min-width: 0 !important;
1214:  text-align: left !important;
1218:  font-size: 0.85rem !important;
1219:  color: #eee !important;
1220:  font-weight: 600 !important;
1221:  overflow: hidden !important;
1222:  text-overflow: ellipsis !important;
1223:  white-space: nowrap !important;
1227:  font-size: 0.7rem !important;
1228:  color: #888 !important;
1229:  margin: 0 !important;
1230:  overflow: hidden !important;
1231:  text-overflow: ellipsis !important;
1232:  white-space: nowrap !important;
1236:  display: flex !important;
1237:  gap: 0.4rem !important;
1238:  align-items: center !important;
1239:  flex-shrink: 0 !important;
1243:  padding: 0.35rem 0.75rem !important;
1244:  font-size: 0.8rem !important;
1249:  flex: 1 1 0 !important;
1250:  min-height: 0 !important;
1251:  display: flex !important;
1252:  flex-direction: column !important;
1253:  overflow: hidden !important;
1257:  flex-shrink: 0 !important;
1261:  flex: 1 1 0 !important;
1262:  min-height: 0 !important;
1263:  display: flex !important;
1264:  align-items: center !important;
1265:  justify-content: center !important;
1266:  overflow: hidden !important;
1270:  flex-shrink: 0 !important;
1276:  max-width: 100% !important;
1277:  max-height: 100% !important;
1278:  width: 100% !important;
1279:  height: 100% !important;
1280:  object-fit: contain !important;
1285:  overflow-y: auto !important;
1286:  min-height: 0 !important;
1287:  max-height: 100% !important;
1334:  padding-bottom: 100px !important; /* Beri ruang ekstra di bawah */
1339:  margin-top: 1.5rem !important;
1340:  margin-bottom: 1rem !important;
1345:  margin-bottom: 2rem !important;
1352:  margin-top: 1.5rem !important;
1356:  margin: 0 !important;
1463:.subtitle-layer {
1470:.subtitle-content {
1471:  display: inline-block !important;
1472:  max-width: 90% !important;
1473:  word-wrap: break-word !important;
1478:.karaoke-word {
1479:  display: inline-block !important;
```

### Semua rule CSS dengan selector yang diminta (urut file)

### src/css/app.css:302-306
```css
.left-column {
  display: grid;
  min-width: 0;
  gap: 18px;
}
```

### src/css/app.css:315-318
```css
.preview-panel,
.settings-panel {
  padding: 20px;
}
```

### src/css/app.css:503-512
```css
.preview-stage {
  position: relative;
  display: grid;
  width: 100%;
  overflow: hidden;
  place-items: center;
  border: 1px solid #343943;
  border-radius: 8px;
  background: #1e1e24;
}
```

### src/css/app.css:514-520
```css
.media-player {
  position: absolute;
  width: 100%;
  height: 100%;
  object-fit: contain;
  background: #1e1e24;
}
```

### src/css/app.css:522-538
```css
.subtitle-layer {
  position: absolute;
  z-index: 1;
  right: auto;
  left: var(--subtitle-video-left, 5%);
  width: var(--subtitle-video-width, 90%);
  max-width: 100%;
  display: block;
  padding: 0 16px;
  color: #fff;
  font-size: 20px;
  font-weight: 700;
  line-height: 1.3;
  text-align: center;
  text-wrap: balance;
  pointer-events: none;
}
```

### src/css/app.css:544-546
```css
.subtitle-layer[data-position="top"] {
  top: 9%;
}
```

### src/css/app.css:548-551
```css
.subtitle-layer[data-position="middle"] {
  top: 50%;
  transform: translateY(-50%);
}
```

### src/css/app.css:553-555
```css
.subtitle-layer[data-position="bottom"] {
  bottom: 10%;
}
```

### src/css/app.css:557-560
```css
.karaoke-word {
  display: inline-block;
  white-space: pre;
}
```

### src/css/app.css:562-570
```css
.subtitle-content {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 0.1em 0.25em;
  width: fit-content;
  max-width: 100%;
  margin: 0 auto;
}
```

### src/css/app.css:579-587
```css
.stage-watermark {
  position: absolute;
  right: 12px;
  bottom: 10px;
  color: #ffffff55;
  font-size: 8px;
  font-weight: 700;
  letter-spacing: 0.12em;
}
```

### src/css/app.css:874-888
```css
.task-bar {
  position: fixed;
  z-index: 2;
  right: 0;
  bottom: 0;
  left: 0;
  display: flex;
  min-height: 78px;
  align-items: center;
  gap: 12px;
  padding: 12px 28px;
  border-top: 1px solid #383d48;
  background: #171a20;
  box-shadow: 0 -7px 24px #0003;
}
```

### src/css/app.css:1099-1105
```css
/* ---------- Layout: Pratinjau Video Besar ---------- */
.left-column {
  display: flex;
  flex-direction: column;
  min-height: 0;
  height: 100%;
}
```

### src/css/app.css:1107-1112
```css
.preview-panel {
  flex: 1;
  display: flex;
  flex-direction: column;
  min-height: 0;
}
```

### src/css/app.css:1114-1117
```css
.preview-panel .preview-stage {
  flex: 1;
  min-height: 0;
}
```

### src/css/app.css:1154-1156
```css
.task-bar {
  flex-shrink: 0;
}
```

### src/css/app.css:1158-1168
```css
/* 2. Workspace: 2 kolom, tinggi = sisa layar */
main.workspace {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 360px;
  gap: 1rem;
  flex: 1;
  min-height: 0;
  overflow: hidden;
  padding: 1rem;
  padding-bottom: calc(78px + 1rem);
}
```

### src/css/app.css:1170-1177
```css
/* 3. Kolom kiri: flex vertikal, tidak boleh meluber */
.left-column {
  display: flex !important;
  flex-direction: column !important;
  gap: 1rem;
  min-height: 0 !important;
  overflow: hidden;
}
```

### src/css/app.css:1247-1254
```css
/* 6. Panel pratinjau: MENGISI SISA TINGGI */
.left-column .preview-panel {
  flex: 1 1 0 !important;
  min-height: 0 !important;
  display: flex !important;
  flex-direction: column !important;
  overflow: hidden !important;
}
```

### src/css/app.css:1256-1258
```css
.left-column .preview-panel .section-heading {
  flex-shrink: 0 !important;
}
```

### src/css/app.css:1260-1267
```css
.left-column .preview-panel .preview-stage {
  flex: 1 1 0 !important;
  min-height: 0 !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  overflow: hidden !important;
}
```

### src/css/app.css:1269-1271
```css
.left-column .preview-panel .preview-controls {
  flex-shrink: 0 !important;
}
```

### src/css/app.css:1273-1281
```css
/* 7. Video/audio di dalam stage: maksimalkan, jaga aspek rasio */
.left-column .preview-panel .preview-stage video,
.left-column .preview-panel .preview-stage audio {
  max-width: 100% !important;
  max-height: 100% !important;
  width: 100% !important;
  height: 100% !important;
  object-fit: contain !important;
}
```

### src/css/app.css:1462-1468
```css
/* Perbaikan: Paksa subtitle ke tengah dan batasi ukuran */
.subtitle-layer {
  display: flex;
  justify-content: center;
  align-items: center;
  text-align: center;
}
```

### src/css/app.css:1470-1476
```css
.subtitle-content {
  display: inline-block !important;
  max-width: 90% !important;
  word-wrap: break-word !important;
  position: relative;
  z-index: 2;
}
```

### src/css/app.css:1478-1482
```css
.karaoke-word {
  display: inline-block !important;
  position: relative;
  z-index: 3;
}
```

## 4. Jalur data preset

- glow: YA — PresetSummary src-tauri/src/commands.rs:86; list_presets_impl src-tauri/src/commands.rs:471
- emphasis: YA — PresetSummary src-tauri/src/commands.rs:87; list_presets_impl src-tauri/src/commands.rs:472
- emphasis_scale: YA — PresetSummary src-tauri/src/commands.rs:88; list_presets_impl src-tauri/src/commands.rs:473

### src/js/api.js:263-269
```js
    {
      id: "baris-neon-mint", name: "Baris Neon Mint", category: "baris_bergaya", words_per_line: 3,
      font: { family: "Poppins ExtraBold", file: "Poppins-ExtraBold.ttf", size: 72, bold: false, italic: false, uppercase: true, letter_spacing: 2 },
      colors: { text: "#5CFFC0", highlight: "#FFFFFF", outline: "#003820", shadow: "#00000000" },
      outline: 6, shadow: 0, box: null, margin_v: 450, margin_lr: 80,
      glow: { color: "#5CFFC0", radius: 12 }, emphasis: "none", emphasis_scale: null,
    },
```

### src/js/api.js:291-297
```js
    {
      id: "tekan-besar", name: "Tekan Besar", category: "penekanan_kata", words_per_line: 2,
      font: { family: "Poppins ExtraBold", file: "Poppins-ExtraBold.ttf", size: 76, bold: false, italic: false, uppercase: true, letter_spacing: 0 },
      colors: { text: "#FFFFFF", highlight: "#C6FF3D", outline: "#000000", shadow: "#00000080" },
      outline: 7, shadow: 4, box: null, margin_v: 450, margin_lr: 80,
      glow: null, emphasis: "scale_active", emphasis_scale: 118,
    },
```

### caption-core/presets/baris-neon-mint.json:1-12
```json
{
  "id": "baris-neon-mint",
  "name": "Baris Neon Mint",
  "category": "baris_bergaya",
  "font": { "family": "Poppins ExtraBold", "file": "Poppins-ExtraBold.ttf", "size": 72, "bold": false, "italic": false, "uppercase": true, "letter_spacing": 2 },
  "colors": { "text": "#5CFFC0", "highlight": "#FFFFFF", "outline": "#003820", "shadow": "#00000000" },
  "outline": 6, "shadow": 0, "blur": 0,
  "box": null,
  "glow": { "color": "#5CFFC0", "radius": 12 },
  "emphasis": "none", "emphasis_scale": null,
  "words_per_line": 3, "alignment": 2, "margin_v": 450, "margin_lr": 80
}
```

### caption-core/presets/tekan-besar.json:1-11
```json
{
  "id": "tekan-besar",
  "name": "Tekan Besar",
  "category": "penekanan_kata",
  "font": { "family": "Poppins ExtraBold", "file": "Poppins-ExtraBold.ttf", "size": 76, "bold": false, "italic": false, "uppercase": true, "letter_spacing": 0 },
  "colors": { "text": "#FFFFFF", "highlight": "#C6FF3D", "outline": "#000000", "shadow": "#00000080" },
  "outline": 7, "shadow": 4, "blur": 0,
  "box": null, "glow": null,
  "emphasis": "scale_active", "emphasis_scale": 118,
  "words_per_line": 2, "alignment": 2, "margin_v": 450, "margin_lr": 80
}
```

## 5. Tes dan validasi

### `node --test src/tests/preview.test.mjs`
```text
node : The term 'node' is not recognized as the name of a cmdlet, function, script file, or operable program. Check
the spelling of the name, or if a path was included, verify that the path is correct and try again.
At line:2 char:1
+ node --test src\tests\preview.test.mjs
+ ~~~~
    + CategoryInfo          : ObjectNotFound: (node:String) [], CommandNotFoundException
    + FullyQualifiedErrorId : CommandNotFoundException
```
Node tidak ditemukan di PATH; tidak diunduh.

### `cargo fmt --all -- --check`
```text
```
exit code: 0

### `cargo clippy --workspace --all-targets -- -D warnings`
```text
    Checking caption-tauri v0.1.0 (E:\Projects\caption-maker\src-tauri)
error: try not to call a closure in the expression where it is declared
   --> src-tauri\src\commands_tests.rs:150:36
    |
150 |       let result: Result<(), &str> = (|| {
    |  ____________________________________^
151 | |         let _lease = manager.reserve().unwrap();
152 | |         Err("simulated burn failure")
153 | |     })();
    | |________^
    |
    = help: for further information visit https://rust-lang.github.io/rust-clippy/rust-1.100.0/index.html#redundant_closure_call
    = note: `-D clippy::redundant-closure-call` implied by `-D warnings`
    = help: to override `-D warnings` add `#[allow(clippy::redundant_closure_call)]`
help: try doing something like
    |
150 ~     let result: Result<(), &str> = {
151 +         let _lease = manager.reserve().unwrap();
152 +         Err("simulated burn failure")
153 ~     };
    |

error: could not compile `caption-tauri` (lib test) due to 1 previous error
warning: build failed, waiting for other jobs to finish...
```
exit code: 101

### `cargo test --workspace --no-default-features` — baris hasil dan tes gagal
```text
test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
test result: ok. 20 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s
test result: ok. 14 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
test result: ok. 7 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
test result: ok. 2 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
test result: ok. 6 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
test result: ok. 8 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
test result: ok. 9 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
test result: ok. 10 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s
test result: ok. 25 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s
test result: ok. 32 passed; 0 failed; 1 ignored; 0 measured; 0 filtered out; finished in 0.73s
test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
```
Tes gagal: TIDAK ADA.
exit code: 0

## 6. Render pembanding

Perintah memakai executable yang sudah tersedia `target\debug\caption-cli.exe`, `src-tauri\binaries\ffmpeg-x86_64-pc-windows-msvc.exe`, dan `src\mock\words.json`. Semua output diminta pada ukuran 1080x1920 dan 4200 ms.

- baris-neon-mint: `C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\baris-neon-mint-4200-rekap.png`
- tekan-besar: `C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\tekan-besar-4200-rekap.png`
- baris-kotak-kuning: `C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\baris-kotak-kuning-4200-rekap.png`
- kata-kotak-merah: `C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\kata-kotak-merah-4200-rekap.png`

`caption-cli` membentuk argumen FFmpeg sendiri: source `caption-core/src/bin/caption-cli.rs:286-311` memuat `-frames:v`, `1`, `-ss`, dan path output; source tidak menyediakan argumen `-update` atau passthrough argumen FFmpeg. Karena itu `-update 1` tidak dapat diatur melalui CLI ini. FFmpeg mencetak peringatan nama file bukan pola sekuens; `frame output=...` tercetak untuk keempat path di atas.

Peringatan yang tercetak:
```text
[image2] The specified filename does not contain an image sequence pattern or a pattern is invalid.
[image2] Use a pattern such as %03d for an image sequence or use the -update option (with -frames:v 1 if needed) to write a single image.
```

## 7. File yang belum jelas statusnya

### REPORT_BATCH1.md — 517 baris
```text
# REPORT_BATCH1

## 1. DTO Tauri dan serialisasi preset

### File dan baris yang diubah
```

### REPORT_PREVIEW_B2B.md — 820 baris
```text
# REPORT_PREVIEW_B2B

## 7. Highlight kata aktif hanya untuk emphasis

### File dan baris
```

### audit_raw.md — 730 baris
```text
# Audit Raw: Preset, Preview, ASS, dan Render

## Status dan ruang lingkup

Dokumen ini menyimpan keluaran mentah dan bukti yang dikumpulkan untuk pemeriksaan preset Baris Neon Mint, Tekan Besar, Kata Kotak Merah, dan Baris Kotak Kuning. Tidak ada source code aplikasi yang diubah dalam pemeriksaan ini. File ASS, PNG, dan MP4 hasil uji disimpan di direktori sesi:
```

## Tidak bisa dijalankan / tidak diverifikasi

- `node --test src/tests/preview.test.mjs` tidak berjalan: `node` tidak ditemukan di PATH. Tidak ada Node yang diunduh.
- `cargo clippy --workspace --all-targets -- -D warnings` gagal pada `src-tauri/src/commands_tests.rs:150:36` dengan `clippy::redundant_closure_call`.
- `cargo fmt --all -- --check` lulus dengan stdout/stderr kosong; `cargo test --workspace --no-default-features` lulus dengan hasil yang dicantumkan di atas.
- Empat proses `--render-frame` selesai; FFmpeg mencetak peringatan pola nama sekuens untuk PNG. Tidak ada penilaian tampilan gambar.
