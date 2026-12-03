# Audit Libass

## 8. Status branch dan riwayat

### Kesimpulan

- Perubahan Batch 4 yang dilacak lewat `computePreviewMetrics` di
  `src/js/preview.js` dan tag ASS `\3c` di `caption-core/src/preset_render.rs`
  ada di branch `poc/libass-wasm-preview`. Keduanya juga sudah ada di `main`,
  jadi bukan perubahan eksklusif branch ini.
- Branch `poc/libass-wasm-preview` berada satu commit di atas `main`:
  `main` berada di `f3b9c91`, sedangkan branch ini di `b6ab5e2`. Perbedaan
  commit branch terhadap `main` adalah proof of concept libass-wasm.
- Perbaikan worker untuk kasus `subContent` kosong **belum dikomit**. File
  `src/js/preview.js` masih modified dan belum staged; versi commit `HEAD`
  belum berisi perbaikan tersebut. `src/vendor/` juga masih untracked.
- Status Git mencakup perubahan dan berkas tak terlacak lain. Pemeriksaan ini
  tidak mengubah atau membersihkan perubahan tersebut.

### Output mentah

Output `git status --short` di bawah diambil sebelum berkas audit ini dibuat.

```text
$ git status --short
 M src/css/app.css
 M src/index.html
 M src/js/main.js
 M src/js/preview.js
 M src/poc/libass-wasm-preview/fixture.ass
?? AUDIT_PREVIEW_FINAL.md
?? AUDIT_STATE.md
?? AUDIT_UI.md
?? AUdit_preview_video.md
?? PRESETS.md
?? REKAP.md
?? REPORT_BATCH1.md
?? REPORT_BATCH3.md
?? REPORT_BATCH4.md
?? REPORT_PREVIEW_B2B.md
?? REPORT_backup_20261123_105216.md
?? audit_new.md
?? audit_preset.md
?? audit_raw.md
?? audit_raw2.md
?? fix_api.js
?? fix_api.py
?? src/vendor/

$ git log --oneline -10
b6ab5e2 Add libass WASM preview proof of concept
f3b9c91 feat(caption): sync preview position and ASS rendering
674c0a2 chore: ignore backup files and record batch 5
34bf849 fix(preview): paint outline outside text fill
364d259 fix(preview): match hard shadow to ASS offsets
1bc3836 fix(preview): align preview scaling and ASS glow
5e7e375 fix(preview): match subtitle content width to ASS margins
99496e5 fix(tests): simplify burn manager error block
ecc29a8 wip: preview, preset DTO, fonts, burn UI
7dc2072 docs: update THIRD_PARTY_NOTICES (FFmpeg pin, sidecar path, UTF-8)

$ git log --oneline -5 main
f3b9c91 feat(caption): sync preview position and ASS rendering
674c0a2 chore: ignore backup files and record batch 5
34bf849 fix(preview): paint outline outside text fill
364d259 fix(preview): match hard shadow to ASS offsets
1bc3836 fix(preview): align preview scaling and ASS glow

$ git merge-base main poc/libass-wasm-preview
f3b9c91f0c6e6844f63a4c77c73b4825bf1c5b30

$ git branch -a --contains ecc29a8
  main
* poc/libass-wasm-preview
  remotes/origin/HEAD -> origin/main
  remotes/origin/main
  remotes/origin/poc/libass-wasm-preview

$ git diff --stat main...poc/libass-wasm-preview
 src/index.html                                     |    1 +
 src/poc/libass-wasm-preview/fixture.ass            |   15 +
 src/poc/libass-wasm-preview/index.html             |   47 +
 src/poc/libass-wasm-preview/poc.css                |  137 ++
 src/poc/libass-wasm-preview/poc.js                 |  115 ++
 .../vendor/jellyfin-4.2.4/COPYRIGHT                | 1009 +++++++++
 .../vendor/jellyfin-4.2.4/LICENSE                  |   21 +
 .../vendor/jellyfin-4.2.4/README.md                |  249 +++
 .../vendor/jellyfin-4.2.4/default.woff2            |  Bin 0 -> 145972 bytes
 .../subtitles-octopus-worker-legacy.js             |   26 +
 .../jellyfin-4.2.4/subtitles-octopus-worker.js     |    1 +
 .../jellyfin-4.2.4/subtitles-octopus-worker.wasm   |  Bin 0 -> 2280979 bytes
 .../jellyfin-4.2.4/subtitles-octopus.js             | 2135 ++++++++++++++++++++
 13 files changed, 3756 insertions(+)

$ git grep -n "computePreviewMetrics" -- src/js/preview.js
src/js/preview.js:143:export function computePreviewMetrics({ rect, videoWidth, videoHeight, preset, settings = {} }) {
src/js/preview.js:224:  const metrics = computePreviewMetrics({

$ git grep -n "3c" -- caption-core/src/preset_render.rs
caption-core/src/preset_render.rs:319:        "Dialogue: 0,{},{},Default,,0,0,0,,{}{{\\bord{r}\\blur{r}\\c{c}\\3c{c}}}{text}\n",
caption-core/src/preset_render.rs:340:        "Dialogue: 0,{},{},Default,,0,0,0,,{}{{\\bord{r}\\blur{r}\\c{c}\\3c{c}}}{text}\n",
```
