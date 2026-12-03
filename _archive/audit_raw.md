# Audit Raw: Preset, Preview, ASS, dan Render

## Status dan ruang lingkup

Dokumen ini menyimpan keluaran mentah dan bukti yang dikumpulkan untuk pemeriksaan preset Baris Neon Mint, Tekan Besar, Kata Kotak Merah, dan Baris Kotak Kuning. Tidak ada source code aplikasi yang diubah dalam pemeriksaan ini. File ASS, PNG, dan MP4 hasil uji disimpan di direktori sesi:

`C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit`

Video uji yang digunakan:

`C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\ratio-check\vertical-input.mp4`

Sumber fixture kata: `src\mock\words.json`.

## 1. JSON mentah empat preset

### `caption-core/presets/baris-neon-mint.json`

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

### `caption-core/presets/tekan-besar.json`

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

### `caption-core/presets/kata-kotak-merah.json`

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
    "italic": false,
    "uppercase": true,
    "letter_spacing": 0
  },
  "colors": {
    "text": "#FFFFFF",
    "highlight": "#FFE14D",
    "outline": "#8B0A3C",
    "shadow": "#00000000"
  },
  "outline": 18,
  "shadow": 0,
  "blur": 0,
  "box": { "color": "#8B0A3C", "padding": 22 },
  "glow": null,
  "emphasis": "none",
  "emphasis_scale": null,
  "words_per_line": 1,
  "alignment": 2,
  "margin_v": 450,
  "margin_lr": 80
}
```

### `caption-core/presets/baris-kotak-kuning.json`

```json
{
  "id": "baris-kotak-kuning",
  "name": "Baris Kotak Kuning",
  "category": "baris_bergaya",
  "font": { "family": "Poppins", "file": "Poppins-Bold.ttf", "size": 64, "bold": true, "italic": false, "uppercase": false, "letter_spacing": 0 },
  "colors": { "text": "#111111", "highlight": "#8B0A3C", "outline": "#FFE14D", "shadow": "#00000000" },
  "outline": 14, "shadow": 0, "blur": 0,
  "box": { "color": "#FFE14D", "padding": 20 },
  "glow": null, "emphasis": "none", "emphasis_scale": null,
  "words_per_line": 3, "alignment": 2, "margin_v": 450, "margin_lr": 80
}
```

## 2. DTO Tauri dan mapping preset

Sumber: `src-tauri/src/commands.rs`, `PresetSummary` dan `list_presets_impl()`.

```rust
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct PresetSummary {
    pub id: String,
    pub name: String,
    pub category: String,
    pub words_per_line: u8,
    pub font: PresetFont,
    pub colors: PresetColors,
    pub outline: u32,
    pub shadow: u32,
    #[serde(rename = "box")]
    pub box_: Option<PresetBox>,
}
```

```rust
/// Daftar preset untuk UI.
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
            box_: p.box_,
        })
        .collect())
}
```

Temuan dari kedua potongan di atas: `glow`, `emphasis`, dan `emphasis_scale` tidak ada di DTO dan tidak disalin dalam mapping. Properti-properti itu karena itu tidak diteruskan ke frontend melalui `list_presets_impl()`.

## 3. Alur pemilihan preset di JavaScript

Sumber: `src/js/main.js`.

```javascript
function selectedPreset() {
  return presetCache.find((preset) => preset.id === selectedPresetId);
}
```

```javascript
function renderPreviewText() {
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

`selectedPreset()` mengambil objek dari `presetCache`; `renderPreviewText()` meneruskan objek tersebut sebagai `preset` tanpa mengubah properti. Pada jalur Tauri, properti yang tersedia di objek cache tetap dibatasi oleh DTO dan mapping Rust di bagian sebelumnya.

## 4. Fungsi preview terkini

Sumber: `src/js/preview.js`.

### `fitSubtitleLayerToVideo()`

```javascript
function fitSubtitleLayerToVideo(container) {
  const stage = container.parentElement;
  const video = stage?.querySelector("video.media-player");
  if (!stage || !video || video.hidden || !video.videoWidth || !video.videoHeight) {
    container.style.removeProperty("--subtitle-video-left");
    container.style.removeProperty("--subtitle-video-width");
    return;
  }

  const stageWidth = stage.clientWidth;
  const stageHeight = stage.clientHeight;
  if (!stageWidth || !stageHeight) return;

  const scale = Math.min(stageWidth / video.videoWidth, stageHeight / video.videoHeight);
  const renderedWidth = video.videoWidth * scale;
  container.style.setProperty(
    "--subtitle-video-left",
    `${(stageWidth - renderedWidth) / 2}px`,
  );
  container.style.setProperty("--subtitle-video-width", `${renderedWidth}px`);
}
```

### `renderPreview()`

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

  let scale = 1;
  if (video && video.videoWidth > 0 && stage && stage.clientWidth > 0) {
    scale = stage.clientWidth / video.videoWidth;
  }

  const rawFontSize = Number(font?.size ?? settings.fontSize);
  const baseFontSize = Number.isFinite(rawFontSize) && rawFontSize > 0 ? rawFontSize : 20;
  const scaledFontSize = Math.max(12, baseFontSize * scale);

  const rawOutline = Number(preset.outline ?? settings.outline);
  const validOutline = Number.isFinite(rawOutline) && rawOutline >= 0 ? rawOutline : 0;
  const scaledOutline = Math.max(0, validOutline * scale);

  const shadow = preset.shadow ?? settings.shadow;

  // --- Reset & Posisi Tengah ---
  container.style.cssText = '';
  container.style.position = "absolute";
  container.style.top = "50%";
  container.style.left = "50%";
  container.style.transform = "translate(-50%, -50%)";
  container.style.width = "100%";
  container.style.display = "flex";
  container.style.justifyContent = "center";
  container.style.alignItems = "center";
  container.style.textAlign = "center";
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
      } else if (settings.highlight) {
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

Skala berdasarkan video ada di dua fungsi: `fitSubtitleLayerToVideo()` memakai `min(stageWidth / videoWidth, stageHeight / videoHeight)` untuk lebar/posisi layer; `renderPreview()` menghitung `stage.clientWidth / video.videoWidth` dan memakai nilai itu untuk ukuran font, outline, letter spacing, dan efek terkait.

## 5. CSS preview mentah

Sumber: `src/css/app.css`.

Aturan dasar:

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

#preview-subtitle[hidden] {
  display: none;
}

.subtitle-layer[data-position="top"] {
  top: 9%;
}

.subtitle-layer[data-position="middle"] {
  top: 50%;
  transform: translateY(-50%);
}

.subtitle-layer[data-position="bottom"] {
  bottom: 10%;
}

.karaoke-word {
  display: inline-block;
  white-space: pre;
}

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

Override di bagian akhir file:

```css
.subtitle-layer {
  display: flex;
  justify-content: center;
  align-items: center;
  text-align: center;
}

.subtitle-content {
  display: inline-block !important;
  max-width: 90% !important;
  word-wrap: break-word !important;
  position: relative;
  z-index: 2;
}

.karaoke-word {
  display: inline-block !important;
  position: relative;
  z-index: 3;
  color: #111111 !important;
}
```

Hasil mentah pencarian `rg -n '!important' src\css\app.css`:

```text
187:  min-height: 0 !important;
188:  justify-content: initial !important;
189:  gap: 10px !important;
190:  padding: 0 !important;
191:  border: 0 !important;
192:  border-radius: 0 !important;
193:  background: transparent !important;
194:  text-align: left !important;
198:  flex: 1 1 auto !important;
199:  min-width: 0 !important;
203:  width: auto !important;
204:  flex-shrink: 0 !important;
212:  border-color: var(--accent) !important;
213:  background: #29261e !important;
1140:  display: flex !important;
1141:  flex-direction: column !important;
1143:  min-height: 0 !important;
1149:  display: flex !important;
1150:  flex-direction: row !important;
1151:  align-items: center !important;
1152:  justify-content: flex-start !important;
1153:  gap: 0.75rem !important;
1154:  padding: 0.6rem 0.85rem !important;
1155:  border: 1px dashed #333 !important;
1156:  border-radius: 8px !important;
1157:  background: #141414 !important;
1158:  min-height: 0 !important;
1159:  height: auto !important;
1160:  text-align: left !important;
1164:  font-size: 1.1rem !important;
1165:  width: 30px !important;
1166:  height: 30px !important;
1167:  display: flex !important;
1168:  align-items: center !important;
1169:  justify-content: center !important;
1170:  background: #2a2a2a !important;
1171:  border-radius: 50% !important;
1172:  flex-shrink: 0 !important;
1173:  margin: 0 !important;
1177:  flex: 1 1 auto !important;
1178:  display: flex !important;
1179:  flex-direction: column !important;
1180:  gap: 0.1rem !important;
1181:  min-width: 0 !important;
1182:  text-align: left !important;
1186:  font-size: 0.85rem !important;
1187:  color: #eee !important;
1188:  font-weight: 600 !important;
1189:  overflow: hidden !important;
1190:  text-overflow: ellipsis !important;
1191:  white-space: nowrap !important;
1195:  font-size: 0.7rem !important;
1196:  color: #888 !important;
1197:  margin: 0 !important;
1198:  overflow: hidden !important;
1199:  text-overflow: ellipsis !important;
1200:  white-space: nowrap !important;
1204:  display: flex !important;
1205:  gap: 0.4rem !important;
1206:  align-items: center !important;
1207:  flex-shrink: 0 !important;
1211:  padding: 0.35rem 0.75rem !important;
1212:  font-size: 0.8rem !important;
1217:  flex: 1 1 0 !important;
1218:  min-height: 0 !important;
1219:  display: flex !important;
1220:  flex-direction: column !important;
1221:  overflow: hidden !important;
1225:  flex-shrink: 0 !important;
1229:  flex: 1 1 0 !important;
1230:  min-height: 0 !important;
1231:  display: flex !important;
1232:  align-items: center !important;
1233:  justify-content: center !important;
1234:  overflow: hidden !important;
1238:  flex-shrink: 0 !important;
1244:  max-width: 100% !important;
1245:  max-height: 100% !important;
1246:  width: 100% !important;
1247:  height: 100% !important;
1248:  object-fit: contain !important;
1253:  overflow-y: auto !important;
1254:  min-height: 0 !important;
1255:  max-height: 100% !important;
1302:  padding-bottom: 100px !important; /* Beri ruang ekstra di bawah */
1307:  margin-top: 1.5rem !important;
1308:  margin-bottom: 1rem !important;
1313:  margin-bottom: 2rem !important;
1320:  margin-top: 1.5rem !important;
1324:  margin: 0 !important;
1439:  display: inline-block !important;
1440:  max-width: 90% !important;
1441:  word-wrap: break-word !important;
1447:  display: inline-block !important;
1450:  color: #111111 !important;
```

## 6. Pembuatan ASS

CLI yang dipakai:

```powershell
cargo run --quiet --manifest-path caption-core\Cargo.toml --bin caption-cli -- --words-json src\mock\words.json --preset baris-neon-mint --size 1080x1920 --output C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\baris-neon-mint.ass

cargo run --quiet --manifest-path caption-core\Cargo.toml --bin caption-cli -- --words-json src\mock\words.json --preset kata-kotak-merah --size 1080x1920 --output C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\kata-kotak-merah.ass
```

Output CLI:

```text
words=48 groups=16 output=C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\baris-neon-mint.ass
words=48 groups=48 output=C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\kata-kotak-merah.ass
```

### Baris Neon Mint

Baris header dan `[V4+ Styles]`:

```text
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Poppins ExtraBold,72,&H00C0FF5C&,&H00C0FF5C&,&H00203800&,&HFF000000&,0,0,0,0,100,100,2,0,1,6,0,2,80,80,450,1
```

Tiga baris `Dialogue` pertama:

```text
Dialogue: 0,0:00:00.12,0:00:01.40,Default,,0,0,0,,{\bord12\blur12\c&H00C0FF5C&}LAGI CARI KAUTION
Dialogue: 1,0:00:00.12,0:00:01.40,Default,,0,0,0,,LAGI CARI KAUTION
Dialogue: 0,0:00:01.40,0:00:02.55,Default,,0,0,0,,{\bord12\blur12\c&H00C0FF5C&}RINGAN TAPI BIKIN
```

### Kata Kotak Merah

Baris header dan `[V4+ Styles]`:

```text
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Poppins ExtraBold,88,&H00FFFFFF&,&H00FFFFFF&,&H003C0A8B&,&HFF000000&,0,0,0,0,100,100,0,0,3,22,0,2,80,80,450,1
```

Tiga baris `Dialogue` pertama:

```text
Dialogue: 1,0:00:00.12,0:00:00.36,Default,,0,0,0,,LAGI
Dialogue: 1,0:00:00.39,0:00:00.74,Default,,0,0,0,,CARI
Dialogue: 1,0:00:00.77,0:00:01.40,Default,,0,0,0,,KAUTION
```

## 7. Video uji dan perintah burn FFmpeg

Metadata yang terlihat saat proses burn:

```text
Input #0, mov,mp4,m4a,3gp,3g2,mj2, from 'C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\ratio-check\vertical-input.mp4':
Duration: 00:00:02.00
Stream #0:0: Video: h264, yuv420p(progressive), 1080x1920 [SAR 1:1 DAR 9:16], 30 fps
```

Argumen yang dibangun oleh `caption-core/src/video.rs` menggunakan filter relatif `ass=sub.ass:fontsdir=fonts`, serta `-crf 23 -preset veryfast` untuk kualitas `cepat`. Perintah dieksekusi dengan current directory temporary `WorkDirGuard` yang berisi `sub.ass` dan direktori `fonts/`. Video uji tidak memiliki audio stream, sehingga tidak ada opsi `-c:a`.

```text
ffmpeg -y -i "C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\ratio-check\vertical-input.mp4" -vf "ass=sub.ass:fontsdir=fonts" -c:v libx264 -crf 23 -preset veryfast -pix_fmt yuv420p -movflags +faststart -progress pipe:1 -nostats "C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\baris-neon-mint-burn.mp4"
```

```text
ffmpeg -y -i "C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\ratio-check\vertical-input.mp4" -vf "ass=sub.ass:fontsdir=fonts" -c:v libx264 -crf 23 -preset veryfast -pix_fmt yuv420p -movflags +faststart -progress pipe:1 -nostats "C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\kata-kotak-merah-burn.mp4"
```

Log FFmpeg memuat file font dari direktori fonts:

```text
[Parsed_ass_0] Loading font file 'fonts\Anton-Regular.ttf'
[Parsed_ass_0] Loading font file 'fonts\Bangers-Regular.ttf'
[Parsed_ass_0] Loading font file 'fonts\Poppins-Bold.ttf'
[Parsed_ass_0] Loading font file 'fonts\Poppins-ExtraBold.ttf'
[Parsed_ass_0] Using font provider directwrite (with GDI)
```

Output akhir CLI:

```text
burn output=C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\baris-neon-mint-burn.mp4
burn tokens=0 words=48 groups=16 output=C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\baris-neon-mint-burn.mp4

burn output=C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\kata-kotak-merah-burn.mp4
burn tokens=0 words=48 groups=48 output=C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\kata-kotak-merah-burn.mp4
```

## 8. Frame PNG pada 4200 ms

Perintah yang dijalankan untuk kedua preset:

```powershell
cargo run --quiet --manifest-path caption-core\Cargo.toml --bin caption-cli -- --words-json src\mock\words.json --preset baris-neon-mint --size 1080x1920 --render-frame C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\baris-neon-mint-4200.png --at-ms 4200

cargo run --quiet --manifest-path caption-core\Cargo.toml --bin caption-cli -- --words-json src\mock\words.json --preset kata-kotak-merah --size 1080x1920 --render-frame C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\kata-kotak-merah-4200.png --at-ms 4200
```

Raw CLI output:

```text
frame output=C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\baris-neon-mint-4200.png
frame output=C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\kata-kotak-merah-4200.png
baris-neon-mint exit=0; kata-kotak-merah exit=0
```

FFmpeg mengeluarkan peringatan image2 tentang nama file tunggal tanpa pola urutan, lalu tetap menulis satu frame dan CLI berhasil:

```text
The specified filename 'C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\baris-neon-mint-4200.png' does not contain an image sequence pattern or a pattern is invalid.
Use a pattern such as %03d for an image sequence or use the -update option (with -frames:v 1 if needed) to write a single image.
frame output=C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\baris-neon-mint-4200.png
```

Peringatan yang sama muncul untuk PNG Kata Kotak Merah. Kedua file PNG ada, masing-masing berukuran 1080×1920.

File yang dihasilkan:

- `C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\baris-neon-mint-4200.png`
- `C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\kata-kotak-merah-4200.png`
- `C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\baris-neon-mint.ass`
- `C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\kata-kotak-merah.ass`
- `C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\baris-neon-mint-burn.mp4`
- `C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\kata-kotak-merah-burn.mp4`

## 9. Pencarian pemuatan font di aplikasi

Pencarian dilakukan untuk `@font-face`, `document.fonts.load`, `Poppins`, `Anton`, dan `Bangers` di `src` dan `src-tauri`.

Hasil mentah:

```text
src-tauri\src\commands_tests.rs:244:        ("kata-anton-kuning", 1),
src-tauri\src\commands_tests.rs:245:        ("kata-bangers", 1),
src-tauri\src\commands_tests.rs:259:    let anton = presets
src-tauri\src\commands_tests.rs:261:        .find(|preset| preset.id == "kata-anton-kuning")
src-tauri\src\commands_tests.rs:263:    assert_eq!(anton.font.family, "Anton");
src-tauri\src\commands_tests.rs:264:    assert!(anton.font.uppercase);
src-tauri\src\commands_tests.rs:265:    assert_eq!(anton.colors.text, "#FFD400");
src-tauri\src\commands_tests.rs:619:        preset_id: "kata-anton-kuning".into(),
src\js\api.js.bak:160:    { id: "kata-anton-kuning",     name: "Kata Anton Kuning",     category: "kata_per_kata" },
src\js\api.js.bak:161:    { id: "kata-bangers",          name: "Kata Bangers",          category: "kata_per_kata" },
src\js\api.js:223:      font: { family: "Poppins ExtraBold", file: "Poppins-ExtraBold.ttf", size: 96, bold: false, italic: false, uppercase: true, letter_spacing: 0 },
src\js\api.js:229:      font: { family: "Poppins ExtraBold", file: "Poppins-ExtraBold.ttf", size: 88, bold: false, italic: false, uppercase: true, letter_spacing: 0 },
src\js\api.js:234:      id: "kata-anton-kuning", name: "Kata Anton Kuning", category: "kata_per_kata", words_per_line: 1,
src\js\api.js:235:      font: { family: "Anton", file: "Anton-Regular.ttf", size: 104, bold: false, italic: false, uppercase: true, letter_spacing: 1 },
src\js\api.js:240:      id: "kata-bangers", name: "Kata Bangers", category: "kata_per_kata", words_per_line: 1,
src\js\api.js:241:      font: { family: "Bangers", file: "Bangers-Regular.ttf", size: 100, bold: false, italic: false, uppercase: true, letter_spacing: 1 },
src\js\api.js:247:      font: { family: "Poppins", file: "Poppins-Bold.ttf", size: 64, bold: true, italic: false, uppercase: false, letter_spacing: 0 },
src\js\api.js:253:      font: { family: "Poppins", file: "Poppins-Bold.ttf", size: 64, bold: true, italic: false, uppercase: false, letter_spacing: 0 },
src\js\api.js:259:      font: { family: "Poppins ExtraBold", file: "Poppins-ExtraBold.ttf", size: 72, bold: false, italic: false, uppercase: true, letter_spacing: 2 },
src\js\api.js:265:      font: { family: "Poppins", file: "Poppins-Bold.ttf", size: 68, bold: true, italic: false, uppercase: false, letter_spacing: 0 },
src\js\api.js:271:      font: { family: "Poppins ExtraBold", file: "Poppins-ExtraBold.ttf", size: 78, bold: false, italic: false, uppercase: true, letter_spacing: 1 },
src\js\api.js:277:      font: { family: "Anton", file: "Anton-Regular.ttf", size: 92, bold: false, italic: false, uppercase: true, letter_spacing: 1 },
src\js\api.js:283:      font: { family: "Poppins ExtraBold", file: "Poppins-ExtraBold.ttf", size: 76, bold: false, italic: false, uppercase: true, letter_spacing: 0 },
src\js\api.js:289:      font: { family: "Poppins", file: "Poppins-Bold.ttf", size: 72, bold: true, italic: false, uppercase: false, letter_spacing: 0 },
```

Tidak ditemukan `@font-face` atau `document.fonts.load` pada hasil pencarian. Nama dan file font pada `src/js/api.js` adalah data preset; log FFmpeg menunjukkan pemuatan font terjadi melalui `fontsdir` pada proses render/burn, bukan bukti font dimuat oleh WebView Tauri.

## 10. Batas verifikasi

- Frame `--render-frame` dibuat dari latar sintetis `1080x1920`; bukan frame dari video uji.
- Video uji berdurasi 2 detik, sementara data kata fixture memiliki timestamp hingga sekitar 22,94 detik. Karena itu hasil burn hanya menguji bagian awal video.
- Frame pada 4200 ms berhasil dirender dari fixture terlepas dari durasi video uji.
- Pemeriksaan ini memverifikasi keluaran CLI/FFmpeg dan membaca source; tidak menginspeksi computed styles di DevTools WebView2.
