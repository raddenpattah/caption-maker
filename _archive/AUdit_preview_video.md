# Audit Preview Video dan Overlay Subtitle

## Ruang lingkup

Audit statis pada `src/index.html`, `src/css/app.css`, `src/js/main.js`, `src/js/preview.js`, `src/js/api.js`, dan data preset yang dipakai UI. Screenshot yang dilampirkan juga diperhatikan. Tidak ada source code aplikasi yang diubah. Tanpa membuka aplikasi, saya tidak dapat memastikan computed style di WebView2 atau preset mana yang aktif saat screenshot diambil.

## 1. Struktur HTML dan CSS overlay

Struktur pada area preview:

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

`#preview-subtitle` adalah overlay CSS di dalam `.preview-stage`, bukan bagian dari elemen `<video>`. Stage menjadi containing block karena `position: relative`; video dan overlay diposisikan absolut. `.subtitle-layer` memiliki `z-index: 1`, sehingga digambar di atas video. Stage menggunakan `overflow: hidden`, sehingga overlay dapat terpotong di batas stage.

Aturan utama overlay:

```css
.subtitle-layer {
  position: absolute;
  z-index: 1;
  right: 5%;
  left: 5%;
  padding: 0 16px;
  font-size: 20px;
  font-weight: 700;
  line-height: 1.3;
  text-align: center;
  text-wrap: balance;
  pointer-events: none;
}

.subtitle-layer[data-position="middle"] {
  top: 50%;
  transform: translateY(-50%);
}

.subtitle-layer[data-position="bottom"] {
  bottom: 10%;
}
```

`font-size: 20px` adalah nilai CSS dasar, tetapi biasanya ditimpa inline oleh JavaScript berdasarkan preset. Transform yang ditemukan pada overlay hanya `translateY(-50%)` untuk posisi tengah; tidak ada `rotate()` atau `skew()` pada `.subtitle-layer`. `font-style` juga diatur oleh JavaScript dari metadata preset, bukan oleh aturan transform.

Kata-kata diletakkan dalam `.subtitle-content` (`display: flex`, `flex-wrap: wrap`, `width: fit-content`, `max-width: 100%`) dan setiap kata menjadi `.karaoke-word` (`display: inline-block; white-space: pre`). `#preview-subtitle` membentang 90% lebar **stage**, bukan lebar bagian gambar video yang benar-benar terisi. Pada video portrait yang di-`contain` di stage lebar, overlay karena itu dapat melebar melewati tepi gambar portrait ke area letterbox.

## 2. JavaScript: styling dinamis dari preset

`main.js` memuat preset dan memilih preset pertama secara default. `selectPreset()` mengganti `selectedPresetId` lalu memanggil `renderPreviewText()`. Fungsi itu memanggil `renderPreview()` dengan preset aktif dan jumlah kata efektif:

```js
function renderPreviewText() {
  const { words, currentMs, settings } = state.get();
  const hasActiveGroup = renderPreview(previewSubtitle, words, currentMs, {
    ...settings,
    preset: selectedPreset(),
    wordsPerLine: effectiveWordsPerLine(),
  });
  // ...
}
```

`preview.js` menerapkan sebagian besar gaya sebagai inline style pada `#preview-subtitle`:

```js
container.style.fontFamily = font
  ? `"${font.family}", system-ui, sans-serif`
  : settings.font;
container.style.fontSize = `${font?.size ?? settings.fontSize}px`;
container.style.fontWeight = font ? (font.bold ? "700" : "400") : "";
container.style.fontStyle = font ? (font.italic ? "italic" : "normal") : "";
container.style.letterSpacing = font ? `${font.letter_spacing}px` : "";
container.style.webkitTextStroke = `${outline}px ${outlineColor}`;
container.style.textShadow = shadow
  ? `0 ${shadow}px ${shadow * 2}px ${shadowColor}`
  : "none";
```

Jika preset memiliki kotak, inline style diterapkan pada `.subtitle-content`. Jika highlight aktif, fill kata menjadi transparan dan warna teks dibuat dengan gradient yang di-clip ke glyph:

```js
if (preset?.box) {
  content.style.backgroundColor = preset.box.color;
  content.style.padding = `${preset.box.padding}px`;
}

span.style.backgroundImage =
  `linear-gradient(to right, ${highlightColor} ${percent}%, ${textColor} ${percent}%)`;
span.style.backgroundClip = "text";
span.style.webkitBackgroundClip = "text";
span.style.webkitTextFillColor = "transparent";
```

Jadi preview memang dapat berubah besar, warna, outline, bayangan, casing, dan kotaknya ketika preset dipilih. Nilai font preset diterapkan dalam **CSS pixel** dan mengalahkan ukuran slider manual; contohnya preset dapat berukuran 88px walaupun slider UI hanya sampai 80.

### Nilai preset yang relevan

- `Kata Kotak Merah` (`caption-core/presets/kata-kotak-merah.json`): ukuran 88, `outline: 18`, warna outline dan kotak `#8B0A3C`, padding kotak 22, uppercase. Ini kombinasi paling cocok dengan gejala “garis merah/magenta tebal”.
- `Tekan Besar`: ukuran 76, outline 7px hitam, tanpa kotak.
- `Tekan Ungu Kotak Gelap`: ukuran 72, outline 16px `#141414`, kotak gelap dengan padding 18, highlight `#B388FF`.

Ketiga contoh tersebut memiliki `italic: false`. Pencarian preset tidak menemukan nilai `italic: true`; JavaScript tetap mengatur `fontStyle` dari properti itu. Tidak ditemukan transform miring pada overlay. Karena itu tampilan miring tidak dapat dikaitkan dengan `transform` CSS yang ada; bentuk huruf font yang dipilih, fallback font, atau rendering WebView perlu diperiksa secara visual.

UI desktop mengambil preset dari command `list_presets`; browser memakai daftar mock di `src/js/api.js`. Preview memakai `font.family`, tetapi tidak ditemukan `@font-face`, `document.fonts`, atau pemuatan `font.file` di CSS/JS UI; properti `font.file` pada data preset tidak digunakan oleh `preview.js`. File font pada metadata preset dengan demikian tidak terbukti dimuat ke DOM. Jika keluarga font tidak terpasang di Windows, browser dapat memakai fallback `system-ui`/`sans-serif`; lebar glyph dan pembungkusan teks bisa berbeda dari ASS hasil burn.

## 3. Sinkronisasi waktu

Alur waktu di frontend:

1. `transcribe()` di `src/js/api.js` mengembalikan daftar kata dari command Tauri tanpa konversi waktu tambahan.
2. `generateSubtitles()` menyimpan hasil ke `state.words`.
3. Event `timeupdate` pada video/audio memanggil `onMediaTimeUpdate()`. Fungsi tersebut membaca `currentTime` media dalam detik, mengubahnya menjadi milidetik, menyimpan `currentMs`, lalu memanggil `updateClock()`.
4. `updateClock()` memanggil `renderPreviewText()`, yang mengirim `currentMs` dan kata bertimestamp ke `renderPreview()`.
5. `renderPreview()` memilih grup ketika waktu saat ini ada di antara `first.start_ms` dan `last.end_ms`, lalu menghitung progres highlight per kata dari `start_ms`/`end_ms`.

Cuplikan pengambilan waktu:

```js
const currentMs = Math.round(element.currentTime * 1000);
state.update({ currentMs });
updateClock(currentMs);
```

Cuplikan pemilihan grup dan progres:

```js
return currentMs >= first.start_ms && currentMs <= last.end_ms;

const duration = Math.max(1, word.end_ms - word.start_ms);
const progress = Math.max(0, Math.min(1, (currentMs - word.start_ms) / duration));
```

Secara satuan, JavaScript mengubah detik media ke milidetik, konsisten dengan nama field kata `start_ms` dan `end_ms`; tidak terlihat konversi detik/milidetik yang terbalik pada jalur preview tersebut. Namun, ada beberapa kemungkinan keterlambatan/perbedaan tampilan:

- Render diperbarui pada event `timeupdate`, bukan per frame. Frekuensi event dapat lebih jarang daripada frame video; highlight kata pendek dapat terlihat melompat atau terlambat.
- Grup ditampilkan sepanjang rentang dari awal kata pertama sampai akhir kata terakhir. Semua kata dalam grup terlihat bersamaan; gradient-lah yang menandai progres tiap kata. Pada jeda di dalam satu grup, seluruh baris masih dapat terlihat. Ini dapat tampak tidak sinkron jika yang diharapkan adalah setiap kata muncul hanya pada intervalnya sendiri.
- Batas grup memakai `<= last.end_ms`. Jika ujung grup lama sama dengan awal grup berikutnya, pada milidetik batas keduanya cocok tetapi `.find()` memilih grup terdahulu terlebih dahulu.
- `updateMediaDuration(element)` dipanggil untuk `loadedmetadata` dan `durationchange` dari **kedua** elemen media. Setiap panggilan valid mengatur `currentMs: 0` dan durasi global tanpa memeriksa apakah elemen itu media aktif. Jika event durasi datang lagi saat pemutaran atau dari elemen yang tidak aktif, jam/overlay dapat sementara kembali ke waktu nol atau memakai durasi yang salah. Ini potensi edge case dari kode, belum direproduksi.

`currentMediaElement()` memilih video hasil burn bila `burnedPreviewActive`, selain itu memilih video/audio berdasarkan media aktif. Saat hasil burn ditampilkan, `showBurnedPreview()` menyembunyikan `#preview-subtitle`; caption di video burn adalah gambar subtitle hasil render backend, bukan overlay CSS. Screenshot yang diberikan menampilkan badge `PRATINJAU`, jadi gejala yang terlihat lebih konsisten dengan overlay CSS pada media sumber.

## 4. Analisis “TANGAN TANGAN” menjadi garis merah tebal

### Fakta kode

- Nilai CSS yang membentuk outline dibuat dari angka preset dan warna preset, misalnya `18px #8B0A3C`; format tersebut valid, bukan nilai CSS malformed.
- Preset `Kata Kotak Merah` menggabungkan font 88px, outline 18px berwarna merah gelap, kotak berwarna sama, dan padding 22px.
- `-webkit-text-stroke` disetel pada elemen induk `#preview-subtitle` dan diwariskan ke teks anak; sementara kata highlight memakai `-webkit-text-fill-color: transparent` dan gradient clipped sebagai fill.
- Overlay dibatasi berdasarkan lebar stage, bukan lebar gambar portrait. Stage juga memakai `overflow: hidden`, sehingga elemen yang terlalu lebar/tinggi dapat masuk ke letterbox atau terpotong pada tepi stage.

### Interpretasi dan tingkat kepastian

Jika preset `Kata Kotak Merah` aktif, outline 18px pada font 88px ditambah kotak/padding merah dapat membuat stroke glyph dan latar kotak saling menyatu secara visual menjadi pita tebal. Dengan fill teks transparan yang bergantung pada `background-clip: text`, hasil WebView yang tidak menampilkan fill sesuai harapan dapat makin membuat caption tampak seperti outline/blok. Angka dan warna itu sendiri valid; masalah yang paling mungkin adalah kombinasi gaya agresif serta overlay yang dihitung relatif ke stage, bukan satu properti CSS yang tidak valid.

Ini **dugaan berbasis kode**, bukan kesimpulan pasti: screenshot tidak menunjukkan ID preset yang aktif dan audit tidak mengukur computed style WebView2. Bila preset `Tekan Ungu Kotak Gelap` yang aktif, nilainya menghasilkan outline gelap 16px, bukan merah; preset tersebut masih dapat terlihat tebal, tetapi warna merah tidak cocok dengan datanya. Nilai preset aktif dan elemen DOM saat screenshot diambil diperlukan untuk memastikan penyebab spesifik.

Teks yang tampak miring juga tidak dibuktikan oleh CSS overlay: posisi tengah hanya memakai translasi vertikal dan preset yang diperiksa menyatakan `italic: false`. Font fallback dan bentuk desain glyph tetap perlu dicocokkan di WebView2.

## Kesimpulan audit

Sumber paling kuat bagi garis merah tebal adalah outline dan kotak preset merah berukuran besar—khususnya `Kata Kotak Merah`—dikombinasikan dengan highlight fill berbasis WebKit. Teks bisa melampaui lebar video portrait karena overlay memakai lebar stage, sementara stage memotong konten di tepinya. Jalur satuan timing frontend terlihat konsisten, tetapi pembaruan bergantung pada `timeupdate`, seluruh grup kata ditampilkan untuk rentang grup, dan handler `durationchange` mereset waktu tanpa guard media aktif; ketiganya layak diperiksa saat reproduksi visual.

### Belum diverifikasi

- Preset yang aktif pada screenshot dan nilai computed style aktual di WebView2.
- Apakah keluarga font Poppins/Anton/Bangers tersedia sebagai font sistem pada mesin screenshot.
- Apakah fill `background-clip: text` dan outline WebKit menghasilkan artefak yang sama pada versi WebView2 yang dipakai.
- Apakah `durationchange` dari media aktif/tidak aktif benar-benar terjadi selama kasus reproduksi.
- Perbandingan visual overlay CSS dengan file hasil burn ASS pada frame dan timestamp yang sama.
