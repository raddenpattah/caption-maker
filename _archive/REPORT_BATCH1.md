# REPORT_BATCH1

## 1. DTO Tauri dan serialisasi preset

### File dan baris yang diubah

- `src-tauri/src/commands.rs:21` — import tipe yang sudah ada dari `caption-core/src/preset.rs`.
- `src-tauri/src/commands.rs:75–90` — tambah field ke `PresetSummary`; field `margin_v` dan `margin_lr` tetap ada.
- `src-tauri/src/commands.rs:456–475` — salin field dari preset pada `list_presets_impl()`.

Tipe yang dipakai: `PresetGlow`, `Emphasis`, dan `Option<u32>` untuk `emphasis_scale`. `Emphasis` menggunakan serde `snake_case` dari definisi di `caption-core/src/preset.rs`. Field `box_` tetap memakai `#[serde(rename = "box")]`.

### Diff incremental mentah

```diff
diff --git a/src-tauri/src/commands.rs b/src-tauri/src/commands.rs
@@
-use caption_core::preset::{PresetBox, PresetColors, PresetFont, StylePreset};
+use caption_core::preset::{
+    Emphasis, PresetBox, PresetColors, PresetFont, PresetGlow, StylePreset,
+};
@@
     pub shadow: u32,
     pub margin_v: u32,
     pub margin_lr: u32,
+    pub glow: Option<PresetGlow>,
+    pub emphasis: Emphasis,
+    pub emphasis_scale: Option<u32>,
     #[serde(rename = "box")]
     pub box_: Option<PresetBox>,
@@
             shadow: p.shadow,
             margin_v: p.margin_v,
             margin_lr: p.margin_lr,
+            glow: p.glow,
+            emphasis: p.emphasis,
+            emphasis_scale: p.emphasis_scale,
             box_: p.box_,
```

## 2. Data 12 preset mock

### File dan baris yang diubah

- `src/js/api.js:226–303` — tambah `glow`, `emphasis`, dan `emphasis_scale` ke setiap preset mock. Nilai diambil dari JSON preset yang cocok.

### Diff incremental mentah

```diff
diff --git a/src/js/api.js b/src/js/api.js
@@
       outline: 8, shadow: 4, box: null, margin_v: 450, margin_lr: 80,
+      glow: null, emphasis: "none", emphasis_scale: null,
@@
       outline: 18, shadow: 0, box: { color: "#8B0A3C", padding: 22 }, margin_v: 450, margin_lr: 80,
+      glow: null, emphasis: "none", emphasis_scale: null,
@@
       outline: 8, shadow: 5, box: null, margin_v: 450, margin_lr: 80,
+      glow: null, emphasis: "none", emphasis_scale: null,
@@
       outline: 7, shadow: 4, box: null, margin_v: 450, margin_lr: 80,
+      glow: null, emphasis: "none", emphasis_scale: null,
@@
       outline: 14, shadow: 0, box: { color: "#000000", padding: 20 }, margin_v: 450, margin_lr: 80,
+      glow: null, emphasis: "none", emphasis_scale: null,
@@
       outline: 14, shadow: 0, box: { color: "#FFE14D", padding: 20 }, margin_v: 450, margin_lr: 80,
+      glow: null, emphasis: "none", emphasis_scale: null,
@@
       outline: 6, shadow: 0, box: null, margin_v: 450, margin_lr: 80,
+      glow: { color: "#5CFFC0", radius: 12 }, emphasis: "none", emphasis_scale: null,
@@
       outline: 7, shadow: 3, box: null, margin_v: 450, margin_lr: 80,
+      glow: null, emphasis: "fill", emphasis_scale: null,
@@
       outline: 7, shadow: 4, box: null, margin_v: 450, margin_lr: 80,
+      glow: null, emphasis: "color_active", emphasis_scale: null,
@@
       outline: 6, shadow: 3, box: null, margin_v: 450, margin_lr: 80,
+      glow: null, emphasis: "underline_active", emphasis_scale: null,
@@
       outline: 7, shadow: 4, box: null, margin_v: 450, margin_lr: 80,
+      glow: null, emphasis: "scale_active", emphasis_scale: 118,
@@
       outline: 16, shadow: 0, box: { color: "#141414", padding: 18 }, margin_v: 450, margin_lr: 80,
+      glow: null, emphasis: "color_active", emphasis_scale: null,
```

## 3. Hapus override warna pada `.karaoke-word`

### File dan baris yang diubah

- `src/css/app.css:1446–1450` — hapus hanya `color: #111111 !important;` dari aturan akhir `.karaoke-word`.

### Diff incremental mentah

```diff
diff --git a/src/css/app.css b/src/css/app.css
@@
 .karaoke-word {
   display: inline-block !important;
   position: relative;
   z-index: 3;
-  color: #111111 !important;
 }
```

## 4. Tes DTO preset

### File dan baris yang diubah

- `src-tauri/src/commands_tests.rs:2` — import `Emphasis`.
- `src-tauri/src/commands_tests.rs:284–325` — tes nilai glow/emphasis dari `list_presets_impl()` dan tes key JSON.

### Diff incremental mentah

```diff
diff --git a/src-tauri/src/commands_tests.rs b/src-tauri/src/commands_tests.rs
@@
 use crate::commands::*;
+use caption_core::preset::Emphasis;
@@
     assert_eq!(boxed_json["box"]["color"].as_str(), Some("#FFE14D"));
 }
 
+#[test]
+fn list_presets_carries_glow_and_emphasis() {
+    let presets = list_presets_impl().unwrap();
+    let neon = presets
+        .iter()
+        .find(|preset| preset.id == "baris-neon-mint")
+        .unwrap();
+    let glow = neon.glow.as_ref().unwrap();
+    assert_eq!(glow.color, "#5CFFC0");
+    assert_eq!(glow.radius, 12);
+
+    let tekan = presets
+        .iter()
+        .find(|preset| preset.id == "tekan-besar")
+        .unwrap();
+    assert_eq!(tekan.emphasis, Emphasis::ScaleActive);
+    assert_eq!(tekan.emphasis_scale, Some(118));
+}
+
+#[test]
+fn preset_summary_serializes_frontend_keys() {
+    let presets = list_presets_impl().unwrap();
+    let neon = presets
+        .iter()
+        .find(|preset| preset.id == "baris-neon-mint")
+        .unwrap();
+    let neon_json = serde_json::to_value(neon).unwrap();
+    assert_eq!(neon_json["emphasis"], "none");
+    assert_eq!(neon_json["glow"]["color"], "#5CFFC0");
+    assert_eq!(neon_json["glow"]["radius"], 12);
+    assert!(neon_json.get("box").is_some());
+    assert!(neon_json.get("box_").is_none());
+
+    let tekan = presets
+        .iter()
+        .find(|preset| preset.id == "tekan-besar")
+        .unwrap();
+    let tekan_json = serde_json::to_value(tekan).unwrap();
+    assert_eq!(tekan_json["emphasis"], "scale_active");
+    assert_eq!(tekan_json["emphasis_scale"], 118);
+    assert!(tekan_json.get("glow").is_some());
+    assert!(tekan_json.get("box").is_some());
+    assert!(tekan_json.get("box_").is_none());
+}
+
 #[test]
 fn render_ass_impl_ok() {
```

## 5. Output mentah perintah validasi

### `cargo fmt --all -- --check`

Percobaan pertama, sebelum pemformatan import:

```text
Diff in \\?\E:\Projects\caption-maker\src-tauri\src\commands.rs:18:
 use tauri::{Emitter, Manager};
 
 use caption_core::model::Word;
-use caption_core::preset::{Emphasis, PresetBox, PresetColors, PresetFont, PresetGlow, StylePreset};
+use caption_core::preset::{
+    Emphasis, PresetBox, PresetColors, PresetFont, PresetGlow, StylePreset,
+};
```

Percobaan ulang setelah import diformat. Stdout/stderr kosong; exit code `0`.

### `cargo test --workspace --no-default-features`

```text
   Compiling caption-tauri v0.1.0 (E:\Projects\caption-maker\src-tauri)
    Finished `test` profile [unoptimized + debuginfo] target(s) in 5m 47s
     Running unittests src\lib.rs (target\debug\build\caption-core/e0ff9dc0b5494f5f\out\caption_core-e0ff9dc0b5494f5f.exe)

running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\ass_preset_tests.rs (target\debug\build\caption-core/deaf01c29f46670e\out\ass_preset_tests-deaf01c29f46670e.exe)

running 19 tests
test ass_color_rrggbb ... ok
test ass_color_rrggbbaa_alpha_inverted ... ok
test box_preset_sets_border_style_3 ... ok
test fill_mode_uses_kf_tags ... ok
test color_active_highlights_only_active_word ... ok
test color_active_produces_one_event_per_word_contiguous ... ok
test fontname_matches_preset ... ok
test glow_adds_lower_layer_events ... ok
test golden_preset_tekan_warna_kuning ... ok
test landscape_uses_8_percent_margin_v ... ok
test no_box_preset_sets_border_style_1 ... ok
test none_mode_has_no_override_tags ... ok
test playres_matches_geometry ... ok
test all_emphasis_renders_valid_ass ... ok
test scale_active_has_fscx_fscy ... ok
test scaling_1080x1920_vs_720x1280 ... ok
test uppercase_is_applied ... ok
test underline_active_has_u1_tag ... ok
test words_per_line_override_works ... ok

test result: ok. 19 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

     Running tests\ass_tests.rs (target\debug\build\caption-core/12268d26235d3a53\out\ass_tests-12268d26235d3a53.exe)

running 14 tests
test comma_in_text_is_preserved ... ok
test dialogue_uses_first_start_and_last_end ... ok
test empty_groups_only_emit_header ... ok
test braces_and_newlines_are_escaped ... ok
test highlight_inserts_gap_tag ... ok
test groups_from_grouping_api_render_in_word_order ... ok
test header_contains_required_sections_and_event_columns ... ok
test highlight_rounding_does_not_accumulate_drift ... ok
test highlight_uses_exact_cumulative_word_durations ... ok
test plain_mode_has_no_karaoke_tags ... ok
test timestamp_format_basic ... ok
test style_line_maps_colors_to_ass_bgr_order ... ok
test timestamp_rounds_not_truncates ... ok
test real_sample_fixture_matches_golden_ass ... ok

test result: ok. 14 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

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

     Running tests\audio_tests.rs (target\debug\build\caption-core/b8408b9a39a16550\out\audio_tests-b8408b9a39a16550.exe)

running 2 tests
test loads_16khz_mono_i16_as_normalized_f32 ... ok
test rejects_wav_with_wrong_channel_count_or_sample_rate ... ok

test result: ok. 2 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.02s

     Running tests\cli_smoke_tests.rs (target\debug\build\caption-core/d9904394cacbc482\out\cli_smoke_tests-d9904394cacbc482.exe)

running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\exporter_tests.rs (target\debug\build\caption-core/98b18280ec921d13\out\exporter_tests-98b18280ec921d13.exe)

running 6 tests
test json_has_expected_shape ... ok
test empty_groups_produce_no_events ... ok
test srt_rounds_not_truncates ... ok
test srt_has_index_timestamp_and_text ... ok
test txt_is_one_line_per_group ... ok
test vtt_has_header_and_dot_separator ... ok

test result: ok. 6 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\group_tests.rs (target\debug\build\caption-core/1ad33e63637f0f45\out\group_tests-1ad33e63637f0f45.exe)

running 8 tests
test empty_input_returns_no_groups ... ok
test sentence_empty_input_returns_no_groups ... ok
test fewer_words_than_group_size_stays_in_one_group ... ok
test sentence_group_ends_at_700_ms_gap ... ok
test sentence_group_ends_at_punctuation ... ok
test sentence_group_has_eight_word_limit ... ok
test seven_words_are_grouped_with_remainders_for_each_size ... ok
test sentence_group_keeps_trailing_words ... ok

test result: ok. 8 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\merge_tests.rs (target\debug\build\caption-core/94b4144072d07244\out\merge_tests-94b4144072d07244.exe)

running 9 tests
test empty_input_returns_no_words ... ok
test bpe_fragments_joined ... ok
test merged_words_serialize_as_pretty_word_array ... ok
test invalid_timestamps_are_repaired ... ok
test overlapping_words_are_shifted_forward ... ok
test punctuation_attached_and_spacing_starts_words ... ok
test special_tokens_dropped ... ok
test split_utf8_bytes_are_decoded_after_merging ... ok
test real_sample_fixture_merges_into_expected_word_count ... ok

test result: ok. 9 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\preset_tests.rs (target\debug\build\caption-core/638bc7c5d4eb9ed2\out\preset_tests-638bc7c5d4eb9ed2.exe)

running 10 tests
test categories_are_balanced ... ok
test all_builtin_presets_valid ... ok
test find_preset_works ... ok
test json_uses_box_key_not_box_underscore ... ok
test rejects_bad_emphasis_scale ... ok
test rejects_bad_color ... ok
test preset_ids_unique ... ok
test rejects_bad_words_per_line ... ok
test serde_roundtrip_single_preset ... ok
test rejects_bad_font_size ... ok

test result: ok. 10 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

     Running tests\video_tests.rs (target\debug\build\caption-core/4a8c82b34265f3c8\out\video_tests-4a8c82b34265f3c8.exe)

running 25 tests
test burn_args_has_no_size_or_fps_flags ... ok
test burn_args_contains_relative_ass_filter ... ok
test burn_args_aac_audio_is_copied ... ok
test burn_args_no_audio_skips_audio_flags ... ok
test burn_args_quality_bagus_uses_crf18_slow ... ok
test burn_args_non_aac_audio_is_reencoded ... ok
test default_ffprobe_for_custom_stem ... ok
test burn_args_quality_cepat_uses_crf23_veryfast ... ok
test default_ffprobe_for_unix_style ... ok
test default_ffprobe_for_windows_style ... ok
test parse_audio_opus ... ok
test parse_basic_1080x1920_aac ... ok
test parse_invalid_json_fails ... ok
test parse_missing_streams_fails ... ok
test parse_missing_video_stream_fails ... ok
test parse_no_audio ... ok
test parse_progress_end ... ok
test parse_progress_ignores_unrelated_lines ... ok
test parse_progress_out_time_us ... ok
test parse_rotation_270_from_tags ... ok
test parse_rotation_90_swaps_and_detects_hdr ... ok
test parse_unknown_duration_as_zero ... ok
test percent_normal ... ok
test percent_zero_duration_is_safe ... ok
test work_dir_guard_removes_directory_on_drop ... ok

test result: ok. 25 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

     Running unittests src\lib.rs (target\debug\build\caption-tauri/ed8d9b17dbb4d19f\out\caption_tauri_lib-ed8d9b17dbb4d19f.exe)

running 33 tests
test commands::sidecar_tests::falls_back_when_exe_dir_unknown ... ok
test commands::sidecar_tests::unknown_sidecar_falls_back_to_plain_name ... ok
test commands::sidecar_tests::prefers_file_next_to_exe ... ok
test commands_tests::audio_probe_detects_missing_audio_and_duration ... ok
test commands_tests::burn_manager_rejects_a_second_active_burn ... ok
test commands::sidecar_tests::falls_back_to_plain_name_when_missing ... ok
test commands_tests::burn_manager_releases_lease_after_error ... ok
test commands_tests::burn_manager_releases_lease_after_panic ... ok
test commands_tests::burn_output_requires_mp4_extension ... ok
test commands_tests::burn_video_sidecar_integration ... ignored, requires the bundled FFmpeg sidecar with libass and libx264
test commands_tests::burn_progress_is_indeterminate_without_duration ... ok
test commands_tests::burn_progress_reports_percentage_with_duration ... ok
test commands_tests::extraction_progress_maps_media_time_to_first_ten_percent ... ok
test commands_tests::import_model_rejects_too_small_file ... ok
test commands_tests::import_model_rejects_invalid_magic ... ok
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
test commands_tests::write_export_file_impl_writes_contents_and_returns_path ... ok
test commands_tests::import_model_atomically_replaces_same_filename ... ok
test commands_tests::import_model_copies_valid_model_and_leaves_no_partial_file ... ok
test commands_tests::write_export_file_for_format_renders_supported_formats ... ok

test result: ok. 32 passed; 0 failed; 1 ignored; 0 measured; 0 filtered out; finished in 0.30s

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

### `node --test src/tests/preview.test.mjs`

```text
TAP version 13
# Subtest: mengelompokkan satu kata per baris
ok 1 - mengelompokkan satu kata per baris
  ---
  duration_ms: 2.7097
  ...
# Subtest: mengelompokkan dua kata per baris
ok 2 - mengelompokkan dua kata per baris
  ---
  duration_ms: 0.3097
  ...
# Subtest: mengelompokkan tiga kata per baris
ok 3 - mengelompokkan tiga kata per baris
  ---
  duration_ms: 0.3954
  ...
# Subtest: mengembalikan array kosong untuk masukan kosong
ok 4 - mengembalikan array kosong untuk masukan kosong
  ---
  duration_ms: 0.1868
  ...
# Subtest: mempertahankan urutan kata dan tidak mengubah masukan
ok 5 - mempertahankan urutan kata dan tidak mengubah masukan
  ---
  duration_ms: 0.4986
  ...
# Subtest: menolak jumlah kata per baris di luar 1 sampai 3
ok 6 - menolak jumlah kata per baris di luar 1 sampai 3
  ---
  duration_ms: 0.6192
  ...
# Subtest: menghitung rect video portrait di stage landscape
ok 7 - menghitung rect video portrait di stage landscape
  ---
  duration_ms: 0.3715
  ...
# Subtest: menghitung rect video landscape
ok 8 - menghitung rect video landscape
  ---
  duration_ms: 0.1782
  ...
# Subtest: memakai ukuran referensi portrait jika videoWidth nol
ok 9 - memakai ukuran referensi portrait jika videoWidth nol
  ---
  duration_ms: 0.4611
  ...
1..9
# tests 9
# suites 0
# pass 9
# fail 0
# cancelled 0
# skipped 0
# todo 0
# duration_ms 249.8918
```

Node tidak tersedia di PATH sistem; test dijalankan menggunakan Node v22.14.0 sementara dari distribusi resmi setelah verifikasi checksum SHA256. Direktori runtime sementara dihapus setelah tes.

## Tidak bisa dijalankan / tidak diverifikasi

- `cargo clippy --workspace --all-targets -- -D warnings` gagal pada `src-tauri/src/commands_tests.rs:150` dengan `clippy::redundant_closure_call` pada closure test BurnManager. Error tersebut tidak diubah dalam batch ini.
- Node tidak terpasang di PATH sistem. `node --test` berhasil dijalankan dengan Node v22.14.0 sementara yang checksum-nya diverifikasi; runtime sementara sudah dihapus.
- Test browser/UI tidak dijalankan.
