# Audit Kritis: Data Preset dan Preview

## Ruang Lingkup

Audit statis pada data empat preset, renderer JavaScript, CSS preview, dan jalur data preset untuk UI. Tidak ada source aplikasi yang diubah dan tidak dilakukan pengujian visual langsung di WebView2.

## 1. Perbandingan Data Preset

Sumber: `caption-core/presets/*.json`.

| Properti | Baris Kotak Kuning | Baris Neon Mint | Kata Kotak Merah | Tekan Besar |
|---|---|---|---|---|
| ID | `baris-kotak-kuning` (`baris-kotak-kuning.json:2`) | `baris-neon-mint` (`baris-neon-mint.json:2`) | `kata-kotak-merah` (`kata-kotak-merah.json:2`) | `tekan-besar` (`tekan-besar.json:2`) |
| Font | Poppins, 64 px, bold | Poppins ExtraBold, 72 px, uppercase | Poppins ExtraBold, 88 px, uppercase | Poppins ExtraBold, 76 px, uppercase |
| Colors | text `#111111`, highlight `#8B0A3C`, outline `#FFE14D` | text `#5CFFC0`, highlight `#FFFFFF`, outline `#003820` | text `#FFFFFF`, highlight `#FFE14D`, outline `#8B0A3C` | text `#FFFFFF`, highlight `#C6FF3D`, outline `#000000` |
| Outline / shadow | 14 / 0 | 6 / 0 | 18 / 0 | 7 / 4 |
| Box | Kuning `#FFE14D`, padding 20 | `null` | Merah `#8B0A3C`, padding 22 | `null` |
| Glow | `null` | Mint `#5CFFC0`, radius 12 | `null` | `null` |
| Emphasis | `none` | `none` | `none` | `scale_active`, scale 118 |
| Words per line | 3 | 3 | 1 | 2 |

Bukti nilai penting:

- `baris-kotak-kuning.json:5–10`: warna teksnya memang hitam (`#111111`) dan memiliki box kuning; glow `null`, emphasis `none`.
- `baris-neon-mint.json:5–11`: warna teks mint, tidak memiliki box, memiliki glow mint radius 12; emphasis `none`.
- `kata-kotak-merah.json:14–27`: warna teks yang didefinisikan putih, box merah dan padding 22; glow `null`.
- `tekan-besar.json:6–10`: warna teks putih, tanpa box/glow, emphasis `scale_active` dengan `emphasis_scale` 118.

## 2. Logika `renderPreview`

### `hasBox` bukan kondisi yang mengecualikan preset tanpa box

Di `src/js/preview.js:142–152`, cabang `if (!hasBox)` menerapkan outline dan glow/shadow pada preset **tanpa** box. Cabang `else` hanya menghilangkan stroke dan shadow ketika box ada:

```js
if (!hasBox) {
  container.style.webkitTextStroke = `${scaledOutline}px ${preset.colors?.outline ?? outlineColor}`;
  if (glow) {
    container.style.textShadow = `0 0 ${Math.max(4, glow.radius * scale)}px ${glow.color}`;
  } else if (shadow > 0) {
    container.style.textShadow = `0 ${shadow * scale}px ${shadow * 2 * scale}px ${shadowColor}`;
  } else {
    container.style.textShadow = "none";
  }
} else {
  container.style.webkitTextStroke = "0px";
  container.style.textShadow = "none";
}
```

Jadi dugaan bahwa kondisi `hasBox` mengecualikan preset tanpa box **tidak sesuai dengan kode**. Justru preset tanpa box masuk ke cabang glow/outline. Untuk Baris Neon Mint, cabang tersebut akan meminta glow jika properti `preset.glow` tersedia.

### Target glow dan emphasis

- Glow dan shadow dipasang pada `container` melalui `container.style.textShadow` (`preview.js:144–147`), bukan langsung pada `span`. `text-shadow` diwariskan ke teks turunannya, sehingga dapat memengaruhi kata-kata di dalam container.
- Emphasis diproses per kata pada `preview.js:209–238`, berdasarkan apakah waktu sekarang berada dalam rentang kata. Kondisi emphasis tidak dibatasi oleh `hasBox`.
- `scale_active`, `underline_active`, `color_active`, dan `fill` memiliki cabang masing-masing. Untuk `Tekan Besar`, cabang scale membaca `preset.emphasis_scale` (`preview.js:216–219`).
- `words_per_line` dibaca dari `preset.words_per_line` (`preview.js:155–165`), lalu menentukan apakah kata dicari sendiri atau grup baris dipakai.

### Perbedaan warna yang perlu diperhatikan

Renderer saat ini membaca `preset.colors` dan menetapkan warna dasar di `preview.js:87–98, 138`. Warna highlight lalu diterapkan sesuai emphasis di `preview.js:213–238`. Ini berarti nilai warna ada di objek renderer bila data preset lengkap.

## 3. Aturan CSS Preview

Aturan dasar overlay ada di `src/css/app.css:490–502`; ia memberi warna dasar putih dan properti layout. Aturan dasar `.karaoke-word` di `app.css:525–528` hanya mengatur tampilan inline dan spasi.

Ada aturan tambahan di bagian akhir CSS yang relevan:

```css
.karaoke-word {
  display: inline-block !important;
  position: relative;
  z-index: 3;
  color: #111111 !important;
}
```

Sumber: `src/css/app.css:1446–1451`.

Deklarasi `color: #111111 !important` **mengalahkan** `span.style.color` biasa yang ditetapkan JavaScript. Ini konflik nyata dengan warna preset seperti mint, putih, dan kuning. Warnanya sama dengan nilai `text` milik Baris Kotak Kuning, sehingga preset itu tampak cocok dengan aturan global ini secara kebetulan.

Renderer juga menetapkan `span.style.webkitTextFillColor` pada cabang emphasis (`preview.js:213–238`). Properti ini berbeda dari `color` dan digunakan WebKit untuk warna isi glyph; karena itu aturan CSS di atas pasti membuat computed `color` menjadi hitam, tetapi dampak akhirnya terhadap glyph ketika `-webkit-text-fill-color` inline tersedia perlu dikonfirmasi di WebView2. Tidak ada aturan `text-shadow` atau `-webkit-text-stroke` khusus `.karaoke-word` pada CSS yang diperiksa; aturan `text-shadow` lain yang ditemukan berlaku untuk placeholder, bukan kata subtitle (`app.css:540–545`).

## 4. Alur Data Preset

`src/js/main.js:109–110` mencari objek preset langsung dari `presetCache` berdasarkan ID:

```js
function selectedPreset() {
  return presetCache.find((preset) => preset.id === selectedPresetId);
}
```

`renderPreviewText()` meneruskan objek tersebut langsung sebagai `preset` ke `renderPreview()` (`main.js:195–201`). Tidak tampak ada filter atau transformasi di jalur ini yang membuang properti.

Namun, objek yang masuk ke cache pada mode Tauri dibentuk oleh backend:

- `src-tauri/src/commands.rs:73–84`, `PresetSummary`, hanya berisi `id`, `name`, `category`, `words_per_line`, `font`, `colors`, `outline`, `shadow`, dan `box_`.
- `src-tauri/src/commands.rs:449–463`, `list_presets_impl()`, hanya menyalin properti tersebut dari preset asli.
- Sebaliknya, model lengkap `StylePreset` mencakup `glow`, `emphasis`, `emphasis_scale`, serta properti tambahan seperti `blur`, `alignment`, dan margin (`caption-core/src/preset.rs:77–94`).

Akibatnya, pada jalur Tauri:

- `box`, warna, font, outline, shadow, dan `words_per_line` terbawa.
- `glow`, `emphasis`, dan `emphasis_scale` **tidak terbawa** ke frontend.
- Baris Neon Mint tiba di renderer tanpa `glow`, sehingga cabang glow tidak dijalankan.
- Tekan Besar tiba tanpa `emphasis: "scale_active"` dan tanpa `emphasis_scale: 118`, sehingga renderer tidak memasuki cabang scale.

Jalur browser juga memakai mock dari `src/js/api.js:215–217, 258–260, 282–284`. Contoh Baris Neon Mint dan Tekan Besar di mock memuat font, colors, outline, shadow, dan box, tetapi tidak memuat `glow`, `emphasis`, atau `emphasis_scale`. Jadi mock tidak merepresentasikan data JSON lengkap untuk properti-properti tersebut.

## 5. Kesimpulan dan Rekomendasi

### Akar masalah berbasis bukti

1. **Properti preset hilang sebelum mencapai renderer.** DTO `PresetSummary` dan pemetaan `list_presets_impl()` tidak meneruskan `glow`, `emphasis`, atau `emphasis_scale`. Ini langsung menjelaskan glow Baris Neon Mint yang tidak muncul dan scale Tekan Besar yang tidak aktif. Mock browser juga tidak memiliki properti-properti tersebut.
2. **CSS memaksa warna semua kata menjadi hitam.** `color: #111111 !important` di `.karaoke-word` bertentangan dengan warna inline yang renderer atur. Nilai ini kebetulan sama dengan warna teks Baris Kotak Kuning, sedangkan Baris Neon Mint dan Tekan Besar memerlukan warna lain.
3. **Bukan karena `hasBox` meniadakan gaya untuk preset tanpa box.** Cabang tanpa box memang yang menerapkan outline/glow. Cabang emphasis juga tidak berada di bawah kondisi `hasBox`.

Data box sendiri terbawa oleh backend dan renderer menggunakannya sebagai background pada `content` (`preview.js:184–189`), sehingga kotak dapat tampil walau properti emphasis/glow lainnya tidak tersedia. Untuk Kata Kotak Merah, JSON menyatakan teks putih tetapi CSS global memaksa computed `color` hitam; tampilan yang tetap terlihat tidak membuktikan warnanya sama dengan definisi preset.

### Rekomendasi konsep

- Samakan DTO UI dan mock dengan skema `StylePreset`, minimal dengan meneruskan `glow`, `emphasis`, dan `emphasis_scale`; sinkronkan mock browser dengan JSON sumber.
- Hapus atau lunakkan aturan global `color: #111111 !important` agar warna berasal dari preset/renderer, bukan dipaksa sama untuk semua kata.
- Pertahankan pemisahan tugas: `box` mengatur latar konten; glow/outline/shadow untuk teks tanpa box; emphasis mengatur kata aktif. Jika kombinasi box dan glow kelak dibutuhkan, definisikan perilakunya secara eksplisit.
- Validasi hasil di jalur Tauri/WebView2 untuk Baris Neon Mint, Tekan Besar, Baris Kotak Kuning, dan Kata Kotak Merah; periksa `preset` yang diterima `renderPreview`, computed `color`, `-webkit-text-fill-color`, dan `text-shadow`.

Temuan berasal dari pembacaan source. Efek akhir aturan `color !important` terhadap warna glyph di WebView2 belum dipastikan melalui inspeksi visual atau DevTools.
