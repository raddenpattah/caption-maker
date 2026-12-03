# Audit Preset Kata Anton Kuning

## Status audit

Audit read-only terhadap preset saat ini. Tidak ada kode atau data preset yang diubah. Acuan Git: branch `poc/libass-wasm-preview`, commit `9c2b4ae`.

## Definisi preset

Sumber preset desktop ada di [kata-anton-kuning.json](caption-core/presets/kata-anton-kuning.json):

```json
{
  "id": "kata-anton-kuning",
  "name": "Kata Anton Kuning",
  "category": "kata_per_kata",
  "font": {
    "family": "Anton",
    "file": "Anton-Regular.ttf",
    "size": 104,
    "bold": false,
    "italic": false,
    "uppercase": true,
    "letter_spacing": 1
  },
  "colors": {
    "text": "#FFD400",
    "highlight": "#FFFFFF",
    "outline": "#000000",
    "shadow": "#00000080"
  },
  "outline": 8,
  "shadow": 5,
  "blur": 0,
  "box": null,
  "glow": null,
  "emphasis": "none",
  "emphasis_scale": null,
  "words_per_line": 1,
  "alignment": 2,
  "margin_v": 450,
  "margin_lr": 80
}
```

Duplikat untuk mode browser/mock berada di [api.js](src/js/api.js:248). Entri dokumentasinya ada di [PRESETS.md](PRESETS.md:49).

## Cara nilai digunakan

- **Font**: `Anton` dan `Anton-Regular.ttf` tersedia di kedua lokasi aset font, `src/assets/fonts/` dan `caption-core/assets/fonts/`. Map font libass memakai alias lowercase `anton` ke file tersebut di [preview.js](src/js/preview.js:106). Preview CSS menggunakan family `Anton`; ASS mengambil `font.family` sebagai `Fontname`.
- **Ukuran dan huruf**: `size: 104`, uppercase, dan `letter_spacing: 1` diterapkan di CSS preview dan Style ASS. Preview menskalakan ukuran sesuai area video; ASS menskalakan berdasarkan geometri video.
- **Warna teks dan outline**: teks kuning `#FFD400`, outline hitam `#000000`, ketebalan outline 8. Preview CSS memakai text stroke; ASS mengisi `PrimaryColour`, `OutlineColour`, dan `Outline`.
- **Bayangan**: `shadow: 5` dan `colors.shadow: "#00000080"` menghasilkan bayangan hitam semi-transparan dengan offset keras. Preview CSS memakai offset X/Y sebesar metrik shadow dan blur 0; ASS menggunakan field `Shadow` dan `BackColour`.
- **Highlight putih**: sekarang tidak tampil karena `emphasis: "none"`. Mengubah `colors.highlight` sendiri tidak mengubah warna kata dalam preset ini.
- **Tanpa kotak/glow/pop**: `box` dan `glow` null; emphasis none; tidak ada field animation sehingga nilainya default `none`. Jadi preset ini teks kuning satu kata per event, tanpa kotak dan tanpa pop.
- **Posisi**: `alignment: 2` berarti anchor bawah-tengah ASS. `margin_v: 450` digunakan untuk video portrait; untuk landscape renderer memilih margin 8% tinggi frame. `margin_lr: 80` menjadi margin kiri/kanan.

## Validasi dan batasan renderer

- [validate_preset](caption-core/src/preset.rs:176) memeriksa ukuran font 1–400, letter spacing -50–50, warna dalam `#RRGGBB` atau `#RRGGBBAA`, serta batas shadow/outline.
- Tes preset bawaan memvalidasi semua preset. Tes khusus Anton di [ass_preset_tests.rs](caption-core/tests/ass_preset_tests.rs:384) memastikan ASS memakai `Fontname` Anton. Tes Tauri di [commands_tests.rs](src-tauri/src/commands_tests.rs:260) memeriksa family, uppercase, dan warna teks.
- Field `blur` tersedia dan divalidasi (batas maksimum 100), tetapi pencarian pemakaian di kode render hanya menemukannya pada validasi; mengubah `"blur": 0` saja saat ini tidak mengubah hasil render.
- Preview CSS dan ASS memakai jalur render berbeda; ukuran outline dapat tampak sedikit berbeda. Sesudah perubahan preset, samakan data di JSON, mock `api.js`, dan `PRESETS.md`.

## Panduan bila akan dikustom ulang

| Yang ingin diubah | Field utama | Perhatian |
|---|---|---|
| Bentuk/ukuran huruf | `font.family`, `font.file`, `font.size`, `letter_spacing` | Family di metadata font harus sama dengan family yang dipakai renderer; file font harus tersedia dan dipetakan. |
| Huruf besar/kecil | `font.uppercase` | Berlaku untuk preview dan teks hasil ASS. |
| Warna utama | `colors.text` | `colors.highlight` tidak terlihat selama `emphasis` tetap `none`. |
| Outline | `colors.outline`, `outline` | `outline` dibatasi validator hingga 100. |
| Bayangan | `colors.shadow`, `shadow` | Atur warna dan besar offset bersama-sama. |
| Posisi teks | `alignment`, `margin_v`, `margin_lr` | `margin_v` portrait/landscape ditangani berbeda oleh renderer. |
| Animasi/penekanan | `animation`, `emphasis`, `emphasis_scale` | Ini mengubah perilaku caption, bukan hanya penampilan statis; sesuaikan tes terkait. |

Setelah kustomisasi, cek hasil di tiga tempat: data bawaan desktop, mock browser, dan dokumentasi preset. Tes yang sudah ada belum mengunci seluruh nilai Anton, jadi perubahan warna/ukuran/outline tertentu sebaiknya diberi tes regresi yang sesuai.
