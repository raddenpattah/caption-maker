# AUDIT_STATE

## 1. Status Git

### `git status`

```text
On branch main
Your branch is up to date with 'origin/main'.

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   Cargo.lock
	modified:   REPORT.md
	modified:   caption-core/src/bin/caption-cli.rs
	modified:   caption-core/src/group.rs
	modified:   caption-core/src/lib.rs
	modified:   caption-core/src/model.rs
	modified:   caption-core/src/preset_render.rs
	modified:   caption-core/src/video.rs
	modified:   caption-core/src/whisper.rs
	modified:   caption-core/tests/ass_preset_tests.rs
	modified:   caption-core/tests/group_tests.rs
	modified:   caption-core/tests/video_tests.rs
	modified:   src-tauri/Cargo.toml
	modified:   src-tauri/capabilities/default.json
	modified:   src-tauri/src/commands.rs
	modified:   src-tauri/src/commands_tests.rs
	modified:   src-tauri/src/lib.rs
	modified:   src-tauri/tauri.conf.json
	modified:   src/css/app.css
	modified:   src/index.html
	modified:   src/js/api.js
	modified:   src/js/main.js
	modified:   src/js/preview.js
	modified:   src/js/state.js
	modified:   src/tests/preview.test.mjs

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	AUDIT_PREVIEW_FINAL.md
	AUDIT_STATE.md
	AUDIT_UI.md
	AUdit_preview_video.md
	PRESETS.md
	REPORT_BATCH1.md
	REPORT_BATCH3.md
	REPORT_PREVIEW_B2B.md
	REPORT_backup_20261123_105216.md
	audit_preset.md
	audit_raw.md
	audit_raw2.md
	fix_api.js
	fix_api.py
	src-tauri/capabilities/default.json.bak
	src-tauri/tauri.conf.json.bak
	src/assets/
	src/css/app.css.bak
	src/index.html.bak
	src/js/api.js.bak
	src/js/main.js.bak
	src/js/preview.js.bak
	src/js/wordEdit.js
	src/tests/wordEdit.test.mjs

no changes added to commit (use "git add" and/or "git commit -a")
```

### `git log --oneline -15`

```text
7dc2072 docs: update THIRD_PARTY_NOTICES (FFmpeg pin, sidecar path, UTF-8)
06830ed fix(tauri): cari ffmpeg sidecar di samping exe aplikasi (sidecar_path)
e1fde6a chore(packaging): ffprobe sidecar, FFmpeg 9.1 dipin + cek SHA256, job rilis, identifier baru
bb1e4ae fix(tauri): add capabilities for dialog and fs plugins
45ac1c9 fix(config): explicitly list icon files in Tauri bundle config
1abdeb0 feat(icon): generate complete icon set with Tauri CLI
ec5db44 fix(ci): use 256x256 icon.ico for WiX MSI bundling
a00a60a chore(packaging): add Windows icon.ico for Tauri bundling
7374b7b fix(ci): download FFmpeg sidecar and limit CI to caption-core
0828420 chore(packaging): add Windows build workflow and sidecar docs
5042aeb docs: add license, third-party notices, and changelog for v0.1.0
1fe1861 feat(ui): wire frontend to Tauri backend commands
566019f feat(tauri): scaffold Tauri 2 app with 6 commands
6577342 docs: report style presets and burn-in phase
6d2214a docs: add preset and burn-in section, update roadmap
```

### `git stash list`

```text
```

### `git worktree list`

```text
E:/Projects/caption-maker 7dc2072 [main]
```

### `git diff --stat`

```text
warning: in the working copy of 'REPORT.md', CRLF will be replaced by LF the next time Git touches it
warning: in the working copy of 'src/css/app.css', CRLF will be replaced by LF the next time Git touches it
warning: in the working copy of 'src/index.html', CRLF will be replaced by LF the next time Git touches it
warning: in the working copy of 'src/js/api.js', CRLF will be replaced by LF the next time Git touches it
warning: in the working copy of 'src/js/main.js', CRLF will be replaced by LF the next time Git touches it
warning: in the working copy of 'src/js/preview.js', CRLF will be replaced by LF the next time Git touches it
 Cargo.lock                             |    7 +
 REPORT.md                              |  828 ++++++++++++++
 caption-core/src/bin/caption-cli.rs    |  125 ++-
 caption-core/src/group.rs              |   43 +-
 caption-core/src/lib.rs                |    2 +-
 caption-core/src/model.rs              |   11 +-
 caption-core/src/preset_render.rs      |   33 +-
 caption-core/src/video.rs              |   61 +-
 caption-core/src/whisper.rs            |   56 +-
 caption-core/tests/ass_preset_tests.rs |    4 +-
 caption-core/tests/group_tests.rs      |   66 ++
 caption-core/tests/video_tests.rs      |   23 +-
 src-tauri/Cargo.toml                   |    4 +-
 src-tauri/capabilities/default.json    |   10 +-
 src-tauri/src/commands.rs              | 1902 ++++++++++++++++++++++++++++++--
 src-tauri/src/commands_tests.rs        |  614 ++++++++++-
 src-tauri/src/lib.rs                   |    7 +
 src-tauri/tauri.conf.json              |    6 +-
 src/css/app.css                        |  700 +++++++++++-
 src/index.html                         |  121 +-
 src/js/api.js                          |  229 +++-
 src/js/main.js                         | 1075 +++++++++++++++++-
 src/js/preview.js                      |  277 ++++-
 src/js/state.js                        |    2 +
 src/tests/preview.test.mjs             |   79 +-
 25 files changed, 5920 insertions(+), 365 deletions(-)
```

## 2. Pemeriksaan perubahan Batch 3

Perintah `grep` diminta. Pencarian dijalankan menggunakan `rg` (ripgrep) pada PowerShell; daftar folder dicetak menggunakan `ls` PowerShell.

### `rg -n "@font-face" src/css/app.css`

```text
1:@font-face {
9:@font-face {
17:@font-face {
25:@font-face {
```

### `rg -n "loadPreviewFont|loadedPreviewFontKey|pendingPreviewFont" src/js/main.js src/js/preview.js`

```text
src/js/preview.js:17:export function loadPreviewFont(preset) {
src/js/main.js:13:import { loadPreviewFont, renderPreview } from "./preview.js";
src/js/main.js:54:let loadedPreviewFontKey = null;
src/js/main.js:55:let pendingPreviewFontKey = null;
src/js/main.js:56:let pendingPreviewFont = null;
src/js/main.js:209:  if (fontKey && loadedPreviewFontKey !== fontKey) {
src/js/main.js:210:    if (pendingPreviewFontKey !== fontKey) {
src/js/main.js:211:      const fontLoad = loadPreviewFont(preset);
src/js/main.js:212:      pendingPreviewFontKey = fontKey;
src/js/main.js:213:      pendingPreviewFont = fontLoad;
src/js/main.js:216:          if (pendingPreviewFont !== fontLoad || pendingPreviewFontKey !== fontKey) return;
src/js/main.js:217:          pendingPreviewFont = null;
src/js/main.js:218:          pendingPreviewFontKey = null;
src/js/main.js:219:          loadedPreviewFontKey = fontKey;
src/js/main.js:226:          if (pendingPreviewFont !== fontLoad || pendingPreviewFontKey !== fontKey) return;
src/js/main.js:227:          pendingPreviewFont = null;
src/js/main.js:228:          pendingPreviewFontKey = null;
src/js/main.js:229:          loadedPreviewFontKey = fontKey;
```

### `rg -n "borderRadius|box.padding" src/js/preview.js`

```text
210:    content.style.padding = `${(preset.box.padding ?? 0) * scale}px`;
211:    content.style.borderRadius = "0";
```

### `ls src\assets\fonts`

```text
    Directory: E:\Projects\caption-maker\src\assets\fonts

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a----        11/21/2026   8:10 PM           4391 Anton-OFL.txt
-a----        11/21/2026   8:10 PM         170812 Anton-Regular.ttf
-a----        11/21/2026   8:10 PM           4388 Bangers-OFL.txt
-a----        11/21/2026   8:10 PM          93148 Bangers-Regular.ttf
-a----        11/23/2026   6:07 PM          13256 OFL.txt
-a----        11/21/2026   8:10 PM         155996 Poppins-Bold.ttf
-a----        11/21/2026   8:10 PM         154836 Poppins-ExtraBold.ttf
-a----        11/21/2026   8:10 PM           4385 Poppins-OFL.txt
```

### `rg -c "^test\(" src/tests/preview.test.mjs`

```text
10
```

## 3. Kode fungsi preview saat ini

### `renderPreviewText()` dan `observePreviewStageResize()` dari `src/js/main.js`

```javascript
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

function observePreviewStageResize() {
  if (previewStageResizeObserver) return;
  previewStageResizeObserver = new ResizeObserver(() => {
    if (!burnedPreviewActive && selectedPreset()) renderPreviewText();
  });
  previewStageResizeObserver.observe(byId("preview-stage"));
}
```

### Blok `if (hasBox)` dari `src/js/preview.js`

```javascript
  if (hasBox) {
    content.style.backgroundColor = preset.box.color;
    content.style.padding = `${(preset.box.padding ?? 0) * scale}px`;
    content.style.borderRadius = "0";
  }
```

## 4. Perhitungan ASS di `caption-core/src/preset_render.rs`

### `VideoGeometry` dan `is_portrait()`, apa adanya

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

### Ukuran font, outline, shadow, margin, dan padding kotak, apa adanya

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
        back,
        preset.alignment,
        margin_lr,
        margin_lr,
        margin_v
    )
}
```

### Pemanggilan glow pada render ASS, apa adanya

```rust
    let glow_layer = preset.glow.is_some();

    for group in &regrouped {
        if group.words.is_empty() {
            continue;
        }
        match preset.emphasis {
            Emphasis::None | Emphasis::Fill => {
                if glow_layer {
                    render_glow_events(&mut out, preset, group);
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
```

### Glow Dialogue layer 0, apa adanya

```rust
fn render_glow_events(out: &mut String, preset: &StylePreset, group: &Group) {
    let g = preset.glow.as_ref().unwrap();
    let scale = 1.0_f64; // glow radius sudah dalam px preset
    let c = ass_color_from_hex(&g.color).unwrap_or("&H00000000&".into());
    let r = (f64::from(g.radius) * scale).round() as u32;
    let text = build_group_text(preset, group, None);
    out.push_str(&format!(
        "Dialogue: 0,{},{},Default,,0,0,0,,{{\\bord{r}\\blur{r}\\c{c}}}{text}\n",
        timestamp(group.start_ms()),
        timestamp(group.end_ms()),
    ));
}

fn render_glow_single(out: &mut String, preset: &StylePreset, group: &Group, start: u32, end: u32) {
    let g = preset.glow.as_ref().unwrap();
    let c = ass_color_from_hex(&g.color).unwrap_or("&H00000000&".into());
    let r = g.radius;
    let text = build_group_text(preset, group, None);
    out.push_str(&format!(
        "Dialogue: 0,{},{},Default,,0,0,0,,{{\\bord{r}\\blur{r}\\c{c}}}{text}\n",
        timestamp(start),
        timestamp(end),
    ));
}
```

### Jawaban berdasarkan kode di atas

- a. `margin_v` dikalikan `VideoGeometry::scale()` hanya pada cabang `geom.is_portrait()`. Cabang landscape tidak mengalikan `preset.margin_v`.
- b. Rumus margin vertikal landscape: `(f64::from(geom.height) * 0.08).round() as u32`, yaitu 8% tinggi frame setelah dibulatkan.
- c. Tag warna glow menggunakan `\c{c}`, bukan `\3c`. Radius glow pada `render_glow_events()` menggunakan `scale = 1.0_f64`.

## Tidak bisa dijalankan / tidak diverifikasi

- Perintah status dan pencarian dijalankan dalam satu sesi PowerShell; keluaran perintah yang tidak menghasilkan baris adalah `git stash list`.
- Perintah pencarian `grep` dijalankan dengan `rg` (ripgrep), padanan grep yang tersedia; daftar file dijalankan dengan `ls` PowerShell.
- Tidak ada tes atau build dijalankan; permintaan ini read-only selain pembuatan laporan.
