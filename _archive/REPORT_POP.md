# REPORT POP

## A. Model preset dan data bawaan

File/baris diubah:
- `caption-core/src/preset.rs:45-53, 101-102`
- `caption-core/src/lib.rs:25`
- `caption-core/presets/kata-tebal-putih.json:27`
- Tes kompatibilitas JSON dan daftar preset di `caption-core/tests/preset_tests.rs:101-126`

Diff mentah:

```diff
diff --git a/caption-core/presets/kata-tebal-putih.json b/caption-core/presets/kata-tebal-putih.json
index d9fcc3d..b47e1de 100644
--- a/caption-core/presets/kata-tebal-putih.json
+++ b/caption-core/presets/kata-tebal-putih.json
@@ -25,4 +25,5 @@
   "emphasis": "none",
   "emphasis_scale": null,
+  "animation": "pop",
   "words_per_line": 1,
   "alignment": 2,
diff --git a/caption-core/src/lib.rs b/caption-core/src/lib.rs
index 276ce71..9f541a4 100644
--- a/caption-core/src/lib.rs
+++ b/caption-core/src/lib.rs
@@ -22,5 +22,5 @@ pub use model::{
 };
 pub use preset::{
-    builtin_presets, find_preset, validate_preset, Emphasis, PresetBox, PresetCategory,
+    builtin_presets, find_preset, validate_preset, Animation, Emphasis, PresetBox, PresetCategory,
     PresetColors, PresetFont, PresetGlow, StylePreset,
 };
diff --git a/caption-core/src/preset.rs b/caption-core/src/preset.rs
index f203b31..d04bff9 100644
--- a/caption-core/src/preset.rs
+++ b/caption-core/src/preset.rs
@@ -43,4 +43,13 @@ pub struct PresetGlow {
 }
 
+/// Animasi saat kata caption mulai tampil.
+#[derive(Debug, Clone, Copy, Default, PartialEq, Eq, Serialize, Deserialize)]
+#[serde(rename_all = "snake_case")]
+pub enum Animation {
+    #[default]
+    None,
+    Pop,
+}
+
 /// Mode penekanan kata.
 #[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize, Deserialize)]
 #[serde(rename_all = "snake_case")]
@@ -89,4 +98,6 @@ pub struct StylePreset {
     pub emphasis: Emphasis,
     pub emphasis_scale: Option<u32>,
+    #[serde(default)]
+    pub animation: Animation,
     pub words_per_line: u8,
```

## B. Render ASS

File/baris diubah:
- `caption-core/src/preset_render.rs:6-14, 105-121, 260-300, 346-371`
- Tes ASS terkait ada di `caption-core/tests/ass_preset_tests.rs:376-503`

Diff mentah renderer:

```diff
@@ -6,5 +6,11 @@
 
 use crate::model::{Group, WordsPerLine};
-use crate::preset::{Emphasis, StylePreset};
+use crate::preset::{Animation, Emphasis, StylePreset};
+
+const POP_START_SCALE: u32 = 85;
+const POP_OVERSHOOT_SCALE: u32 = 108;
+const POP_UP_MS: u32 = 90;
+const POP_TOTAL_MS: u32 = 160;
+const POP_MIN_DURATION_MS: u32 = 40;
 
 /// Posisi anchor tengah caption sebagai persentase dari PlayRes.
@@ -97,4 +103,22 @@ fn timestamp(ms: u32) -> String {
 }
 
+fn pop_tags(preset: &StylePreset, group: &Group, start_ms: u32, end_ms: u32) -> String {
+    let duration_ms = end_ms.saturating_sub(start_ms);
+    if preset.animation != Animation::Pop
+        || group.words.len() != 1
+        || preset.emphasis == Emphasis::ScaleActive
+        || duration_ms < POP_MIN_DURATION_MS
+    {
+        return String::new();
+    }
+
+    let total_ms = duration_ms.min(POP_TOTAL_MS);
+    let up_ms =
+        (f64::from(total_ms) * f64::from(POP_UP_MS) / f64::from(POP_TOTAL_MS)).round() as u32;
+    format!(
+        "{{\\fscx{POP_START_SCALE}\\fscy{POP_START_SCALE}\\t(0,{up_ms},\\fscx{POP_OVERSHOOT_SCALE}\\fscy{POP_OVERSHOOT_SCALE})\\t({up_ms},{total_ms},\\fscx100\\fscy100)}}"
+    )
+}
+
 /// Bangun teks satu grup dengan seluruh kata, kata ke-`active` diberi override.
@@ -236,8 +260,10 @@ pub fn render_ass_with_preset(
                     _ => build_group_text(preset, group, None),
                 };
+                let pop = pop_tags(preset, group, group.start_ms(), group.end_ms());
                 out.push_str(&format!(
-                    "Dialogue: 1,{},{},Default,,0,0,0,,{}{}\n",
+                    "Dialogue: 1,{},{},Default,,0,0,0,,{}{}{}\n",
                     timestamp(group.start_ms()),
                     timestamp(group.end_ms()),
+                    pop,
                     position_override,
                     text
@@ -263,9 +289,11 @@ pub fn render_ass_with_preset(
                         );
                     }
+                    let pop = pop_tags(preset, group, start, end);
                     let text = build_group_text(preset, group, Some(i));
                     out.push_str(&format!(
-                        "Dialogue: 1,{},{},Default,,0,0,0,,{}{}\n",
+                        "Dialogue: 1,{},{},Default,,0,0,0,,{}{}{}\n",
                         timestamp(start),
                         timestamp(end),
+                        pop,
                         position_override,
                         text
@@ -316,9 +344,10 @@ fn render_glow_events(
     let r = (f64::from(g.radius) * geometry.scale()).round() as u32;
     let text = build_group_text(preset, group, None);
+    let pop = pop_tags(preset, group, group.start_ms(), group.end_ms());
     out.push_str(&format!(
-        "Dialogue: 0,{},{},Default,,0,0,0,,{}{{\\bord{r}\\blur{r}\\c{c}\\3c{c}}}{text}\n",
+        "Dialogue: 0,{},{},Default,,0,0,0,,{}{position_override}{{\\bord{r}\\blur{r}\\c{c}\\3c{c}}}{text}\n",
         timestamp(group.start_ms()),
         timestamp(group.end_ms()),
-        position_override,
+        pop,
     ));
 }
@@ -337,9 +366,10 @@ fn render_glow_single(
     let r = (f64::from(g.radius) * geometry.scale()).round() as u32;
     let text = build_group_text(preset, group, None);
+    let pop = pop_tags(preset, group, start, end);
     out.push_str(&format!(
-        "Dialogue: 0,{},{},Default,,0,0,0,,{}{{\\bord{r}\\blur{r}\\c{c}\\3c{c}}}{text}\n",
+        "Dialogue: 0,{},{},Default,,0,0,0,,{}{position_override}{{\\bord{r}\\blur{r}\\c{c}\\3c{c}}}{text}\n",
         timestamp(start),
         timestamp(end),
-        position_override,
+        pop,
     ));
 }
```

## C. Tauri `PresetSummary`

File/baris diubah:
- `src-tauri/src/commands.rs:20-23, 89, 496`
- Tes baru di `src-tauri/src/commands_tests.rs:284-303`

Diff mentah:

```diff
@@ -20,5 +20,5 @@ use tauri::{Emitter, Manager};
 use caption_core::model::Word;
 use caption_core::preset::{
-    Emphasis, PresetBox, PresetColors, PresetFont, PresetGlow, StylePreset,
+    Animation, Emphasis, PresetBox, PresetColors, PresetFont, PresetGlow, StylePreset,
 };
@@ -87,4 +87,5 @@ pub struct PresetSummary {
     pub emphasis: Emphasis,
     pub emphasis_scale: Option<u32>,
+    pub animation: Animation,
     #[serde(rename = "box")]
     pub box_: Option<PresetBox>,
@@ -493,4 +493,5 @@ pub fn list_presets_impl() -> Result<Vec<PresetSummary>, String> {
             emphasis: p.emphasis,
             emphasis_scale: p.emphasis_scale,
+            animation: p.animation,
             box_: p.box_,
```

## D. Preset mock JavaScript

File/baris diubah: `src/js/api.js:238-315`; hanya mock `kata-tebal-putih` bernilai `pop`, sebelas mock lain bernilai `none`.

Diff mentah:

```diff
@@ -236,5 +236,5 @@ export async function listPresets() {
       outline: 8, shadow: 4, box: null, margin_v: 450, margin_lr: 80,
-      glow: null, emphasis: "none", emphasis_scale: null,
+      glow: null, emphasis: "none", emphasis_scale: null, animation: "pop",
@@ -243,5 +243,5 @@ export async function listPresets() {
       outline: 18, shadow: 0, box: { color: "#8B0A3C", padding: 22 }, margin_v: 450, margin_lr: 80,
-      glow: null, emphasis: "none", emphasis_scale: null,
+      glow: null, emphasis: "none", emphasis_scale: null, animation: "none",
@@ -250,5 +250,5 @@ export async function listPresets() {
       outline: 8, shadow: 5, box: null, margin_v: 450, margin_lr: 80,
-      glow: null, emphasis: "none", emphasis_scale: null,
+      glow: null, emphasis: "none", emphasis_scale: null, animation: "none",
@@ -257,5 +257,5 @@ export async function listPresets() {
       outline: 7, shadow: 4, box: null, margin_v: 450, margin_lr: 80,
-      glow: null, emphasis: "none", emphasis_scale: null,
+      glow: null, emphasis: "none", emphasis_scale: null, animation: "none",
@@ -264,5 +264,5 @@ export async function listPresets() {
       outline: 14, shadow: 0, box: { color: "#000000", padding: 20 }, margin_v: 450, margin_lr: 80,
-      glow: null, emphasis: "none", emphasis_scale: null,
+      glow: null, emphasis: "none", emphasis_scale: null, animation: "none",
@@ -271,5 +271,5 @@ export async function listPresets() {
       outline: 14, shadow: 0, box: { color: "#FFE14D", padding: 20 }, margin_v: 450, margin_lr: 80,
-      glow: null, emphasis: "none", emphasis_scale: null,
+      glow: null, emphasis: "none", emphasis_scale: null, animation: "none",
@@ -278,5 +278,5 @@ export async function listPresets() {
       outline: 6, shadow: 0, box: null, margin_v: 450, margin_lr: 80,
-      glow: { color: "#5CFFC0", radius: 12 }, emphasis: "none", emphasis_scale: null,
+      glow: { color: "#5CFFC0", radius: 12 }, emphasis: "none", emphasis_scale: null, animation: "none",
@@ -285,5 +285,5 @@ export async function listPresets() {
       outline: 7, shadow: 3, box: null, margin_v: 450, margin_lr: 80,
-      glow: null, emphasis: "fill", emphasis_scale: null,
+      glow: null, emphasis: "fill", emphasis_scale: null, animation: "none",
@@ -292,5 +292,5 @@ export async function listPresets() {
       outline: 7, shadow: 4, box: null, margin_v: 450, margin_lr: 80,
-      glow: null, emphasis: "color_active", emphasis_scale: null,
+      glow: null, emphasis: "color_active", emphasis_scale: null, animation: "none",
@@ -299,5 +299,5 @@ export async function listPresets() {
       outline: 6, shadow: 3, box: null, margin_v: 450, margin_lr: 80,
-      glow: null, emphasis: "underline_active", emphasis_scale: null,
+      glow: null, emphasis: "underline_active", emphasis_scale: null, animation: "none",
@@ -306,5 +306,5 @@ export async function listPresets() {
       outline: 7, shadow: 4, box: null, margin_v: 450, margin_lr: 80,
-      glow: null, emphasis: "scale_active", emphasis_scale: 118,
+      glow: null, emphasis: "scale_active", emphasis_scale: 118, animation: "none",
@@ -313,5 +313,5 @@ export async function listPresets() {
       outline: 16, shadow: 0, box: { color: "#141414", padding: 18 }, margin_v: 450, margin_lr: 80,
-      glow: null, emphasis: "color_active", emphasis_scale: null,
+      glow: null, emphasis: "color_active", emphasis_scale: null, animation: "none",
```

## E. Preview CSS

File/baris diubah: `src/js/preview.js:67-95, 354-377, 444-450`.
Preview CSS hanya diperbarui sekitar 4 kali per detik melalui `timeupdate`; karena elemen dibuat ulang setiap render, animasi CSS ini terlihat kasar. Tidak ada loop tambahan untuk jalur CSS.

Diff mentah:

```diff
@@ -65,4 +65,32 @@ export function getVideoRect(stage, video) {
 }
 
+export const POP_START_SCALE = 85;
+export const POP_OVERSHOOT_SCALE = 108;
+export const POP_UP_MS = 90;
+export const POP_TOTAL_MS = 160;
+export const POP_MIN_DURATION_MS = 40;
+
+// samakan dengan POP_* di preset_render.rs
+export function computePopScale(elapsedMs, durationMs) {
+  if (!Number.isFinite(elapsedMs) || !Number.isFinite(durationMs)) return 1;
+  if (durationMs < POP_MIN_DURATION_MS) return 1;
+
+  const totalMs = Math.min(POP_TOTAL_MS, durationMs);
+  const upMs = Math.round((totalMs * POP_UP_MS) / POP_TOTAL_MS);
+
+  if (elapsedMs <= 0) return POP_START_SCALE / 100;
+  if (elapsedMs >= totalMs) return 1;
+  if (elapsedMs <= upMs) {
+    return (
+      POP_START_SCALE +
+      ((POP_OVERSHOOT_SCALE - POP_START_SCALE) * elapsedMs) / upMs
+    ) / 100;
+  }
+  return (
+    POP_OVERSHOOT_SCALE -
+    ((POP_OVERSHOOT_SCALE - 100) * (elapsedMs - upMs)) / (totalMs - upMs)
+  ) / 100;
+}
+
 export function getLibassCanvasSize(rect, devicePixelRatio = 1) {
@@ -326,4 +354,13 @@ export function renderPreview(container, words, currentMs, settings) {
 
   const displayWords = Array.isArray(activeGroup) ? activeGroup : [activeGroup];
+  const popScale =
+    preset.animation === "pop" &&
+    emphasis !== "scale_active" &&
+    displayWords.length === 1
+      ? computePopScale(
+          currentMs - displayWords[0].start_ms,
+          displayWords[0].end_ms - displayWords[0].start_ms,
+        )
+      : null;
@@ -333,4 +370,8 @@ export function renderPreview(container, words, currentMs, settings) {
   content.style.position = "relative";
   content.style.zIndex = "2";
+  if (popScale !== null) {
+    content.style.transform = `scale(${popScale})`;
+    content.style.transformOrigin = "50% 100%";
+  }
@@ -403,4 +444,7 @@ export function renderPreview(container, words, currentMs, settings) {
     );
     applyCaptionPosition(content, position);
+    if (popScale !== null) {
+      content.style.transform = `translate(-50%, -50%) scale(${popScale})`;
+    }
```

## F. Tes

File/baris diubah:
- `caption-core/tests/ass_preset_tests.rs:376-503`
- `caption-core/tests/preset_tests.rs:101-126`
- `src-tauri/src/commands_tests.rs:284-303`
- `src/tests/preview.test.mjs:5-30`

Diff mentah tes:

```diff
@@ -1,4 +1,4 @@
 use caption_core::model::{Group, Word, WordsPerLine};
-use caption_core::preset::find_preset;
+use caption_core::preset::{find_preset, Animation, Emphasis};
@@ -373,4 +373,132 @@ fn fontname_matches_preset() {
 }
 
+#[test]
+fn pop_events_start_with_exact_tags_and_validate() {
+    let preset = find_preset("kata-tebal-putih").unwrap();
+    let ass = render_ass_with_preset(&words_3(), &preset, portrait(), &PresetOptions::default());
+    let expected = r"{\fscx85\fscy85\t(0,90,\fscx108\fscy108)\t(90,160,\fscx100\fscy100)}";
+    let events = dialogue_lines(&ass);
+    assert_eq!(events.len(), 3);
+    for event in events {
+        let text = event.splitn(10, ',').nth(9).unwrap();
+        assert!(text.starts_with(expected));
+    }
+    assert!(validate_ass(&ass).is_valid());
+}
+
+#[test]
+fn pop_tag_uses_event_duration_and_skips_short_events() {
+    let preset = find_preset("kata-tebal-putih").unwrap();
+    let render_duration = |duration_ms: u32| {
+        let group = Group {
+            words: vec![Word {
+                text: "pop".into(),
+                start_ms: 1000,
+                end_ms: 1000 + duration_ms,
+            }],
+        };
+        let ass = render_ass_with_preset(&[group], &preset, portrait(), &PresetOptions::default());
+        dialogue_lines(&ass)[0].to_owned()
+    };
+    let hundred_ms = render_duration(100);
+    assert!(hundred_ms.contains(
+        r"{\fscx85\fscy85\t(0,56,\fscx108\fscy108)\t(56,100,\fscx100\fscy100)}"
+    ));
+    let thirty_ms = render_duration(30);
+    assert!(!thirty_ms.contains(r"\fscx85"));
+}
+
+#[test]
+fn pop_is_disabled_for_non_pop_mult_word_and_scale_active_cases() {
+    let words_two = vec![Group {
+        words: vec![
+            Word { text: "satu".into(), start_ms: 1000, end_ms: 1500 },
+            Word { text: "dua".into(), start_ms: 1500, end_ms: 2100 },
+        ],
+    }];
+    let mut no_animation = find_preset("kata-bangers").unwrap();
+    no_animation.words_per_line = 1;
+    let ass = render_ass_with_preset(&words_two, &no_animation, portrait(), &PresetOptions::default());
+    assert!(dialogue_lines(&ass).iter().all(|event| !event.contains(r"\fscx85")));
+
+    let pop = find_preset("kata-tebal-putih").unwrap();
+    let override_two = PresetOptions {
+        words_per_line: Some(WordsPerLine::Two),
+        ..PresetOptions::default()
+    };
+    let ass = render_ass_with_preset(&words_two, &pop, portrait(), &override_two);
+    assert!(dialogue_lines(&ass).iter().all(|event| !event.contains(r"\fscx85")));
+
+    let mut scale_active = find_preset("tekan-besar").unwrap();
+    scale_active.animation = Animation::Pop;
+    let ass = render_ass_with_preset(
+        &words_two,
+        &scale_active,
+        portrait(),
+        &PresetOptions {
+            words_per_line: Some(WordsPerLine::One),
+            ..PresetOptions::default()
+        },
+    );
+    assert!(dialogue_lines(&ass).iter().all(|event| !event.contains(r"\fscx85")));
+    assert_eq!(scale_active.emphasis, Emphasis::ScaleActive);
+}
+
+#[test]
+fn glow_and_primary_events_both_receive_pop_tags() {
+    let mut preset = find_preset("baris-neon-mint").unwrap();
+    preset.animation = Animation::Pop;
+    let ass = render_ass_with_preset(
+        &words_3(),
+        &preset,
+        portrait(),
+        &PresetOptions {
+            words_per_line: Some(WordsPerLine::One),
+            ..PresetOptions::default()
+        },
+    );
+    let expected_start = r"{\fscx85\fscy85\t(0,90,\fscx108\fscy108)\t(90,160,\fscx100\fscy100)}";
+    let events = dialogue_lines(&ass);
+    let layer0: Vec<_> = events.iter().filter(|e| e.starts_with("Dialogue: 0,")).collect();
+    let layer1: Vec<_> = events.iter().filter(|e| e.starts_with("Dialogue: 1,")).collect();
+    assert_eq!(layer0.len(), 3);
+    assert_eq!(layer1.len(), 3);
+    for event in layer0.into_iter().chain(layer1) {
+        assert!(event.splitn(10, ',').nth(9).unwrap().starts_with(expected_start));
+    }
+}
@@ -1,4 +1,4 @@
 use caption_core::preset::{
-    builtin_presets, find_preset, validate_preset, Emphasis, PresetCategory, StylePreset,
+    builtin_presets, find_preset, validate_preset, Animation, Emphasis, PresetCategory, StylePreset,
 };
@@ -97,2 +97,29 @@ fn json_uses_box_key_not_box_underscore() {
     assert!(!json.contains("\"box_\":"), "JSON tidak boleh pakai box_");
 }
+
+#[test]
+fn animation_defaults_to_none_and_rejects_unknown_values() {
+    let preset = find_preset("kata-bangers").unwrap();
+    let mut value = serde_json::to_value(&preset).unwrap();
+    value.as_object_mut().unwrap().remove("animation");
+    let legacy: StylePreset = serde_json::from_value(value).unwrap();
+    assert_eq!(legacy.animation, Animation::None);
+    let mut value = serde_json::to_value(&preset).unwrap();
+    value["animation"] = serde_json::json!("bounce");
+    assert!(serde_json::from_value::<StylePreset>(value).is_err());
+}
+
+#[test]
+fn only_kata_tebal_putih_has_pop_animation() {
+    for preset in builtin_presets().unwrap() {
+        assert_eq!(
+            preset.animation,
+            if preset.id == "kata-tebal-putih" { Animation::Pop } else { Animation::None },
+            "{}",
+            preset.id
+        );
+    }
+}
@@ -281,4 +281,22 @@ fn list_presets_returns_12() {
 }
 
+#[test]
+fn list_presets_includes_animation_and_serializes_its_name() {
+    let presets = list_presets_impl().unwrap();
+    for preset in presets {
+        let expected = if preset.id == "kata-tebal-putih" {
+            Animation::Pop
+        } else {
+            Animation::None
+        };
+        assert_eq!(preset.animation, expected, "{}", preset.id);
+        let json = serde_json::to_value(&preset).unwrap();
+        assert_eq!(
+            json["animation"],
+            if expected == Animation::Pop { "pop" } else { "none" }
+        );
+    }
+}
@@ -6,4 +6,5 @@ import {
   clampCaptionPosition,
   computePreviewMetrics,
+  computePopScale,
@@ -14,4 +15,19 @@ import {
 
+test("menghitung skala animasi pop sesuai keyframe", () => {
+  assert.equal(computePopScale(0, 300), 0.85);
+  assert.equal(computePopScale(45, 300), 0.965);
+  assert.equal(computePopScale(90, 300), 1.08);
+  assert.equal(computePopScale(160, 300), 1);
+  assert.equal(computePopScale(500, 300), 1);
+  assert.equal(computePopScale(-10, 300), 0.85);
+  assert.equal(computePopScale(0, 30), 1);
+});
+
+test("menginterpolasi animasi pop untuk durasi 100 ms", () => {
+  const expected = 0.85 + ((1.08 - 0.85) * 50) / 56;
+  assert.ok(Math.abs(computePopScale(50, 100) - expected) < 1e-12);
+});
```

Diff mentah lengkap tes ASS dan schema:

```diff
diff --git a/caption-core/tests/ass_preset_tests.rs b/caption-core/tests/ass_preset_tests.rs
index 87ed1df..d3f0e7c 100644
--- a/caption-core/tests/ass_preset_tests.rs
+++ b/caption-core/tests/ass_preset_tests.rs
@@ -1,4 +1,4 @@
 use caption_core::model::{Group, Word, WordsPerLine};
-use caption_core::preset::find_preset;
+use caption_core::preset::{find_preset, Animation, Emphasis};
 use caption_core::preset_render::{
     ass_color_from_hex, render_ass_with_preset, CaptionPosition, PresetOptions, VideoGeometry,
@@ -373,4 +373,136 @@ fn fontname_matches_preset() {
     assert!(style.contains(",Anton,"), "Fontname harus Anton: {style}");
 }
 
+#[test]
+fn pop_events_start_with_exact_tags_and_validate() {
+    let preset = find_preset("kata-tebal-putih").unwrap();
+    let ass = render_ass_with_preset(&words_3(), &preset, portrait(), &PresetOptions::default());
+    let expected =
+        r"{\fscx85\fscy85\t(0,90,\fscx108\fscy108)\t(90,160,\fscx100\fscy100)}";
+    let events = dialogue_lines(&ass);
+    assert_eq!(events.len(), 3);
+    for event in events {
+        let text = event.splitn(10, ',').nth(9).unwrap();
+        assert!(
+            text.starts_with(expected),
+            "pop harus menjadi blok override pertama: {event}"
+        );
+    }
+    assert!(validate_ass(&ass).is_valid());
+}
+
+#[test]
+fn pop_tag_uses_event_duration_and_skips_short_events() {
+    let preset = find_preset("kata-tebal-putih").unwrap();
+    let render_duration = |duration_ms: u32| {
+        let group = Group {
+            words: vec![Word {
+                text: "pop".into(),
+                start_ms: 1000,
+                end_ms: 1000 + duration_ms,
+            }],
+        };
+        let ass =
+            render_ass_with_preset(&[group], &preset, portrait(), &PresetOptions::default());
+        dialogue_lines(&ass)[0].to_owned()
+    };
+
+    let hundred_ms = render_duration(100);
+    assert!(hundred_ms.contains(
+        r"{\fscx85\fscy85\t(0,56,\fscx108\fscy108)\t(56,100,\fscx100\fscy100)}"
+    ));
+    let thirty_ms = render_duration(30);
+    assert!(!thirty_ms.contains(r"\fscx85"));
+}
+
+#[test]
+fn pop_is_disabled_for_non_pop_mult_word_and_scale_active_cases() {
+    let words_two = vec![Group {
+        words: vec![
+            Word {
+                text: "satu".into(),
+                start_ms: 1000,
+                end_ms: 1500,
+            },
+            Word {
+                text: "dua".into(),
+                start_ms: 1500,
+                end_ms: 2100,
+            },
+        ],
+    }];
+
+    let mut no_animation = find_preset("kata-bangers").unwrap();
+    no_animation.words_per_line = 1;
+    let ass = render_ass_with_preset(
+        &words_two,
+        &no_animation,
+        portrait(),
+        &PresetOptions::default(),
+    );
+    assert!(dialogue_lines(&ass)
+        .iter()
+        .all(|event| !event.contains(r"\fscx85")));
+
+    let pop = find_preset("kata-tebal-putih").unwrap();
+    let override_two = PresetOptions {
+        words_per_line: Some(WordsPerLine::Two),
+        ..PresetOptions::default()
+    };
+    let ass = render_ass_with_preset(&words_two, &pop, portrait(), &override_two);
+    assert!(dialogue_lines(&ass)
+        .iter()
+        .all(|event| !event.contains(r"\fscx85")));
+
+    let mut scale_active = find_preset("tekan-besar").unwrap();
+    scale_active.animation = Animation::Pop;
+    let ass = render_ass_with_preset(
+        &words_two,
+        &scale_active,
+        portrait(),
+        &PresetOptions {
+            words_per_line: Some(WordsPerLine::One),
+            ..PresetOptions::default()
+        },
+    );
+    assert!(dialogue_lines(&ass)
+        .iter()
+        .all(|event| !event.contains(r"\fscx85")));
+    assert_eq!(scale_active.emphasis, Emphasis::ScaleActive);
+}
+
+#[test]
+fn glow_and_primary_events_both_receive_pop_tags() {
+    let mut preset = find_preset("baris-neon-mint").unwrap();
+    preset.animation = Animation::Pop;
+    let ass = render_ass_with_preset(
+        &words_3(),
+        &preset,
+        portrait(),
+        &PresetOptions {
+            words_per_line: Some(WordsPerLine::One),
+            ..PresetOptions::default()
+        },
+    );
+    let expected_start =
+        r"{\fscx85\fscy85\t(0,90,\fscx108\fscy108)\t(90,160,\fscx100\fscy100)}";
+    let events = dialogue_lines(&ass);
+    let layer0: Vec<_> = events
+        .iter()
+        .filter(|event| event.starts_with("Dialogue: 0,"))
+        .collect();
+    let layer1: Vec<_> = events
+        .iter()
+        .filter(|event| event.starts_with("Dialogue: 1,"))
+        .collect();
+    assert_eq!(layer0.len(), 3);
+    assert_eq!(layer1.len(), 3);
+    for event in layer0.into_iter().chain(layer1) {
+        assert!(
+            event
+                .splitn(10, ',')
+                .nth(9)
+                .unwrap()
+                .starts_with(expected_start),
+            "tag pop harus mendahului tag layer lain: {event}"
+        );
+    }
+}

diff --git a/caption-core/tests/preset_tests.rs b/caption-core/tests/preset_tests.rs
index 2d51ff8..5ea3433 100644
--- a/caption-core/tests/preset_tests.rs
+++ b/caption-core/tests/preset_tests.rs
@@ -1,4 +1,4 @@
 use caption_core::preset::{
-    builtin_presets, find_preset, validate_preset, Emphasis, PresetCategory, StylePreset,
+    builtin_presets, find_preset, validate_preset, Animation, Emphasis, PresetCategory,
+    StylePreset,
 };
@@ -97,2 +97,31 @@ fn json_uses_box_key_not_box_underscore() {
     assert!(!json.contains("\"box_\":"), "JSON tidak boleh pakai box_");
 }
+
+#[test]
+fn animation_defaults_to_none_and_rejects_unknown_values() {
+    let preset = find_preset("kata-bangers").unwrap();
+    let mut value = serde_json::to_value(&preset).unwrap();
+    value.as_object_mut().unwrap().remove("animation");
+    let legacy: StylePreset = serde_json::from_value(value).unwrap();
+    assert_eq!(legacy.animation, Animation::None);
+
+    let mut value = serde_json::to_value(&preset).unwrap();
+    value["animation"] = serde_json::json!("bounce");
+    assert!(serde_json::from_value::<StylePreset>(value).is_err());
+}
+
+#[test]
+fn only_kata_tebal_putih_has_pop_animation() {
+    for preset in builtin_presets().unwrap() {
+        assert_eq!(
+            preset.animation,
+            if preset.id == "kata-tebal-putih" {
+                Animation::Pop
+            } else {
+                Animation::None
+            },
+            "{}",
+            preset.id
+        );
+    }
+}
```

Diff mentah lengkap tes Tauri:

```diff
diff --git a/src-tauri/src/commands_tests.rs b/src-tauri/src/commands_tests.rs
index 81c3692..5f1185a 100644
--- a/src-tauri/src/commands_tests.rs
+++ b/src-tauri/src/commands_tests.rs
@@ -2,5 +2,5 @@
 
 use crate::commands::*;
-use caption_core::preset::Emphasis;
+use caption_core::preset::{Animation, Emphasis};
@@ -281,4 +281,26 @@ fn list_presets_returns_12() {
 }
 
+#[test]
+fn list_presets_includes_animation_and_serializes_its_name() {
+    let presets = list_presets_impl().unwrap();
+    for preset in presets {
+        let expected = if preset.id == "kata-tebal-putih" {
+            Animation::Pop
+        } else {
+            Animation::None
+        };
+        assert_eq!(preset.animation, expected, "{}", preset.id);
+        let json = serde_json::to_value(&preset).unwrap();
+        assert_eq!(
+            json["animation"],
+            if expected == Animation::Pop {
+                "pop"
+            } else {
+                "none"
+            }
+        );
+    }
+}
```

Diff mentah lengkap tes JS:

```diff
diff --git a/src/tests/preview.test.mjs b/src/tests/preview.test.mjs
index 8dde6d6..4b4d693 100644
--- a/src/tests/preview.test.mjs
+++ b/src/tests/preview.test.mjs
@@ -6,4 +6,5 @@ import {
   clampCaptionPosition,
   computePreviewMetrics,
+  computePopScale,
   getCaptionPosition,
   getLibassCanvasSize,
@@ -14,4 +15,19 @@ import {
 
+test("menghitung skala animasi pop sesuai keyframe", () => {
+  assert.equal(computePopScale(0, 300), 0.85);
+  assert.equal(computePopScale(45, 300), 0.965);
+  assert.equal(computePopScale(90, 300), 1.08);
+  assert.equal(computePopScale(160, 300), 1);
+  assert.equal(computePopScale(500, 300), 1);
+  assert.equal(computePopScale(-10, 300), 0.85);
+  assert.equal(computePopScale(0, 30), 1);
+});
+
+test("menginterpolasi animasi pop untuk durasi 100 ms", () => {
+  const expected = 0.85 + ((1.08 - 0.85) * 50) / 56;
+  assert.ok(Math.abs(computePopScale(50, 100) - expected) < 1e-12);
+});
```

## G. Bukti render ASS dan pemilihan waktu `--render-frame`

File dibaca (read-only): `caption-core/src/bin/caption-cli.rs:267-310, 401-405`.

Kode `render_frame` mengambil `at_ms` dari `--at-ms`, mengubahnya menjadi detik dengan `at_ms as f64 / 1000.0`, lalu mengirim nilai tersebut sebagai `-ss` FFmpeg. Input video adalah sumber lavfi `color`; filter `ass=sub.ass:fontsdir=fonts` menilai event pada waktu target itu. Perintah menaruh `-ss` setelah `-frames:v 1` dan sebelum path output. Untuk fixture, kata pertama mulai pada 120 ms, jadi frame diminta pada 120, 160, 200, dan 280 ms.

Perintah ASS yang berhasil:

```text
cargo run -p caption-core --features whisper --bin caption-cli -- --words-json src\mock\words.json --preset kata-tebal-putih --size 1080x1920 -o target\pop-proof\pop.ass
```

Output mentah:

```text
Compiling caption-core v0.1.0 (E:\Projects\caption-maker\caption-core)
Finished `dev` profile [unoptimized + debuginfo] target(s) in 17.43s
Running `target\debug\caption-cli.exe --words-json src\mock\words.json --preset kata-tebal-putih --size 1080x1920 -o target\pop-proof\pop.ass`
words=48 groups=48 output=target\pop-proof\pop.ass
```

Tiga Dialogue pertama, dibaca langsung dari ASS yang dihasilkan:

```text
Dialogue: 1,0:00:00.12,0:00:00.36,Default,,0,0,0,,{\fscx85\fscy85\t(0,90,\fscx108\fscy108)\t(90,160,\fscx100\fscy100)}LAGI
Dialogue: 1,0:00:00.39,0:00:00.74,Default,,0,0,0,,{\fscx85\fscy85\t(0,90,\fscx108\fscy108)\t(90,160,\fscx100\fscy100)}CARI
Dialogue: 1,0:00:00.77,0:00:01.40,Default,,0,0,0,,{\fscx85\fscy85\t(0,90,\fscx108\fscy108)\t(90,160,\fscx100\fscy100)}KAUTION
```

Perintah render frame yang berhasil:

```text
target\debug\caption-cli.exe --words-json src\mock\words.json --preset kata-tebal-putih --size 1080x1920 --render-frame E:\Projects\caption-maker\target\pop-proof\pop-120.png --at-ms 120
target\debug\caption-cli.exe --words-json src\mock\words.json --preset kata-tebal-putih --size 1080x1920 --render-frame E:\Projects\caption-maker\target\pop-proof\pop-160.png --at-ms 160
target\debug\caption-cli.exe --words-json src\mock\words.json --preset kata-tebal-putih --size 1080x1920 --render-frame E:\Projects\caption-maker\target\pop-proof\pop-200.png --at-ms 200
target\debug\caption-cli.exe --words-json src\mock\words.json --preset kata-tebal-putih --size 1080x1920 --render-frame E:\Projects\caption-maker\target\pop-proof\pop-280.png --at-ms 280
```

Path dan ukuran berkas PNG:

```text
E:\Projects\caption-maker\target\pop-proof\pop-120.png  39165
E:\Projects\caption-maker\target\pop-proof\pop-160.png  39726
E:\Projects\caption-maker\target\pop-proof\pop-200.png  39819
E:\Projects\caption-maker\target\pop-proof\pop-280.png  39776
```

## H. Validasi

Perintah:
`node --check src\js\api.js; Write-Output "api.js exit: $LASTEXITCODE"; node --check src\js\preview.js; Write-Output "preview.js exit: $LASTEXITCODE"; node --check src\tests\preview.test.mjs; Write-Output "preview.test.mjs exit: $LASTEXITCODE"`

Output mentah:

```text
api.js exit: 0
preview.js exit: 0
preview.test.mjs exit: 0
```

Perintah: `node --test src\tests\*.test.mjs`

Output mentah:

```text
✔ menghitung skala animasi pop sesuai keyframe (1.7276ms)
✔ menginterpolasi animasi pop untuk durasi 100 ms (0.2977ms)
✔ mengelompokkan satu kata per baris (1.0716ms)
✔ mengelompokkan dua kata per baris (0.8093ms)
✔ mengelompokkan tiga kata per baris (0.3516ms)
✔ mengembalikan array kosong untuk masukan kosong (0.22ms)
✔ mempertahankan urutan kata dan tidak mengubah masukan (0.4227ms)
✔ menolak jumlah kata per baris di luar 1 sampai 3 (0.5524ms)
✔ menghitung rect video portrait di stage landscape (0.7562ms)
✔ menghitung rect video landscape (1.0199ms)
✔ memakai ukuran referensi portrait jika videoWidth nol (0.244ms)
✔ menghitung bitmap canvas untuk rect portrait (0.1962ms)
✔ menghitung bitmap canvas untuk rect landscape (1.0243ms)
✔ menghitung bitmap canvas dengan DPR 2 (0.1778ms)
✔ memetakan setiap family libass ke file font yang sesuai (0.2686ms)
✔ menghitung anchor tengah caption relatif terhadap videoRect (0.1794ms)
✔ membatasi anchor agar seluruh blok dan efeknya berada di area video (0.1513ms)
✔ mengubah drag pixel menjadi persen dan membatasi posisi akhir (0.1706ms)
✔ memuat preset font dan memeriksa semua family sebelum menyelesaikan (0.6331ms)
✔ menghitung preview metrics pada geometri 1080x1920 (0.2903ms)
✔ memakai ukuran referensi portrait untuk mode audio (0.1219ms)
✔ menghitung assScale 0.6667 pada video 720x1280 (0.1125ms)
✔ marginV landscape memakai 8 persen tinggi rect (0.0843ms)
✔ video persegi memakai aturan marginV landscape (0.0782ms)
✔ mengedit teks memangkas spasi tepi tanpa mengubah masukan (1.7943ms)
✔ menggabungkan dengan kata berikutnya tanpa spasi (0.5225ms)
✔ menghapus kata menghasilkan daftar baru (0.3609ms)
✔ teks dengan spasi dipecah proporsional tanpa celah atau tumpang tindih (0.8637ms)
✔ teks kosong pada edit menghapus kata (0.2606ms)
✔ mengembalikan hasil asli dengan salinan objek baru (0.3015ms)
✔ mengganti satu kata dengan kata lain tanpa mengubah waktunya (0.8578ms)
✔ mempertahankan waktu token yang sama saat jumlah kata tidak berubah (0.7017ms)
✔ menyisipkan kata di tengah dengan membagi jeda tetangga (1.3756ms)
✔ menyisipkan kata di ujung kelompok tanpa mengubah waktu token yang sama (0.5936ms)
✔ menghapus kata tengah atau ujung tanpa menggeser waktu kata yang tersisa (0.3633ms)
✔ mengganti beberapa kata dengan satu kata dalam rentang waktu yang sama (0.522ms)
✔ mengganti satu kata dengan beberapa kata secara proporsional (0.2905ms)
✔ membagi waktu pengganti menurut jumlah huruf Unicode (11.0995ms)
✔ teks kelompok kosong menghapus semua kata kelompok (0.3533ms)
✔ tokenisasi mengabaikan spasi ganda dan spasi tepi (0.2421ms)
✔ rentang kelompok pengganti mempertahankan waktu total dan tidak tumpang tindih (0.2097ms)
✔ applyGroupText tidak memutasi daftar kata masukan (0.2135ms)
✔ menolak gabung kata terakhir dan indeks yang tidak valid (0.9597ms)
ℹ tests 43
ℹ suites 0
ℹ pass 43
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 171.9766
```

Perintah: `cargo fmt --all -- --check`

Output mentah:

```text
```

Perintah: `cargo test --workspace --no-default-features`

Output mentah:

```text
Compiling caption-core v0.1.0 (E:\Projects\caption-maker\caption-core)
Compiling caption-tauri v0.1.0 (E:\Projects\caption-maker\src-tauri)
Finished `test` profile [unoptimized + debuginfo] target(s) in 1m 21s
     Running unittests src\lib.rs (target\debug\build\caption-core/e0ff9dc0b5494f5f\out\caption_core-e0ff9dc0b5494f5f.exe)

running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\ass_preset_tests.rs (target\debug\build\caption-core/deaf01c29f46670e\out\ass_preset_tests-deaf01c29f46670e.exe)

running 25 tests
test ass_color_rrggbb ... ok
test ass_color_rrggbbaa_alpha_inverted ... ok
test box_preset_sets_border_style_3 ... ok
test color_active_highlights_only_active_word ... ok
test all_emphasis_renders_valid_ass ... ok
test color_active_produces_one_event_per_word_contiguous ... ok
test fill_mode_uses_kf_tags ... ok
test fontname_matches_preset ... ok
test custom_position_applies_to_glow_and_primary_events_at_playres_resolution ... ok
test glow_and_primary_events_both_receive_pop_tags ... ok
test glow_adds_lower_layer_events ... ok
test glow_radius_scales_for_720x1280_and_sets_secondary_color ... ok
test golden_preset_tekan_warna_kuning ... ok
test landscape_uses_8_percent_margin_v ... ok
test none_mode_has_no_override_tags ... ok
test playres_matches_geometry ... ok
test no_box_preset_sets_border_style_1 ... ok
test pop_events_start_with_exact_tags_and_validate ... ok
test pop_tag_uses_event_duration_and_skips_short_events ... ok
test pop_is_disabled_for_non_pop_mult_word_and_scale_active_cases ... ok
test scale_active_has_fscx_fscy ... ok
test underline_active_has_u1_tag ... ok
test scaling_1080x1920_vs_720x1280 ... ok
test uppercase_is_applied ... ok
test words_per_line_override_works ... ok

test result: ok. 25 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.02s

     Running tests\ass_tests.rs (target\debug\build\caption-core/12268d26235d3a53\out\ass_tests-12268d26235d3a53.exe)

running 14 tests
test comma_in_text_is_preserved ... ok
test braces_and_newlines_are_escaped ... ok
test empty_groups_only_emit_header ... ok
test dialogue_uses_first_start_and_last_end ... ok
test groups_from_grouping_api_render_in_word_order ... ok
test header_contains_required_sections_and_event_columns ... ok
test highlight_inserts_gap_tag ... ok
test highlight_rounding_does_not_accumulate_drift ... ok
test plain_mode_has_no_karaoke_tags ... ok
test highlight_uses_exact_cumulative_word_durations ... ok
test style_line_maps_colors_to_ass_bgr_order ... ok
test real_sample_fixture_matches_golden_ass ... ok
test timestamp_rounds_not_truncates ... ok
test timestamp_format_basic ... ok

test result: ok. 14 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

     Running tests\ass_validator_tests.rs (target\debug\build\caption-core/c0530142c1376cf3\out\ass_validator_tests-c0530142c1376cf3.exe)

running 7 tests
test empty_input_reports_missing_sections ... ok
test malformed_dialogue_field_count_is_detected ... ok
test missing_script_info_is_detected ... ok
test rendered_ass_is_valid ... ok
test rendered_ass_with_highlight_is_valid ... ok
test start_after_end_is_detected ... ok
test text_with_commas_is_accepted ... ok

test result: ok. 7 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

     Running tests\audio_tests.rs (target\debug\build\caption-core/b8408b9a39a16550\out\audio_tests-b8408b9a16550.exe)

running 2 tests
test rejects_wav_with_wrong_channel_count_or_sample_rate ... ok
test loads_16khz_mono_i16_as_normalized_f32 ... ok

test result: ok. 2 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

     Running tests\cli_smoke_tests.rs (target\debug\build\caption-core/d9904394cacbc482\out\cli_smoke_tests-d9904394cacbc482.exe)

running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\exporter_tests.rs (target\debug\build\caption-core/98b18280ec921d13\out\exporter_tests-98b18280ec921d13.exe)

running 6 tests
test empty_groups_produce_no_events ... ok
test json_has_expected_shape ... ok
test srt_has_index_timestamp_and_text ... ok
test srt_rounds_not_truncates ... ok
test txt_is_one_line_per_group ... ok
test vtt_has_header_and_dot_separator ... ok

test result: ok. 6 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\group_tests.rs (target\debug\build\caption-core/1ad33e63637f0f45\out\group_tests-1ad33e63637f0f45.exe)

running 8 tests
test fewer_words_than_group_size_stays_in_one_group ... ok
test empty_input_returns_no_groups ... ok
test sentence_empty_input_returns_no_groups ... ok
test sentence_group_ends_at_700_ms_gap ... ok
test sentence_group_ends_at_punctuation ... ok
test sentence_group_has_eight_word_limit ... ok
test sentence_group_keeps_trailing_words ... ok
test seven_words_are_grouped_with_remainders_for_each_size ... ok

test result: ok. 8 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

     Running tests\merge_tests.rs (target\debug\build\caption-core/94b4144072d07244\out\merge_tests-94b4144072d07244.exe)

running 9 tests
test empty_input_returns_no_words ... ok
test invalid_timestamps_are_repaired ... ok
test bpe_fragments_joined ... ok
test merged_words_serialize_as_pretty_word_array ... ok
test punctuation_attached_and_spacing_starts_words ... ok
test overlapping_words_are_shifted_forward ... ok
test special_tokens_dropped ... ok
test split_utf8_bytes_are_decoded_after_merging ... ok
test real_sample_fixture_merges_into_expected_word_count ... ok

test result: ok. 9 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\preset_tests.rs (target\debug\build\caption-core/638bc7c5d4eb9ed2\out\preset_tests-638bc7c5d4eb9ed2.exe)

running 12 tests
test categories_are_balanced ... ok
test animation_defaults_to_none_and_rejects_unknown_values ... ok
test find_preset_works ... ok
test all_builtin_presets_valid ... ok
test only_kata_tebal_putih_has_pop_animation ... ok
test preset_ids_unique ... ok
test json_uses_box_key_not_box_underscore ... ok
test rejects_bad_color ... ok
test rejects_bad_emphasis_scale ... ok
test rejects_bad_font_size ... ok
test rejects_bad_words_per_line ... ok
test serde_roundtrip_single_preset ... ok

test result: ok. 12 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

     Running tests\video_tests.rs (target\debug\build\caption-core/4a8c82b34265f3c8\out\video_tests-4a8c82b34265f3c8.exe)

running 25 tests
test burn_args_has_no_size_or_fps_flags ... ok
test burn_args_contains_relative_ass_filter ... ok
test burn_args_aac_audio_is_copied ... ok
test burn_args_no_audio_skips_audio_flags ... ok
test burn_args_quality_bagus_uses_crf18_slow ... ok
test burn_args_quality_cepat_uses_crf23_veryfast ... ok
test burn_args_non_aac_audio_is_reencoded ... ok
test default_ffprobe_for_custom_stem ... ok
test default_ffprobe_for_unix_style ... ok
test default_ffprobe_for_windows_style ... ok
test parse_basic_1080x1920_aac ... ok
test parse_audio_opus ... ok
test parse_invalid_json_fails ... ok
test parse_missing_streams_fails ... ok
test parse_missing_video_stream_fails ... ok
test parse_no_audio ... ok
test parse_progress_end ... ok
test parse_progress_ignores_unrelated_lines ... ok
test parse_progress_out_time_us ... ok
test parse_rotation_270_from_tags ... ok
test parse_unknown_duration_as_zero ... ok
test parse_rotation_90_swaps_and_detects_hdr ... ok
test percent_normal ... ok
test percent_zero_duration_is_safe ... ok
test work_dir_guard_removes_directory_on_drop ... ok

test result: ok. 25 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

     Running unittests src\lib.rs (target\debug\build\caption-tauri/ed8d9b17dbb4d19f\out\caption_tauri_lib-ed8d9b17dbb4d19f.exe)

running 38 tests
test commands::sidecar_tests::falls_back_when_exe_dir_unknown ... ok
test commands::sidecar_tests::unknown_sidecar_falls_back_to_plain_name ... ok
test commands::sidecar_tests::falls_back_to_plain_name_when_missing ... ok
test commands::sidecar_tests::prefers_file_next_to_exe ... ok
test commands_tests::audio_probe_detects_missing_audio_and_duration ... ok
test commands_tests::burn_manager_rejects_a_second_active_burn ... ok
test commands_tests::burn_manager_releases_lease_after_error ... ok
test commands_tests::burn_manager_releases_lease_after_panic ... ok
test commands_tests::burn_video_sidecar_integration ... ignored, requires the bundled FFmpeg sidecar with libass and libx264
test commands_tests::burn_output_requires_mp4_extension ... ok
test commands_tests::burn_progress_is_indeterminate_without_duration ... ok
test commands_tests::burn_progress_reports_percentage_with_duration ... ok
test commands_tests::export_ass_forwards_caption_position ... ok
test commands_tests::extraction_progress_maps_media_time_to_first_ten_percent ... ok
test commands_tests::import_model_rejects_invalid_magic ... ok
test commands_tests::import_model_rejects_too_small_file ... ok
test commands_tests::import_model_rejects_wrong_extension_and_name ... ok
test commands_tests::list_models_reports_catalog_and_installed_quantized_files ... ok
test commands_tests::list_presets_carries_glow_and_emphasis ... ok
test commands_tests::list_presets_returns_12 ... ok
test commands_tests::list_presets_includes_animation_and_serializes_its_name ... ok
test commands_tests::render_ass_impl_accepts_sentence_wire_value ... ok
test commands_tests::preset_summary_serializes_frontend_keys ... ok
test commands_tests::render_ass_impl_bad_words_per_line ... ok
test commands_tests::render_ass_impl_bad_preset ... ok
test commands_tests::render_ass_position_is_applied_to_primary_and_glow_events ... ok
test commands_tests::render_ass_impl_ok ... ok
test commands_tests::render_request_accepts_legacy_payload_without_caption_position ... ok
test commands_tests::render_ass_rejects_invalid_caption_position ... ok
test commands_tests::transcribe_manager_rejects_parallel_transcriptions ... ok
test commands_tests::resolve_model_path_finds_installed_model_and_reports_missing_model ... ok
test commands_tests::validate_size_ok ... ok
test commands_tests::validate_size_rejects_bad ... ok
test commands_tests::write_export_file_for_format_rejects_unknown_format_without_writing ... ok
test commands_tests::write_export_file_impl_writes_contents_and_returns_path ... ok
test commands_tests::write_export_file_for_format_renders_supported_formats ... ok
test commands_tests::import_model_copies_valid_model_and_leaves_no_partial_file ... ok
test commands_tests::import_model_atomically_replaces_same_filename ... ok

test result: ok. 37 passed; 0 failed; 1 ignored; 0 measured; 0 filtered out; finished in 0.38s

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

Perintah: `cargo clippy --workspace --all-targets -- -D warnings`

Output mentah:

```text
Checking caption-core v0.1.0 (E:\Projects\caption-maker\caption-core)
Checking caption-tauri v0.1.0 (E:\Projects\caption-maker\src-tauri)
Finished `dev` profile [unoptimized + debuginfo] target(s) in 34.76s
```

Perintah: `git diff --stat`

Output mentah:

```text
 caption-core/presets/kata-tebal-putih.json |   1 +
 caption-core/src/lib.rs                    |   2 +-
 caption-core/src/preset.rs                 |  11 +++
 caption-core/src/preset_render.rs          |  44 ++++++++--
 caption-core/tests/ass_preset_tests.rs     | 134 ++++++++++++++++++++++++++++-
 caption-core/tests/preset_tests.rs         |  31 ++++++-
 src-tauri/src/commands.rs                  |   4 +-
 src-tauri/src/commands_tests.rs            |  24 +++++-
 src/js/api.js                              |  24 +++---
 src/js/preview.js                          |  44 ++++++++++
 src/tests/preview.test.mjs                 |  16 ++++
 11 files changed, 311 insertions(+), 24 deletions(-)
```

## Tidak bisa dijalankan / tidak diverifikasi

```text
Perintah awal `cargo run -p caption-core --no-default-features --bin caption-cli -- ...` gagal karena target caption-cli membutuhkan feature whisper. Perintah berikutnya dengan `--features whisper` berhasil.

Run awal `cargo test --workspace --no-default-features` gagal compile di `ass_preset_tests.rs` karena tipe durasi closure terinferensi sebagai `i32`, sedangkan timestamp memakai `u32`. Parameter closure diberi tipe `u32`; run workspace berikutnya berhasil.

Run awal tes JavaScript gagal pada perbandingan ketat `0.965` karena hasil interpolasi floating-point `0.9650000000000001`. Interpolasi diperbaiki agar menghitung persen terlebih dahulu; run berikutnya lulus 43 tes.

Render percobaan pertama memakai output relatif dari temporary working directory dan gagal karena file tujuan tidak ditemukan. Render ulang dengan path absolut berhasil menghasilkan keempat PNG.

Animasi belum dilihat di dalam aplikasi desktop. Bukti visual yang dibuat adalah frame PNG hasil FFmpeg/libass dari ASS dan sumber warna yang digunakan `--render-frame`; tidak mewakili pemeriksaan interaktif UI desktop.

Satu tes Tauri `burn_video_sidecar_integration` diabaikan oleh suite karena memerlukan sidecar FFmpeg khusus dengan libass dan libx264.

Tidak ada perubahan pada nilai gaya preset (warna, outline, shadow, font, ukuran); perubahan data preset hanya menambahkan `animation: pop` pada kata-tebal-putih.
Tidak ada commit dan branch tidak dipindahkan.
```
