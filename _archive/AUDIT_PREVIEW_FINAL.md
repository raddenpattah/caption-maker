# Audit Spesifik Area Pratinjau Video

## Ruang lingkup

Audit statis pada `src/index.html`, `src/css/app.css`, `src/js/main.js`, dan `src/js/preview.js`, berdasarkan source yang ada saat audit. Tidak ada source code aplikasi yang diubah. Tidak dilakukan uji visual atau pengukuran computed style di WebView2.

## 1. Struktur HTML dan CSS stage

### Struktur HTML

Di `src/index.html:82–89`, player, overlay, dan watermark adalah elemen-elemen terpisah di dalam stage:

```html
<div class="preview-stage" id="preview-stage">
  <video id="video-player" class="media-player" ...></video>
  <audio id="audio-player" ...></audio>
  <div id="preview-subtitle" class="subtitle-layer" aria-live="polite">
    <span class="preview-placeholder">Pratinjau subtitle akan tampil di sini</span>
  </div>
  <div class="stage-watermark" aria-hidden="true">CAPTION MAKER</div>
</div>
```

### Ukuran stage aktif

- Aturan dasar `.preview-stage` di `src/css/app.css:396–405` menetapkan `position: relative`, `width: 100%`, `overflow: hidden`, dan latar `#1e1e24`. Tidak ada `aspect-ratio` pada aturan ini.
- Aturan `.left-column .preview-panel .preview-stage` di sekitar baris 1147 menetapkan `flex: 1 1 0`, `min-height: 0`, serta `display: flex`. Stage mengambil sisa tinggi panel preview setelah header dan kontrolnya; ukuran tinggi ditentukan layout induk, bukan rasio video.
- Workspace menggunakan dua kolom. Aturan aktif `main.workspace` (`src/css/app.css:1036–1042`) menetapkan kolom kiri `minmax(0, 1fr)` dan panel kanan 360px. Lebar stage mengikuti kolom kiri dan panelnya.
- Tidak ditemukan deklarasi `aspect-ratio` aktif untuk `.preview-stage`. Jadi stage tidak lagi dipaksa 16:9, tetapi juga **tidak otomatis berubah menjadi portrait**. Ia tetap berbentuk sesuai ruang lebar/tinggi yang diberikan layout flex/grid.

### Ukuran player dan letterbox

`src/css/app.css:407–413` dan aturan lebih spesifik sekitar baris 1161–1167 memberi player `width: 100%`, `height: 100%`, dan `object-fit: contain`. Ini membuat kotak elemen player mengisi stage, tetapi `contain` mempertahankan rasio media di dalam kotak. Bila rasio stage dan video berbeda, akan tetap ada area letterbox; latarnya sekarang abu-abu gelap, bukan hitam pekat.

**Kesimpulan WYSIWYG:** stage belum mengikuti rasio intrinsik video. Flex membuatnya sebesar sisa ruang panel, sedangkan `object-fit: contain` hanya menyesuaikan gambar di dalam stage. Karena itu masih mungkin ada ruang kosong meskipun player mengisi seluruh kotak.

## 2. Deteksi dimensi video oleh JavaScript

### Yang dilakukan `main.js`

`src/js/main.js:1159–1162` memasang listener `loadedmetadata`, `durationchange`, dan `timeupdate` untuk elemen video maupun audio. Handler metadata memanggil `updateMediaDuration(element)`. Fungsi itu membaca `element.duration`, mengubah detik ke milidetik, memperbarui label/slider, dan merender ulang preview. Fungsi tersebut **tidak** membaca `videoWidth` atau `videoHeight`, dan tidak mengubah ukuran stage.

### Yang dilakukan `preview.js`

`fitSubtitleLayerToVideo()` di `src/js/preview.js:27–47` memang membaca `video.videoWidth` dan `video.videoHeight`. Ia mengukur `stage.clientWidth`/`clientHeight`, menghitung skala `contain`, lalu menyetel CSS custom properties `--subtitle-video-left` dan `--subtitle-video-width`.

Fungsi itu hanya membatasi posisi dan lebar **overlay subtitle** agar mengikuti lebar gambar video di dalam stage. Ia tidak menyetel lebar/tinggi `.preview-stage`, tidak mengubah rasio stage, dan tidak mengubah grid/flex layout. `ResizeObserver` mengamati stage dan memanggil fungsi fit overlay saat stage berubah ukuran; observer tersebut juga tidak mengubah ukuran stage.

Dengan demikian, dimensi video dideteksi untuk penempatan teks, tetapi belum dipakai untuk membuat kotak preview mengikuti rasio asli video.

## 3. Perhitungan styling teks

Di `src/js/preview.js:90–110`, ukuran font dan outline dihitung sebagai berikut:

```js
const rawFontSize = Number(font?.size ?? settings.fontSize);
const fontSize = Number.isFinite(rawFontSize) && rawFontSize > 0 ? rawFontSize : 20;
const rawOutline = Number(preset?.outline ?? settings.outline);
const validOutline = Number.isFinite(rawOutline) && rawOutline >= 0 ? rawOutline : 0;
const outline = fontSize > 60 ? Math.min(validOutline, fontSize * 0.1) : validOutline;

container.style.fontSize = `${fontSize}px`;
container.style.webkitTextStroke = `${outline}px ${outlineColor}`;
```

- `font.size` preset dipakai langsung sebagai CSS pixel setelah pemeriksaan angka positif/finite. Tidak ada skala berdasarkan ukuran stage, dimensi sumber, atau ukuran layar preview. Jika preset tidak menyediakan ukuran, dipakai `settings.fontSize`; jika nilainya tidak valid, fallback 20px.
- Outline berasal dari preset/settings, divalidasi agar finite dan nonnegatif. Untuk font di atas 60px, outline dibatasi maksimal 10% ukuran font; ini mengurangi outline besar, tetapi bukan perhitungan berdasarkan lebar/tinggi video.
- Padding kotak di `src/js/preview.js:130–133` juga diambil langsung dari preset sebagai pixel:

```js
if (hasBox) {
  content.style.backgroundColor = preset.box.color;
  content.style.padding = `${preset.box.padding}px`;
}
```

Padding tidak diskalakan terhadap video atau stage. Dengan demikian font dan padding preset masih berukuran CSS tetap, bukan WYSIWYG terhadap resolusi/ukuran asli video.

Overlay memakai CSS custom properties untuk lebar video, sementara isi `.subtitle-content` memiliki `width: fit-content; max-width: 100%`. Ini membatasi isi ke lebar layer untuk kata yang dapat membungkus, tetapi teks panjang/tidak memiliki titik pemisah masih perlu dilihat di WebView2.

## 4. Sinkronisasi waktu dan potensi delay/race

### Jalur update normal

Listener `timeupdate` memanggil `onMediaTimeUpdate()` (`src/js/main.js:287–293`). Fungsi mengambil `currentTime` media dalam detik, mengalikannya dengan 1000, memperbarui `state.currentMs`, lalu memanggil `updateClock()`. `updateClock()` memanggil `renderPreviewText()`, yang meneruskan `currentMs` ke `renderPreview()`.

`renderPreview()` memilih grup ketika waktu saat ini ada dalam rentang `first.start_ms` hingga `last.end_ms`, lalu menghitung progres highlight per kata dari `start_ms`/`end_ms`. Konversi detik media ke milidetik kata konsisten dari source yang diperiksa.

### Risiko yang terlihat dari source

- `timeupdate` tidak dijalankan setiap frame. Pembaruan highlight dapat melompat atau terlambat untuk kata yang sangat singkat; ini keterbatasan resolusi event, bukan bukti konversi waktu salah.
- Listener dipasang pada video dan audio, tetapi `onMediaTimeUpdate()` memilih media melalui `currentMediaElement()` alih-alih memakai `event.currentTarget`. Biasanya pemilihan state sesuai media aktif, namun event tertunda dari elemen lama berpotensi memicu pembacaan elemen yang berbeda.
- `updateMediaDuration(element)` dipanggil dari `loadedmetadata` dan `durationchange` kedua elemen. Setiap event valid menetapkan `currentMs: 0` tanpa memeriksa apakah elemen tersebut media aktif. Jika event durasi muncul kembali saat pemutaran atau dari elemen yang tidak aktif, tampilan jam/overlay berpotensi reset sementara. Ini edge case yang belum direproduksi.
- Pemilihan grup memakai batas akhir inklusif (`currentMs <= last.end_ms`), sehingga pada timestamp yang tepat sama dengan akhir grup sebelumnya dan awal grup berikutnya, `.find()` dapat mempertahankan grup terdahulu untuk satu update.
- Semua kata dalam satu grup ditampilkan dari waktu awal kata pertama sampai waktu akhir kata terakhir; gradient menandai progres tiap kata. Pada jeda dalam grup, satu baris dapat tetap tampil. Ini perilaku grouping yang dapat tampak tidak sinkron jika yang diharapkan adalah setiap kata hanya muncul pada rentang waktunya sendiri.

Helper ukuran overlay hanya mengubah posisi/lebar layer; ia tidak menyentuh `currentMs`, timestamp, atau listener timing. Tidak ada perubahan kode pada audit ini.

## Ringkasan temuan

- **Stage:** fleksibel mengisi sisa panel, tanpa rasio tetap. Ia belum dibuat mengikuti rasio intrinsik video.
- **Deteksi dimensi:** `preview.js` membaca `videoWidth`/`videoHeight` untuk menghitung lebar overlay saja. `main.js` hanya memakai event metadata untuk durasi.
- **Letterbox:** masih terjadi bila rasio gambar dan kotak stage berbeda karena player memakai `object-fit: contain`; warna kosongnya abu-abu gelap.
- **WYSIWYG styling:** ukuran font dan padding kotak preset memakai CSS pixel tetap; outline memiliki clamp relatif ke font, bukan ke video.
- **Timing:** konversi satuan terlihat konsisten, tetapi `timeupdate` dapat memberi delay visual dan handler durasi tanpa guard media aktif merupakan potensi edge case.

### Belum diverifikasi

- Ukuran computed stage dan player, preset aktif, serta frekuensi aktual `timeupdate` di WebView2.
- Apakah pengguna ingin stage portrait mengikuti rasio video dengan ruang kosong di sisi panel, atau tetap mengisi panel dengan letterbox.
- Reproduksi event `durationchange` saat playback dan perbandingan frame/timestamp overlay dengan subtitle hasil burn.
