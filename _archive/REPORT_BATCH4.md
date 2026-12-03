# REPORT_BATCH4

## A. Skala preview dan computePreviewMetrics

**File dan baris yang diubah**
- `src/js/preview.js`: 67-101 (helper baru), 145-230 (pemakaian metrik dalam `renderPreview`).

`assScale` dihitung sebagai `min(vw, vh) / 1080`; dimensi yang hilang atau nol memakai 1080x1920. `previewScale` adalah `rect.scale * assScale`, dan dipakai untuk font size, outline, shadow, letter spacing, padding kotak, margin kiri-kanan, serta radius glow. Font size sekarang tidak memakai batas minimum 12 px agar skala yang diterapkan tetap sesuai rumus ASS. Untuk portrait, marginV adalah `preset.margin_v * previewScale`; untuk landscape atau persegi, marginV adalah `rect.height * 0.08`.

**Diff mentah**
```diff
diff --git a/src/js/preview.js b/src/js/preview.js
index c24e7a4..7d7d949 100644
--- a/src/js/preview.js
+++ b/src/js/preview.js
@@ -64,6 +64,41 @@ export function getVideoRect(stage, video) {
   };
 }
 
+export function computePreviewMetrics({ rect, videoWidth, videoHeight, preset, settings = {} }) {
+  const hasVideoDimensions =
+    Number.isFinite(videoWidth) &&
+    videoWidth > 0 &&
+    Number.isFinite(videoHeight) &&
+    videoHeight > 0;
+  const vw = hasVideoDimensions ? videoWidth : 1080;
+  const vh = hasVideoDimensions ? videoHeight : 1920;
+  const assScale = Math.min(vw, vh) / 1080;
+  const previewScale = rect.scale * assScale;
+
+  const rawFontSize = Number(preset.font?.size ?? settings.fontSize);
+  const fontSize = Number.isFinite(rawFontSize) && rawFontSize > 0 ? rawFontSize : 20;
+  const rawOutline = Number(preset.outline ?? settings.outline);
+  const outline = Number.isFinite(rawOutline) && rawOutline >= 0 ? rawOutline : 0;
+  const rawShadow = Number(preset.shadow ?? settings.shadow);
+  const shadow = Number.isFinite(rawShadow) && rawShadow > 0 ? rawShadow * previewScale : 0;
+
+  return {
+    assScale,
+    previewScale,
+    fontSize: fontSize * previewScale,
+    outline: outline * previewScale,
+    shadow,
+    letterSpacing: Number(preset.font?.letter_spacing ?? 0) * previewScale,
+    boxPadding: Number(preset.box?.padding ?? 0) * previewScale,
+    marginLr: Number(preset.margin_lr ?? 0) * previewScale,
+    marginV:
+      vh > vw
+        ? Number(preset.margin_v ?? 0) * previewScale
+        : rect.height * 0.08,
+    glowRadius: Number(preset.glow?.radius ?? 0) * previewScale,
+  };
+}
+
 export function groupWords(words, n) {
   if (![1, 2, 3, "sentence"].includes(n)) {
     throw new RangeError("Jumlah kata per baris harus 1, 2, 3, atau sentence.");
@@ -110,29 +145,14 @@ export function renderPreview(container, words, currentMs, settings) {
   const video = document.getElementById('video-player');
   const activeVideo = video && !video.hidden ? video : null;
   const videoRect = getVideoRect(stage, activeVideo);
-  const scale = videoRect.scale;
-  const marginV = (preset.margin_v ?? 0) * scale;
-  const marginLr = (preset.margin_lr ?? 0) * scale;
-
-  const rawFontSize = Number(font?.size ?? settings.fontSize);
-  const baseFontSize = Number.isFinite(rawFontSize) && rawFontSize > 0 ? rawFontSize : 20;
-  const scaledFontSize = Math.max(12, baseFontSize * scale);
-
-  console.log("renderPreview geometry", {
-    videoWidth: activeVideo?.videoWidth ?? 0,
-    videoHeight: activeVideo?.videoHeight ?? 0,
-    stageClientWidth: stage.clientWidth,
-    stageClientHeight: stage.clientHeight,
-    scale,
-    scaledFontSize,
+  const metrics = computePreviewMetrics({
+    rect: videoRect,
+    videoWidth: activeVideo?.videoWidth,
+    videoHeight: activeVideo?.videoHeight,
+    preset,
+    settings,
   });
-
-  const rawOutline = Number(preset.outline ?? settings.outline);
-  const validOutline = Number.isFinite(rawOutline) && rawOutline >= 0 ? rawOutline : 0;
-  const scaledOutline = Math.max(0, validOutline * scale);
-
-  const shadow = preset.shadow ?? settings.shadow;
-
   // --- Ukuran dan posisi area video ---
   container.style.position = "absolute";
   container.style.left = `${videoRect.left}px`;
@@ -147,24 +167,24 @@ export function renderPreview(container, words, currentMs, settings) {
   container.style.justifyContent = "center";
   container.style.alignItems = "flex-end";
   container.style.textAlign = "center";
-  container.style.padding = `0 ${marginLr}px ${marginV}px`;
+  container.style.padding = `0 ${metrics.marginLr}px ${metrics.marginV}px`;
   container.style.pointerEvents = "none";
   container.style.zIndex = "10";
 
   // --- Font & Warna Dasar ---
   container.style.fontFamily = font ? `"${font.family}", Arial, sans-serif` : settings.font;
-  container.style.fontSize = `${scaledFontSize}px`;
+  container.style.fontSize = `${metrics.fontSize}px`;
   container.style.fontWeight = font ? (font.bold ? "700" : "400") : "";
   container.style.fontStyle = font ? (font.italic ? "italic" : "normal") : "";
-  container.style.letterSpacing = font ? `${(font.letter_spacing || 0) * scale}px` : "";
+  container.style.letterSpacing = font ? `${metrics.letterSpacing}px` : "";
   container.style.color = preset.colors?.text ?? textColor;
   container.style.textTransform = font?.uppercase ? "uppercase" : "none";
 
   // --- Outline & Glow (Hanya jika tidak ada kotak) ---
   if (!hasBox) {
-    container.style.webkitTextStroke = `${scaledOutline}px ${preset.colors?.outline ?? outlineColor}`;
-    if (glow) { container.style.textShadow = `0 0 ${Math.max(4, glow.radius * scale)}px ${glow.color}`; } else if (shadow > 0) {
-      container.style.textShadow = `0 ${shadow * scale}px ${shadow * 2 * scale}px ${shadowColor}`;
+    container.style.webkitTextStroke = `${metrics.outline}px ${preset.colors?.outline ?? outlineColor}`;
+    if (glow) { container.style.textShadow = `0 0 ${metrics.glowRadius}px ${glow.color}`; } else if (metrics.shadow > 0) {
+      container.style.textShadow = `0 ${metrics.shadow}px ${metrics.shadow * 2}px ${shadowColor}`;
     } else {
       container.style.textShadow = "none";
     }
@@ -207,7 +227,7 @@ export function renderPreview(container, words, currentMs, settings) {
 
   if (hasBox) {
     content.style.backgroundColor = preset.box.color;
-    content.style.padding = `${(preset.box.padding ?? 0) * scale}px`;
+    content.style.padding = `${metrics.boxPadding}px`;
     content.style.borderRadius = "0";
   }
```

## B. Glow ASS

**File dan baris yang diubah**
- `caption-core/src/preset_render.rs`: pemanggil pada 198 dan 220; `render_glow_events()` pada 263-277; `render_glow_single()` pada 280-297.

Kedua fungsi glow sekarang menerima `VideoGeometry`, mengalikan radius dengan `geometry.scale()`, dan menambahkan `\3c{c}` setelah `\c{c}`. Pada 1080x1920 skala tetap 1, sehingga radius tidak berubah (12); pada 720x1280 radius menjadi 8. Golden yang ada tidak memuat glow, sehingga tidak ada golden yang diperbarui.

**Diff mentah**
```diff
diff --git a/caption-core/src/preset_render.rs b/caption-core/src/preset_render.rs
index 96742a3..1ca17e5 100644
--- a/caption-core/src/preset_render.rs
+++ b/caption-core/src/preset_render.rs
@@ -195,7 +195,7 @@ pub fn render_ass_with_preset(
         match preset.emphasis {
             Emphasis::None | Emphasis::Fill => {
                 if glow_layer {
-                    render_glow_events(&mut out, preset, group);
+                    render_glow_events(&mut out, preset, group, &geometry);
                 }
                 let text = match preset.emphasis {
                     Emphasis::Fill => build_fill_text(preset, group, &geometry),
@@ -217,7 +217,7 @@ pub fn render_ass_with_preset(
                         group.words.last().unwrap().end_ms
                     };
                     if glow_layer {
-                        render_glow_single(&mut out, preset, group, start, end);
+                        render_glow_single(&mut out, preset, group, start, end, &geometry);
                     }
                     let text = build_group_text(preset, group, Some(i));
                     out.push_str(&format!(
@@ -260,26 +260,37 @@ fn build_fill_text(preset: &StylePreset, group: &Group, _geom: &VideoGeometry) -
     out.trim_end().to_owned()
 }
 
-fn render_glow_events(out: &mut String, preset: &StylePreset, group: &Group) {
+fn render_glow_events(
+    out: &mut String,
+    preset: &StylePreset,
+    group: &Group,
+    geometry: &VideoGeometry,
+) {
     let g = preset.glow.as_ref().unwrap();
-    let scale = 1.0_f64; // glow radius sudah dalam px preset
     let c = ass_color_from_hex(&g.color).unwrap_or("&H00000000&".into());
-    let r = (f64::from(g.radius) * scale).round() as u32;
+    let r = (f64::from(g.radius) * geometry.scale()).round() as u32;
     let text = build_group_text(preset, group, None);
     out.push_str(&format!(
-        "Dialogue: 0,{},{},Default,,0,0,0,,{{\\bord{r}\\blur{r}\\c{c}}}{text}\n",
+        "Dialogue: 0,{},{},Default,,0,0,0,,{{\\bord{r}\\blur{r}\\c{c}\\3c{c}}}{text}\n",
         timestamp(group.start_ms()),
         timestamp(group.end_ms()),
     ));
 }
 
-fn render_glow_single(out: &mut String, preset: &StylePreset, group: &Group, start: u32, end: u32) {
+fn render_glow_single(
+    out: &mut String,
+    preset: &StylePreset,
+    group: &Group,
+    start: u32,
+    end: u32,
+    geometry: &VideoGeometry,
+) {
     let g = preset.glow.as_ref().unwrap();
     let c = ass_color_from_hex(&g.color).unwrap_or("&H00000000&".into());
-    let r = g.radius;
+    let r = (f64::from(g.radius) * geometry.scale()).round() as u32;
     let text = build_group_text(preset, group, None);
     out.push_str(&format!(
-        "Dialogue: 0,{},{},Default,,0,0,0,,{{\\bord{r}\\blur{r}\\c{c}}}{text}\n",
+        "Dialogue: 0,{},{},Default,,0,0,0,,{{\\bord{r}\\blur{r}\\c{c}\\3c{c}}}{text}\n",
         timestamp(start),
         timestamp(end),
     ));
```

## C. Tes

**File dan baris yang diubah**
- `src/tests/preview.test.mjs`: import helper dan tes metrik pada 1080x1920, mode audio, 720x1280, landscape, dan persegi (baris 5-12, 130-209).
- `caption-core/tests/ass_preset_tests.rs`: menegaskan glow pada 1080x1920 tetap `\bord12\blur12` dengan tag warna baru, serta menambahkan tes 720x1280 untuk `\bord8\blur8` dan `\3c` (baris 201-239).

**Diff mentah**
```diff
diff --git a/caption-core/tests/ass_preset_tests.rs b/caption-core/tests/ass_preset_tests.rs
index d9c4eaa..eb4abd8 100644
--- a/caption-core/tests/ass_preset_tests.rs
+++ b/caption-core/tests/ass_preset_tests.rs
@@ -201,6 +201,10 @@ fn glow_adds_lower_layer_events() {
     let p = find_preset("baris-neon-mint").unwrap();
     let ass = render_ass_with_preset(&words_3(), &p, portrait(), &PresetOptions::default());
     let events = dialogue_lines(&ass);
+    let glow_event = events
+        .iter()
+        .find(|e| e.starts_with("Dialogue: 0,"))
+        .unwrap();
     let layer0 = events
         .iter()
         .filter(|e| e.starts_with("Dialogue: 0,"))
@@ -211,6 +215,24 @@ fn glow_adds_lower_layer_events() {
         .count();
     assert_eq!(layer0, 1, "glow = 1 event layer 0");
     assert_eq!(layer1, 1, "teks utama = 1 event layer 1");
+    assert!(glow_event.contains("\\bord12\\blur12"));
+    assert!(glow_event.contains("\\c&H00C0FF5C&\\3c&H00C0FF5C&"));
+}
+
+#[test]
+fn glow_radius_scales_for_720x1280_and_sets_secondary_color() {
+    let p = find_preset("baris-neon-mint").unwrap();
+    let ass = render_ass_with_preset(&words_3(), &p, small_portrait(), &PresetOptions::default());
+    let glow_event = dialogue_lines(&ass)
+        .into_iter()
+        .find(|line| line.starts_with("Dialogue: 0,"))
+        .unwrap();
+
+    assert!(glow_event.contains("\\bord8\\blur8"), "{glow_event}");
+    assert!(
+        glow_event.contains("\\c&H00C0FF5C&\\3c&H00C0FF5C&"),
+        "{glow_event}"
+    );
 }
 
 #[test]
diff --git a/src/tests/preview.test.mjs b/src/tests/preview.test.mjs
index 9efd066..7d13e7d 100644
--- a/src/tests/preview.test.mjs
+++ b/src/tests/preview.test.mjs
@@ -1,7 +1,12 @@
 import assert from "node:assert/strict";
 import test from "node:test";
 
-import { getVideoRect, groupWords, loadPreviewFont } from "../js/preview.js";
+import {
+  computePreviewMetrics,
+  getVideoRect,
+  groupWords,
+  loadPreviewFont,
+} from "../js/preview.js";
 
 const words = ["satu", "dua", "tiga", "empat", "lima"].map((text, index) => ({
   text,
@@ -122,3 +127,83 @@ test("memuat preset font dan memeriksa semua family sebelum menyelesaikan", asyn
     }
   }
 });
+
+const metricPreset = {
+  font: { size: 72, letter_spacing: 2 },
+  outline: 6,
+  shadow: 3,
+  box: { padding: 18 },
+  margin_v: 450,
+  margin_lr: 80,
+  glow: { radius: 12 },
+};
+
+test("menghitung preview metrics pada geometri 1080x1920", () => {
+  const metrics = computePreviewMetrics({
+    rect: { scale: 0.5, height: 960 },
+    videoWidth: 1080,
+    videoHeight: 1920,
+    preset: metricPreset,
+  });
+
+  assert.equal(metrics.assScale, 1);
+  assert.equal(metrics.previewScale, 0.5);
+  assert.equal(metrics.fontSize, 36);
+  assert.equal(metrics.outline, 3);
+  assert.equal(metrics.shadow, 1.5);
+  assert.equal(metrics.letterSpacing, 1);
+  assert.equal(metrics.boxPadding, 9);
+  assert.equal(metrics.marginLr, 40);
+  assert.equal(metrics.marginV, 225);
+  assert.equal(metrics.glowRadius, 6);
+});
+
+test("memakai ukuran referensi portrait untuk mode audio", () => {
+  const metrics = computePreviewMetrics({
+    rect: { scale: 0.5, height: 960 },
+    videoWidth: 0,
+    videoHeight: 0,
+    preset: metricPreset,
+  });
+
+  assert.equal(metrics.assScale, 1);
+  assert.equal(metrics.previewScale, 0.5);
+  assert.equal(metrics.marginV, 225);
+});
+
+test("menghitung assScale 0.6667 pada video 720x1280", () => {
+  const metrics = computePreviewMetrics({
+    rect: { scale: 0.5, height: 640 },
+    videoWidth: 720,
+    videoHeight: 1280,
+    preset: metricPreset,
+  });
+
+  assert.ok(Math.abs(metrics.assScale - 0.6667) < 0.0001);
+  assert.ok(Math.abs(metrics.previewScale - (0.5 * (720 / 1080))) < 0.0001);
+  assert.ok(Math.abs(metrics.marginV - 150) < 0.0001);
+});
+
+test("marginV landscape memakai 8 persen tinggi rect", () => {
+  const metrics = computePreviewMetrics({
+    rect: { scale: 0.5, height: 540 },
+    videoWidth: 1920,
+    videoHeight: 1080,
+    preset: metricPreset,
+  });
+
+  assert.equal(metrics.assScale, 1);
+  assert.equal(metrics.marginV, 540 * 0.08);
+});
+
+test("video persegi memakai aturan marginV landscape", () => {
+  const metrics = computePreviewMetrics({
+    rect: { scale: 0.5, height: 400 },
+    videoWidth: 1080,
+    videoHeight: 1080,
+    preset: metricPreset,
+  });
+
+  assert.equal(metrics.assScale, 1);
+  assert.equal(metrics.marginV, 400 * 0.08);
+});
```

## D. Hasil perintah validasi

### `node --test src/tests/preview.test.mjs`

```text
TAP version 13
# Subtest: mengelompokkan satu kata per baris
ok 1 - mengelompokkan satu kata per baris
  ---
  duration_ms: 5.5088
  ...
# Subtest: mengelompokkan dua kata per baris
ok 2 - mengelompokkan dua kata per baris
  ---
  duration_ms: 0.295
  ...
# Subtest: mengelompokkan tiga kata per baris
ok 3 - mengelompokkan tiga kata per baris
  ---
  duration_ms: 0.4312
  ...
# Subtest: mengembalikan array kosong untuk masukan kosong
ok 4 - mengembalikan array kosong untuk masukan kosong
  ---
  duration_ms: 0.2011
  ...
# Subtest: mempertahankan urutan kata dan tidak mengubah masukan
ok 5 - mempertahankan urutan kata dan tidak mengubah masukan
  ---
  duration_ms: 2.3597
  ...
# Subtest: menolak jumlah kata per baris di luar 1 sampai 3
ok 6 - menolak jumlah kata per baris di luar 1 sampai 3
  ---
  duration_ms: 1.4938
  ...
# Subtest: menghitung rect video portrait di stage landscape
ok 7 - menghitung rect video portrait di stage landscape
  ---
  duration_ms: 0.4668
  ...
# Subtest: menghitung rect video landscape
ok 8 - menghitung rect video landscape
  ---
  duration_ms: 0.2797
  ...
# Subtest: memakai ukuran referensi portrait jika videoWidth nol
ok 9 - memakai ukuran referensi portrait jika videoWidth nol
  ---
  duration_ms: 0.5939
  ...
# Subtest: memuat preset font dan memeriksa semua family sebelum menyelesaikan
ok 10 - memuat preset font dan memeriksa semua family sebelum menyelesaikan
  ---
  duration_ms: 1.9936
  ...
# Subtest: menghitung preview metrics pada geometri 1080x1920
ok 11 - menghitung preview metrics pada geometri 1080x1920
  ---
  duration_ms: 2.2445
  ...
# Subtest: memakai ukuran referensi portrait untuk mode audio
ok 12 - memakai ukuran referensi portrait untuk mode audio
  ---
  duration_ms: 0.2976
  ...
# Subtest: menghitung assScale 0.6667 pada video 720x1280
ok 13 - menghitung assScale 0.6667 pada video 720x1280
  ---
  duration_ms: 0.3348
  ...
# Subtest: marginV landscape memakai 8 persen tinggi rect
ok 14 - marginV landscape memakai 8 persen tinggi rect
  ---
  duration_ms: 0.1957
  ...
# Subtest: video persegi memakai aturan marginV landscape
ok 15 - video persegi memakai aturan marginV landscape
  ---
  duration_ms: 0.3156
  ...
1..15
# tests 15
# suites 0
# pass 15
# fail 0
# cancelled 0
# skipped 0
# todo 0
# duration_ms 740.891
```

### `cargo fmt --all -- --check`

```text
```

Exit code 0.

### `cargo test --workspace --no-default-features`

```text
   Compiling caption-core v0.1.0 (E:\Projects\caption-maker\caption-core)
   Compiling caption-tauri v0.1.0 (E:\Projects\caption-maker\src-tauri)
    Finished `test` profile [unoptimized + debuginfo] target(s) in 7m 43s
     Running unittests src\lib.rs (target\debug\build\caption-core/e0ff9dc0b5494f5f\out\caption_core-e0ff9dc0b5494f5f.exe)

running 0 tests
     Running tests\ass_preset_tests.rs (target\debug\build\caption-core/deaf01c29f46670e\out\ass_preset_tests-deaf01c29f46670e.exe)

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s


running 20 tests
test ass_color_rrggbb ... ok
test ass_color_rrggbbaa_alpha_inverted ... ok
test box_preset_sets_border_style_3 ... ok
test color_active_produces_one_event_per_word_contiguous ... ok
test color_active_highlights_only_active_word ... ok
test fontname_matches_preset ... ok
test fill_mode_uses_kf_tags ... ok
test glow_adds_lower_layer_events ... ok
test all_emphasis_renders_valid_ass ... ok
test glow_radius_scales_for_720x1280_and_sets_secondary_color ... ok
test golden_preset_tekan_warna_kuning ... ok
test landscape_uses_8_percent_margin_v ... ok
test no_box_preset_sets_border_style_1 ... ok
test none_mode_has_no_override_tags ... ok
test playres_matches_geometry ... ok
test scale_active_has_fscx_fscy ... ok
test scaling_1080x1920_vs_720x1280 ... ok
test underline_active_has_u1_tag ... ok
test uppercase_is_applied ... ok
test words_per_line_override_works ... ok

test result: ok. 20 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

     Running tests\ass_tests.rs (target\debug\build\caption-core/12268d26235d3a53\out\ass_tests-12268d26235d3a53.exe)

running 14 tests
test comma_in_text_is_preserved ... ok
test dialogue_uses_first_start_and_last_end ... ok
test empty_groups_only_emit_header ... ok
test braces_and_newlines_are_escaped ... ok
test groups_from_grouping_api_render_in_word_order ... ok
test header_contains_required_sections_and_event_columns ... ok
test highlight_inserts_gap_tag ... ok
test highlight_rounding_does_not_accumulate_drift ... ok
test plain_mode_has_no_karaoke_tags ... ok
test highlight_uses_exact_cumulative_word_durations ... ok
test style_line_maps_colors_to_ass_bgr_order ... ok
test timestamp_rounds_not_truncates ... ok
test timestamp_format_basic ... ok
test real_sample_fixture_matches_golden_ass ... ok

test result: ok. 14 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\ass_validator_tests.rs (target\debug\build\caption-core/c0530142c1376cf3\out\ass_validator_tests-c0530142c1376cf3.exe)

running 7 tests
test empty_input_reports_missing_sections ... ok
test malformed_dialogue_field_count_is_detected ... ok
test missing_script_info_is_detected ... ok
test rendered_ass_is_valid ... ok
test start_after_end_is_detected ... ok
test rendered_ass_with_highlight_is_valid ... ok
test text_with_commas_is_accepted ... ok

test result: ok. 7 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\audio_tests.rs (target\debug\build\caption-core/b8408b9a39a16550\out\audio_tests-b8408b9a16550.exe)

running 2 tests
test rejects_wav_with_wrong_channel_count_or_sample_rate ... ok
test loads_16khz_mono_i16_as_normalized_f32 ... ok

test result: ok. 2 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\cli_smoke_tests.rs (target\debug\build\caption-core/d9904394cacbc482\out\cli_smoke_tests-d9904394cacbc482.exe)

running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\exporter_tests.rs (target\debug\build\caption-core/98b18280ec921d13\out\exporter_tests-98b18280ec921d13.exe)

running 6 tests
test empty_groups_produce_no_events ... ok
test srt_rounds_not_truncates ... ok
test json_has_expected_shape ... ok
test txt_is_one_line_per_group ... ok
test srt_has_index_timestamp_and_text ... ok
test vtt_has_header_and_dot_separator ... ok

test result: ok. 6 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\group_tests.rs (target\debug\build\caption-core/1ad33e63637f0f45\out\group_tests-1ad33e63637f0f45.exe)

running 8 tests
test empty_input_returns_no_groups ... ok
test fewer_words_than_group_size_stays_in_one_group ... ok
test sentence_group_ends_at_700_ms_gap ... ok
test sentence_empty_input_returns_no_groups ... ok
test sentence_group_ends_at_punctuation ... ok
test sentence_group_has_eight_word_limit ... ok
test seven_words_are_grouped_with_remainders_for_each_size ... ok
test sentence_group_keeps_trailing_words ... ok

test result: ok. 8 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\merge_tests.rs (target\debug\build\caption-core/94b4144072d07244\out\merge_tests-94b4144072d07244.exe)

running 9 tests
test empty_input_returns_no_words ... ok
test invalid_timestamps_are_repaired ... ok
test merged_words_serialize_as_pretty_word_array ... ok
test bpe_fragments_joined ... ok
test punctuation_attached_and_spacing_starts_words ... ok
test overlapping_words_are_shifted_forward ... ok
test split_utf8_bytes_are_decoded_after_merging ... ok
test real_sample_fixture_merges_into_expected_word_count ... ok
test special_tokens_dropped ... ok

test result: ok. 9 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\preset_tests.rs (target\debug\build\caption-core/638bc7c5d4eb9ed2\out\preset_tests-638bc7c5d4eb9ed2.exe)

running 10 tests
test all_builtin_presets_valid ... ok
test categories_are_balanced ... ok
test json_uses_box_key_not_box_underscore ... ok
test find_preset_works ... ok
test preset_ids_unique ... ok
test rejects_bad_color ... ok
test rejects_bad_emphasis_scale ... ok
test rejects_bad_font_size ... ok
test rejects_bad_words_per_line ... ok
test serde_roundtrip_single_preset ... ok

test result: ok. 10 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\video_tests.rs (target\debug\build\caption-core/4a8c82b34265f3c8\out\video_tests-4a8c82b34265f3c8.exe)

running 25 tests
test burn_args_aac_audio_is_copied ... ok
test burn_args_contains_relative_ass_filter ... ok
test burn_args_has_no_size_or_fps_flags ... ok
test burn_args_no_audio_skips_audio_flags ... ok
test burn_args_non_aac_audio_is_reencoded ... ok
test burn_args_quality_bagus_uses_crf18_slow ... ok
test burn_args_quality_cepat_uses_crf23_veryfast ... ok
test default_ffprobe_for_custom_stem ... ok
test default_ffprobe_for_unix_style ... ok
test default_ffprobe_for_windows_style ... ok
test parse_basic_1080x1920_aac ... ok
test parse_audio_opus ... ok
test parse_missing_streams_fails ... ok
test parse_invalid_json_fails ... ok
test parse_missing_video_stream_fails ... ok
test parse_no_audio ... ok
test parse_progress_end ... ok
test parse_progress_out_time_us ... ok
test parse_progress_ignores_unrelated_lines ... ok
test parse_rotation_270_from_tags ... ok
test parse_rotation_90_swaps_and_detects_hdr ... ok
test parse_unknown_duration_as_zero ... ok
test percent_zero_duration_is_safe ... ok
test percent_normal ... ok
test work_dir_guard_removes_directory_on_drop ... ok

test result: ok. 25 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

     Running unittests src\lib.rs (target\debug\build\caption-tauri/ed8d9b17dbb4d19f\out\caption_tauri_lib-ed8d9b17dbb4d19f.exe)

running 33 tests
test commands::sidecar_tests::falls_back_when_exe_dir_unknown ... ok
test commands::sidecar_tests::unknown_sidecar_falls_back_to_plain_name ... ok
test commands_tests::audio_probe_detects_missing_audio_and_duration ... ok
test commands_tests::burn_manager_rejects_a_second_active_burn ... ok
test commands::sidecar_tests::falls_back_to_plain_name_when_missing ... ok
test commands::sidecar_tests::prefers_file_next_to_exe ... ok
test commands_tests::burn_manager_releases_lease_after_error ... ok
test commands_tests::burn_output_requires_mp4_extension ... ok
test commands_tests::burn_video_sidecar_integration ... ignored, requires the bundled FFmpeg sidecar with libass and libx264
test commands_tests::burn_progress_is_indeterminate_without_duration ... ok
test commands_tests::extraction_progress_maps_media_time_to_first_ten_percent ... ok
test commands_tests::burn_progress_reports_percentage_with_duration ... ok
test commands_tests::burn_manager_releases_lease_after_panic ... ok
test commands_tests::import_model_rejects_too_small_file ... ok
test commands_tests::import_model_rejects_wrong_extension_and_name ... ok
test commands_tests::list_models_reports_catalog_and_installed_quantized_files ... ok
test commands_tests::list_presets_carries_glow_and_emphasis ... ok
test commands_tests::list_presets_returns_12 ... ok
test commands_tests::preset_summary_serializes_frontend_keys ... ok
test commands_tests::render_ass_impl_accepts_sentence_wire_value ... ok
test commands_tests::render_ass_impl_bad_preset ... ok
test commands_tests::render_ass_impl_bad_words_per_line ... ok
test commands_tests::render_ass_impl_ok ... ok
test commands_tests::transcribe_manager_rejects_parallel_transcriptions ... ok
test commands_tests::validate_size_ok ... ok
test commands_tests::validate_size_rejects_bad ... ok
test commands_tests::write_export_file_for_format_rejects_unknown_format_without_writing ... ok
test commands_tests::resolve_model_path_finds_installed_model_and_reports_missing_model ... ok
test commands_tests::import_model_rejects_invalid_magic ... ok
test commands_tests::write_export_file_impl_writes_contents_and_returns_path ... ok
test commands_tests::import_model_atomically_replaces_same_filename ... ok
test commands_tests::import_model_copies_valid_model_and_leaves_no_partial_file ... ok
test commands_tests::write_export_file_for_format_renders_supported_formats ... ok

test result: ok. 32 passed; 0 failed; 1 ignored; 0 measured; 0 filtered out; finished in 0.90s

     Running unittests src\main.rs (target\debug\build\caption-tauri/dea4ac6475152698\out\caption_tauri-dea4ac6475152698.exe)

running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests caption_core

running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests caption_tauri_lib

running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
```

### `cargo clippy --workspace --all-targets -- -D warnings`

```text
    Checking caption-core v0.1.0 (E:\Projects\caption-maker\caption-core)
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

## E. PNG pembanding

Kedua frame dirender pada 4200 ms, 1080x1920, dari `src/mock/words.json` dengan latar sintetis yang digunakan `--render-frame` (bukan frame dari video asli):

- `baris-neon-mint`: `C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\baris-neon-mint-4200-batch4.png`
- `tekan-besar`: `C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\tekan-besar-4200-batch4.png`

### Perintah baris-neon-mint
```powershell
cargo run --quiet --manifest-path caption-core\Cargo.toml --bin caption-cli -- --ffmpeg 'C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\ffmpeg-bin\ffmpeg.exe' --words-json src\mock\words.json --preset baris-neon-mint --size 1080x1920 --render-frame 'C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\baris-neon-mint-4200-batch4.png' --at-ms 4200
```

**Output mentah**
```text
ffmpeg version 9.1-essentials_build-www.gyan.dev Copyright (c) 2000-2026 the FFmpeg developers
  built with gcc 16.2.0 (Rev6, Built by MSYS2 project)
  configuration: --enable-gpl --enable-version3 --enable-static --disable-w32threads --disable-autodetect --enable-cairo --enable-fontconfig --enable-iconv --enable-gnutls --enable-libxml2 --enable-gmp --enable-bzlib --enable-lzma --enable-zlib --enable-libcurl --enable-libsrt --enable-libssh --enable-libzmq --enable-avisynth --enable-sdl2 --enable-vapoursynth --enable-libwebp --enable-libx264 --enable-libx265 --enable-libxvid --enable-libaom --enable-libopenjpeg --enable-libvpx --enable-mediafoundation --enable-libass --enable-libfreetype --enable-libfribidi --enable-libharfbuzz --enable-libvidstab --enable-libvmaf --enable-libzimg --enable-amf --enable-cuda-llvm --enable-cuvid --enable-dxva2 --enable-d3d11va --enable-d3d12va --enable-ffnvcodec --enable-libvpl --enable-nvdec --enable-nvenc --enable-vaapi --enable-openal --enable-libgme --enable-libopenmpt --enable-libopencore-amrwb --enable-libmp3lame --enable-libtheora --enable-libvo-amrwbenc --enable-libgsm --enable-libopencore-amrnb --enable-libopus --enable-libspeex --enable-libvorbis --enable-librubberband
  libavutil      61. 19.100
  libavcodec     63. 24.100
  libavformat    63. 16.100
  libavdevice    63.  5.100
  libavfilter    12.  8.100
  libswscale     10. 5.100
  libswresample   7. 6.100
Input #0, lavfi, from 'color=c=0x202020:s=1080x1920':
  Duration: N/A, start: 0.000000, bitrate: N/A
  Stream #0:0: Video: wrapped_avframe, yuv420p, 1080x1920 [SAR 1:1 DAR 9:16], 25 fps, 25 tbr, 25 tbn
[Parsed_ass_0 @ 0000022e6c99dac0] libass API version: 0x1705000
[Parsed_ass_0 @ 0000022e6c99dac0] libass source: commit: 0.17.5-25-g21b5a54fceff49c126c201d4b51c6445287a5072
[Parsed_ass_0 @ 0000022e6c99dac0] Shaper: FriBidi 1.0.18 (SIMPLE) HarfBuzz-ng 15.1.0 (COMPLEX)
[Parsed_ass_0 @ 0000022e6c99dac0] Loading font file 'fonts\Anton-Regular.ttf'
[Parsed_ass_0 @ 0000022e6c99dac0] Loading font file 'fonts\Bangers-Regular.ttf'
[Parsed_ass_0 @ 0000022e6c99dac0] Loading font file 'fonts\Poppins-Bold.ttf'
[Parsed_ass_0 @ 0000022e6c99dac0] Loading font file 'fonts\Poppins-ExtraBold.ttf'
[Parsed_ass_0 @ 0000022e6c99dac0] Using font provider directwrite (with GDI)
[Parsed_ass_0 @ 0000022e6c99dac0] Added subtitle file: 'sub.ass' (2 styles, 32 events)
Stream mapping:
  Stream #0:0 -> #0:0 (wrapped_avframe (native) -> png (native))
Press [q] to stop, [?] for help
[Parsed_ass_0 @ 0000022e6c9fbe00] libass API version: 0x1705000
[Parsed_ass_0 @ 0000022e6c9fbe00] libass source: commit: 0.17.5-25-g21b5a54fceff49c126c201d4b51c6445287a5072
[Parsed_ass_0 @ 0000022e6c9fbe00] Shaper: FriBidi 1.0.18 (SIMPLE) HarfBuzz-ng 15.1.0 (COMPLEX)
[Parsed_ass_0 @ 0000022e6c9fbe00] Loading font file 'fonts\Anton-Regular.ttf'
[Parsed_ass_0 @ 0000022e6c9fbe00] Loading font file 'fonts\Bangers-Regular.ttf'
[Parsed_ass_0 @ 0000022e6c9fbe00] Loading font file 'fonts\Poppins-Bold.ttf'
[Parsed_ass_0 @ 0000022e6c9fbe00] Loading font file 'fonts\Poppins-ExtraBold.ttf'
[Parsed_ass_0 @ 0000022e6c9fbe00] Using font provider directwrite (with GDI)
[Parsed_ass_0 @ 0000022e6c9fbe00] Added subtitle file: 'sub.ass' (2 styles, 32 events)
[Parsed_ass_0 @ 0000022e6c9fbe00] fontselect: (Poppins ExtraBold, 400, 0) -> Poppins-ExtraBold, 0, Poppins-ExtraBold
Output #0, image2, to 'C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\baris-neon-mint-4200-batch4.png':
  Metadata:
    encoder         : Lavf63.16.100
  Stream #0:0: Video: png, rgb24(pc, gbr/unknown/unknown, progressive), 1080x1920 [SAR 1:1 DAR 9:16], q=2-31, 200 kb/s, 25 fps, 25 tbn
    Metadata:
      encoder         : Lavc63.24.100 png
[image2 @ 0000022e6c995740] The specified filename 'C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\baris-neon-mint-4200-batch4.png' does not contain an image sequence pattern or a pattern is invalid.
[image2 @ 0000022e6c995740] Use a pattern such as %03d for an image sequence or use the -update option (with -frames:v 1 if needed) to write a single image.
[out#0/image2 @ 0000022e6c945c00] video:65KiB audio:0KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: unknown
frame=    1 fps=0.0 q=-0.0 Lsize=N/A time=00:00:00.04 bitrate=N/A speed=0.08x elapsed=0:00:00.49    
frame output=C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\baris-neon-mint-4200-batch4.png
```

### Perintah tekan-besar
```powershell
cargo run --quiet --manifest-path caption-core\Cargo.toml --bin caption-cli -- --ffmpeg 'C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\ffmpeg-bin\ffmpeg.exe' --words-json src\mock\words.json --preset tekan-besar --size 1080x1920 --render-frame 'C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\tekan-besar-4200-batch4.png' --at-ms 4200
```

**Output mentah**
```text
ffmpeg version 9.1-essentials_build-www.gyan.dev Copyright (c) 2000-2026 the FFmpeg developers
  built with gcc 16.2.0 (Rev6, Built by MSYS2 project)
  configuration: --enable-gpl --enable-version3 --enable-static --disable-w32threads --disable-autodetect --enable-cairo --enable-fontconfig --enable-iconv --enable-gnutls --enable-libxml2 --enable-gmp --enable-bzlib --enable-lzma --enable-zlib --enable-libcurl --enable-libsrt --enable-libssh --enable-libzmq --enable-avisynth --enable-sdl2 --enable-vapoursynth --enable-libwebp --enable-libx264 --enable-libx265 --enable-libxvid --enable-libaom --enable-libopenjpeg --enable-libvpx --enable-mediafoundation --enable-libass --enable-libfreetype --enable-libfribidi --enable-libharfbuzz --enable-libvidstab --enable-libvmaf --enable-libzimg --enable-amf --enable-cuda-llvm --enable-cuvid --enable-dxva2 --enable-d3d11va --enable-d3d12va --enable-ffnvcodec --enable-libvpl --enable-nvdec --enable-nvenc --enable-vaapi --enable-openal --enable-libgme --enable-libopenmpt --enable-libopencore-amrwb --enable-libmp3lame --enable-libtheora --enable-libvo-amrwbenc --enable-libgsm --enable-libopencore-amrnb --enable-libopus --enable-libspeex --enable-libvorbis --enable-librubberband
  libavutil      61. 19.100
  libavcodec     63. 24.100
  libavformat    63. 16.100
  libavdevice    63. 5.100
  libavfilter    12. 8.100
  libswscale     10. 5.100
  libswresample   7. 6.100
Input #0, lavfi, from 'color=c=0x202020:s=1080x1920':
  Duration: N/A, start: 0.000000, bitrate: N/A
  Stream #0:0: Video: wrapped_avframe, yuv420p, 1080x1920 [SAR 1:1 DAR 9:16], 25 fps, 25 tbr, 25 tbn
[Parsed_ass_0 @ 0000018f0c8ae240] libass API version: 0x1705000
[Parsed_ass_0 @ 0000018f0c8ae240] libass source: commit: 0.17.5-25-g21b5a54fceff49c126c201d4b51c6445287a5072
[Parsed_ass_0 @ 0000018f0c8ae240] Shaper: FriBidi 1.0.18 (SIMPLE) HarfBuzz-ng 15.1.0 (COMPLEX)
[Parsed_ass_0 @ 0000018f0c8ae240] Loading font file 'fonts\Anton-Regular.ttf'
[Parsed_ass_0 @ 0000018f0c8ae240] Loading font file 'fonts\Bangers-Regular.ttf'
[Parsed_ass_0 @ 0000018f0c8ae240] Loading font file 'fonts\Poppins-Bold.ttf'
[Parsed_ass_0 @ 0000018f0c8ae240] Loading font file 'fonts\Poppins-ExtraBold.ttf'
[Parsed_ass_0 @ 0000018f0c8ae240] Using font provider directwrite (with GDI)
[Parsed_ass_0 @ 0000018f0c8ae240] Added subtitle file: 'sub.ass' (2 styles, 48 events)
Stream mapping:
  Stream #0:0 -> #0:0 (wrapped_avframe (native) -> png (native))
Press [q] to stop, [?] for help
[Parsed_ass_0 @ 0000018f0e650f00] libass API version: 0x1705000
[Parsed_ass_0 @ 0000018f0e650f00] libass source: commit: 0.17.5-25-g21b5a54fceff49c126c201d4b51c6445287a5072
[Parsed_ass_0 @ 0000018f0e650f00] Shaper: FriBidi 1.0.18 (SIMPLE) HarfBuzz-ng 15.1.0 (COMPLEX)
[Parsed_ass_0 @ 0000018f0e650f00] Loading font file 'fonts\Anton-Regular.ttf'
[Parsed_ass_0 @ 0000018f0e650f00] Loading font file 'fonts\Bangers-Regular.ttf'
[Parsed_ass_0 @ 0000018f0e650f00] Loading font file 'fonts\Poppins-Bold.ttf'
[Parsed_ass_0 @ 0000018f0e650f00] Loading font file 'fonts\Poppins-ExtraBold.ttf'
[Parsed_ass_0 @ 0000018f0e650f00] Using font provider directwrite (with GDI)
[Parsed_ass_0 @ 0000018f0e650f00] Added subtitle file: 'sub.ass' (2 styles, 48 events)
[Parsed_ass_0 @ 0000018f0e650f00] fontselect: (Poppins ExtraBold, 400, 0) -> Poppins-ExtraBold, 0, Poppins-ExtraBold
Output #0, image2, to 'C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\tekan-besar-4200-batch4.png':
  Metadata:
    encoder         : Lavf63.16.100
  Stream #0:0: Video: png, rgb24(pc, gbr/unknown/unknown, progressive), 1080x1920 [SAR 1:1 DAR 9:16], q=2-31, 200 kb/s, 25 fps, 25 tbn
    Metadata:
      encoder         : Lavc63.24.100 png
[image2 @ 0000018f0c8a7e80] The specified filename 'C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\tekan-besar-4200-batch4.png' does not contain an image sequence pattern or a pattern is invalid.
[image2 @ 0000018f0c8a7e80] Use a pattern such as %03d for an image sequence or use the -update option (with -frames:v 1 if needed) to write a single image.
[out#0/image2 @ 0000018f0c854d00] video:43KiB audio:0KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: unknown
frame=    1 fps=0.0 q=-0.0 Lsize=N/A time=00:00:00.04 bitrate=N/A speed=0.0464x elapsed=0:00:00.86    
frame output=C:\Users\Alto\.copilot\session-state\b6a299df-e35c-4cd5-acbb-f8fb66397d3c\files\preset-audit\tekan-besar-4200-batch4.png
```

## Tidak bisa dijalankan / tidak diverifikasi

- `node` tidak tersedia pada PATH awalnya. Tes Node dijalankan setelah mengunduh sementara Node.js 22.14.0 resmi ke folder sesi; semua 15 tes lulus.
- `cargo clippy --workspace --all-targets -- -D warnings` gagal pada `src-tauri/src/commands_tests.rs:150` karena `clippy::redundant_closure_call`. File itu tidak diubah karena kegagalan tidak terkait perubahan ini.
- Tidak ada pengujian visual di aplikasi Tauri atau terhadap video asli. PNG dibuat dengan fixture kata dan latar sintetis `--render-frame`.
- FFmpeg mencetak peringatan pola nama sekuens untuk satu frame PNG; kedua file tetap berhasil dibuat, dibuka, dan menampilkan subtitle.
