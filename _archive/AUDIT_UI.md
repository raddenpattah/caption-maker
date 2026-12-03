# Audit UI Caption Maker

## Ruang lingkup dan batasan

Audit ini membaca struktur saat ini di `src/index.html` dan `src/css/app.css`. Ini adalah analisis statis; aplikasi tidak dijalankan dan tidak ada pengukuran computed style atau tangkapan layar. Tidak ada kode aplikasi yang diubah.

## 1. Struktur dasar dan grid layout

### Campuran Grid dan Flexbox

Layout menggunakan keduanya:

- `.app-shell` adalah Flexbox vertikal. Header, workspace, dialog, dan footer berada sebagai anak-anaknya.
- `main.workspace` adalah CSS Grid untuk membagi area editor menjadi kolom kiri dan panel pengaturan kanan.
- `.left-column` pada aturan dasar menggunakan Grid, tetapi aturan layout akhir di bagian bawah stylesheet menggantinya menjadi Flexbox vertikal.
- Komponen di dalam panel—termasuk `.preview-stage`, `.preview-controls`, dan footer—juga menggunakan Grid atau Flexbox sesuai kebutuhan.

### Jumlah dan proporsi kolom utama

Halaman editor memiliki **dua kolom utama**:

1. Kolom kiri `.left-column`, yang berisi panel sumber dan panel pratinjau.
2. Kolom kanan `.settings-panel`, yang berada di dalam `<aside>`.

Aturan awal `.workspace` menetapkan `grid-template-columns: minmax(0, 1fr) 330px`. Namun, aturan yang lebih spesifik dan muncul kemudian untuk `main.workspace` menetapkan `grid-template-columns: minmax(0, 1fr) 360px`; inilah aturan aktif. Jadi layout bukan rasio tetap seperti 70/30: kolom kanan lebarnya 360px, sedangkan kolom kiri mengambil sisa ruang yang tersedia. Aturan akhir juga mengganti jarak kolom menjadi `1rem`. Workspace dibatasi dengan `width: min(100%, 1600px)` dan memiliki padding.

## 2. Struktur panel pratinjau kiri

### Hierarki DOM dari atas ke bawah

```text
.app-shell
├── .app-header
├── main.workspace
│   ├── section.left-column
│   │   ├── section.panel.source-panel
│   │   │   ├── .section-heading
│   │   │   └── #drop-zone.drop-zone.compact
│   │   └── section.panel.preview-panel
│   │       ├── .section-heading
│   │       ├── #preview-stage.preview-stage
│   │       │   ├── #video-player.media-player
│   │       │   ├── #audio-player
│   │       │   ├── #preview-subtitle.subtitle-layer
│   │       │   └── .stage-watermark
│   │       └── .preview-controls
│   │           ├── #play-pause
│   │           ├── #current-time
│   │           ├── #seek-slider
│   │           ├── #total-time
│   │           └── #show-source-video
│   └── aside.panel.settings-panel
├── dialog#word-editor
└── footer.task-bar
```

`.preview-controls` berada **setelah** `.preview-stage` sebagai elemen saudara di dalam `.preview-panel`, bukan di dalam stage. Footer utama juga bukan anak dari `main.workspace`; ia adalah saudara main di dalam `.app-shell`.

### Class penting dan aturan ukuran video

- `.left-column`: aturan layout akhir menjadikannya Flexbox kolom dengan `height: 100%`, `min-height: 0`, dan `overflow: hidden`.
- `.preview-panel`: Flexbox kolom, `flex: 1 1 0`, `min-height: 0`, dan `overflow: hidden`. Header panel tidak menyusut.
- `.preview-stage`: aturan awal menetapkan `width: 100%`, `aspect-ratio: 16 / 9`, `overflow: hidden`, dan latar hitam. Aturan akhir membuatnya item Flex yang mengisi sisa tinggi panel (`flex: 1 1 0`, `min-height: 0`) dan menengahkan isi.
- `.media-player`: aturan awal menempatkan media secara absolut, berukuran `width: 100%; height: 100%` dan `object-fit: contain`. Aturan akhir yang lebih spesifik menetapkan `height: 100%`, `width: auto`, `max-width: 100%`, `max-height: 100%`, dan tetap `object-fit: contain`.
- `.preview-controls`: Flexbox horizontal dengan item yang disejajarkan di tengah; tidak diberi `position: fixed` atau `sticky`. Aturan akhir menyatakan `flex-shrink: 0`.

Dengan demikian, video memang dibatasi oleh stage, bukan langsung oleh tinggi viewport. Tinggi stage adalah sisa setelah panel sumber, judul panel pratinjau, padding, dan kontrol diperhitungkan.

## 3. Footer task bar

`<footer class="task-bar">` berada di bagian akhir `.app-shell`, sesudah `main.workspace` dan dialog editor dalam urutan HTML.

Aturan `.task-bar` menetapkan `position: fixed`, `left: 0`, `right: 0`, `bottom: 0`, dan `z-index: 2`. Jadi footer menempel pada bagian bawah viewport dan keluar dari aliran normal Flexbox; ia bukan baris yang mengambil ruang layout setelah main. Aturan berikutnya hanya menambahkan `flex-shrink: 0`; hal itu tidak membatalkan `position: fixed`.

Tinggi yang ditetapkan adalah `min-height: 78px`, dengan padding vertikal 12px dan border atas. Karena `box-sizing: border-box` berlaku global, tinggi minimum luar footer adalah 78px; tinggi aktual dapat bertambah bila isi memerlukannya. Karena posisinya fixed, ukuran footer **tidak otomatis mengurangi tinggi workspace**.

Workspace awal memiliki padding bawah 112px, tetapi aturan yang lebih spesifik `main.workspace` kemudian memakai shorthand `padding: 1rem`, sehingga padding bawah aktif menjadi 1rem, bukan 112px. Tidak ada lagi ruang bawah yang setara dengan tinggi footer.

## 4. Temuan dan root cause

### A. Tombol play tertutup footer

Rantai penyebab berdasarkan CSS saat ini:

1. `.app-shell` dibatasi setinggi viewport oleh aturan akhir `height: 100vh` dan `overflow: hidden`.
2. `main.workspace` memiliki `flex: 1`, sehingga mengisi ruang setelah header. Footer fixed tidak mengambil ruang dari perhitungan Flexbox ini.
3. Footer fixed berada di dasar viewport dengan `z-index: 2`, sehingga dilukis di atas konten normal yang berada pada area sama.
4. `.preview-controls` berada di bagian bawah `.preview-panel`, tetapi tidak memiliki offset/cadangan terhadap footer.
5. Workspace, kolom kiri, dan panel pratinjau memiliki `overflow: hidden`; saat kontrol tertutup atau area konten meluber, konten tidak bisa di-scroll untuk memunculkannya kembali.

Ini menjelaskan mengapa tombol play dan kontrol lain dapat masuk ke area yang ditutupi task bar. Penyebab utamanya adalah footer fixed yang tidak dicadangkan dalam layout, diperkuat oleh padding bawah workspace yang ditimpa menjadi `1rem` dan clipping melalui `overflow: hidden`.

### B. Video vertikal kecil dan black bar kiri-kanan

Stage pratinjau tetap memiliki rasio lanskap `16 / 9` dan latar hitam. Untuk media portrait, aturan akhir membatasi tinggi player hingga 100% tinggi stage dan membiarkan lebarnya mengikuti rasio media (`width: auto`). `object-fit: contain` juga mempertahankan rasio asli dan tidak melakukan crop.

Akibatnya, video portrait dapat menggunakan tinggi stage yang tersedia, tetapi lebarnya hanya sebesar lebar yang sesuai dengan rasio portrait. Sisa lebar stage lanskap tampak sebagai bar hitam di kiri dan kanan. Ini perilaku yang konsisten dengan `contain`, bukan bukti bahwa player sengaja dipotong; ruang kosong timbul dari perbedaan rasio stage dan video.

Jika video tampak kecil juga secara vertikal, tinggi stage yang tersedia dibatasi oleh tinggi jendela setelah header, panel sumber, judul pratinjau, kontrol, dan padding dihitung. Footer yang menutupi bagian bawah semakin mengurangi area pratinjau yang terlihat. Dengan kata lain, player dibatasi ke tinggi stage, sementara stage bukan setinggi viewport.

### C. Catatan tambahan dari struktur CSS

- `.workspace`, `.left-column`, `.preview-stage`, dan `.task-bar` memiliki aturan dasar serta override layout akhir di lokasi yang berbeda. Urutan dan spesifisitas override membuat nilai awal seperti kolom kanan 330px, gap 22px, dan padding bawah 112px bukan nilai yang berlaku pada aturan akhir.
- `body` memiliki `min-width: 960px`, sementara aturan responsif utama yang terlihat hanya mengubah drop zone pada lebar 900px. Pada jendela yang lebih sempit dari minimum itu, layout berpotensi terpotong karena `html` dan `body` juga memakai `overflow: hidden`. Ini temuan statis tambahan, bukan bagian dari dua gejala utama yang diminta.

## Kesimpulan

Temuan utama berasal dari dua keputusan layout yang berbeda: task bar fixed menimpa aliran konten dan tidak disediakan ruang setinggi footer; sementara preview mempertahankan stage 16:9 dan menampilkan media dengan `object-fit: contain`, sehingga video portrait menyisakan area hitam horizontal. Audit ini hanya melaporkan sebab berdasarkan HTML/CSS yang dibaca; belum dilakukan uji visual untuk mengukur dampak pada ukuran jendela atau video tertentu.

## Perbaikan UI berdasarkan audit

Catatan audit di atas menggambarkan kondisi sebelum perbaikan berikut diterapkan.

### Ringkasan perubahan

- Dihapus elemen `.eyebrow` berisi `01 / SUMBER` dan `02 / PRATINJAU`. Judul panel dan badge angka yang terpisah tetap dipertahankan.
- `main.workspace` kini memiliki `padding-bottom: calc(78px + 1rem)` untuk mencadangkan ruang footer minimum 78px beserta jarak 1rem, sehingga konten utama tidak mengisi area di balik footer fixed.
- Rasio tetap `16 / 9` di `.preview-stage` dihapus. Stage tetap menjadi flex item `flex: 1 1 0` dengan `min-height: 0` dalam panel pratinjau yang berlayout flex kolom, agar mengisi sisa tinggi panel.
- Video/audio dalam stage menggunakan `width: 100%`, `height: 100%`, dan `object-fit: contain`. Latar stage dan player disamakan ke `#1e1e24`, sehingga area letterbox tidak lagi berwarna hitam pekat.

### File yang berubah

- `src/index.html`
- `src/css/app.css`
- `AUDIT_UI.md` (laporan ini)

### Hal yang belum diuji

- Belum diuji secara visual di Tauri/WebView2 atau pada video portrait dan landscape nyata.
- `object-fit: contain` tetap mempertahankan rasio dan tidak melakukan crop; area letterbox masih ada, tetapi sekarang memakai latar abu-abu gelap.
- Padding bawah mencadangkan tinggi minimum footer 78px. Jika isi footer membungkus atau membuat tinggi aktualnya lebih besar, perlu verifikasi visual apakah jarak tersebut masih cukup.

### Langkah uji manual

1. Jalankan aplikasi pada jendela sekitar 1100x700, pilih video portrait, lalu pastikan stage memakai sisa ruang panel dan video tetap utuh tanpa distorsi.
2. Periksa area kiri/kanan video portrait: pastikan letterbox menyatu dengan latar abu-abu gelap, bukan hitam pekat.
3. Uji video landscape dan pastikan `contain` tidak memotong gambar.
4. Pastikan tombol play, slider, dan waktu tetap terlihat di atas footer ketika jendela berada pada tinggi 700px; ulangi ketika ukuran jendela diperkecil.
5. Pastikan label `01 / SUMBER` dan `02 / PRATINJAU` hilang sementara judul “Pilih media” dan “Pratinjau video” tetap tampil.

### Verifikasi

- `cargo fmt --all -- --check` — lulus.
- `cargo test --workspace --no-default-features` — lulus; 100 tes `caption-core` dan 30 tes `caption-tauri` lulus, 1 tes sidecar diabaikan.
- `cargo clippy --workspace --all-targets -- -D warnings` — gagal pada lint `clippy::redundant_closure_call` di `src-tauri/src/commands_tests.rs:149`, pada tes BurnManager yang sudah ada dan tidak terkait perubahan UI ini.
- Pemeriksaan visual di WebView2 belum dilakukan.
