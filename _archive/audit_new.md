# Audit Caption Maker

Tanggal audit: 28 November 2026  
Cabang saat audit: `poc/libass-wasm-preview`  
Commit: `b6ab5e2 Add libass WASM preview proof of concept`

## Ringkasan eksekutif

Caption Maker adalah aplikasi desktop Windows berbasis Tauri 2 dengan engine
Rust dan frontend HTML/CSS/JavaScript ES modules. Project sudah melewati tahap
awal core CLI dan sekarang memiliki lapisan desktop, 12 preset subtitle, impor
model Whisper, editor teks kata, ekspor subtitle, burn-in video, serta preview
video/subtitle.

Proyek belum sepenuhnya matang untuk rilis. Fungsi inti sudah cukup luas dan
tes otomatis sebagian besar hijau, tetapi verifikasi integrasi visual, ujicoba
aplikasi desktop end-to-end, model Whisper nyata, dan FFmpeg sidecar bundel
masih perlu dilakukan. Dokumentasi utama (`README.md`) juga masih mengandung
pernyataan lama yang menyebut UI dan packaging belum ada.

## Status repository

- Workspace Git adalah cabang monorepo Rust:
  - `caption-core/` sebagai engine dan CLI.
  - `src-tauri/` sebagai aplikasi desktop dan perantara Tauri.
  - `src/` sebagai frontend statis.
- Branch aktif tidak sama dengan `main`.
- `main` berada di commit `f3b9c91 feat(caption): sync preview position and ASS rendering`.
- Ada 16 berkas atau direktori kerja yang belum dilacak, termasuk berkas audit
  lama, utilitas `fix_api`, dan output/report sementara. Audit baru tidak
  mengubah atau menghapus berkas tersebut.
- Direktori build `target/`, output, model `.bin`, dan binary FFmpeg diabaikan
  oleh Git.

## Arsitektur

### 1. `caption-core`

Crate inti bertanggung jawab atas:

- Dekoding audio WAV 16 kHz mono.
- Transkripsi Whisper berbasis `whisper-rs`.
- Penggabungan token menjadi kata dan perbaikan timing.
- Pengelompokan kata: 1, 2, 3 kata, atau kalimat.
- Rendering ASS.
- 12 preset gaya subtitle.
- Ekspor SRT, VTT, TXT, dan JSON.
- Pemeriksaan video melalui ffprobe.
- Burn-in ASS ke MP4 melalui FFmpeg.
- Rendering satu frame PNG untuk preview/pengujian preset.

Modul penting:

- `src/model.rs`: model kata, grup, opsi ASS, dan resolusi kata per baris.
- `src/merge.rs`: penggabungan token Whisper menjadi kata.
- `src/group.rs`: pengelompokan kata.
- `src/whisper.rs`: wrapper transkripsi dan pembatalan atomik.
- `src/preset.rs`: pemuatan dan validasi preset bawaan.
- `src/preset_render.rs`: rendering ASS berdasarkan preset.
- `src/video.rs`: deteksi video, argument FFmpeg, HDR, kualitas, dan progress.
- `src/exporter.rs`: konversi ke SRT, VTT, TXT, dan JSON.

### 2. `src-tauri`

Aplikasi Tauri 2 mendaftarkan command untuk:

- Daftar model dan direktori penyimpanan model.
- Impor serta validasi file model Whisper.
- Pemilihan file media.
- Daftar preset.
- Rendering dan ekspor subtitle.
- Transkripsi dengan progress dan pembatalan.
- Burn-in video dengan progress dan pembatalan.

Backend memiliki manajer operation terpisah untuk transkripsi dan burn-in agar
proses paralel yang bertabrakan ditolak. Salinan model dilakukan secara atomic
dan berkas sementara `.part` dibersihkan. Output MP4 dan format file divalidasi
sebelum ditulis.

Capability Tauri saat ini mengizinkan dialog open/save serta akses read/stat
filesystem yang diperlukan. CSP dinonaktifkan (`"csp": null`) pada konfigurasi
desktop.

### 3. Frontend

Frontend tidak memakai framework atau bundler; aset HTML/CSS/JavaScript dimuat
langsung sebagai module. Fungsi utama meliputi:

- Pemilihan/drag-and-drop media.
- Pemutaran video atau audio.
- Seek, frame stepping, dan status durasi.
- Pemilihan model Whisper.
- Impor model lokal.
- Galeri 12 preset.
- Pengaturan 1/2/3 kata atau kalimat.
- Editor teks kata: edit, gabung, hapus, sisip, dan reset.
- Preview subtitle berbasis CSS.
- Pembuatan subtitle dan pembatalan proses.
- Ekspor ASS/SRT/VTT/TXT/JSON.
- Burn-in MP4 dan preview hasil burn-in.

Saat dijalankan di browser tanpa Tauri, API memakai data dan proses mock. Ini
memungkinkan pengembangan/pratinjau UI, tetapi bukan pengganti integrasi
desktop.

## Fitur yang sudah tersedia

- CLI transcription dan subtitle generation.
- Ekstraksi audio media dengan FFmpeg.
- Integrasi Whisper word-level.
- Penggabungan dan koreksi timing token.
- 12 preset bawaan dalam kategori kata per kata, baris bergaya, dan penekanan
  kata.
- ASS highlight karaoke, glow, box, underline, fill, dan scale emphasis.
- Ekspor ASS, SRT, VTT, TXT, dan JSON.
- Ekspor MP4 dengan subtitle permanen.
- Pilihan kualitas cepat atau bagus.
- Deteksi posisi rotasi video, rasio, audio, dan indikasi HDR.
- Impor model Whisper dengan validasi nama, ekstensi, ukuran, dan magic bytes.
- Editor transkrip kata.
- Pembatalan transkripsi dan burn-in.
- Bundling FFmpeg/ffprobe sebagai external binary pada target Windows.
- Workflow build MSI/NSIS dan GitHub Release untuk tag `v*`.
- Proof of concept renderer ASS berbasis libass-wasm di branch saat ini.

## Verifikasi dan hasil tes

### Rust

Berikut hasil yang berhasil dijalankan pada lingkungan audit:

- `cargo test --workspace --no-default-features`: lulus. Tes Tauri lulus dengan
  36 test lulus dan 1 test integrasi FFmpeg sidecar diabaikan.
- `cargo test -p caption-core`: lulus dengan feature Whisper.
- Tes caption-core mencakup ASS, preset, grouping, merging, exporter, video,
  audio, dan CLI smoke test.
- Tidak ada test Rust yang gagal pada rerun lokal ini.
- Test burn-in bundel FFmpeg nyata berstatus `ignored` karena binary sidecar
  belum tersedia atau belum dijalankan pada lingkungan audit.

### Frontend

- `node --test src/tests/*.test.mjs`: 37 test lulus, 0 gagal.
- Test memuat coverage untuk posisi preview, grouping, metrik preset, editing
  kata, split/merge teks, dan penanganan waktu.

### CI/build

- Workflow CI menguji caption-core dengan dan tanpa feature Whisper di Windows.
- Workflow build Windows mengunduh FFmpeg tetap, memverifikasi dua SHA256,
  membangun Tauri dengan feature Whisper, lalu menghasilkan MSI dan NSIS.
- Build workflow membuat release hanya ketika push berupa tag `v*`.
- Belum ada bukti test desktop atau test visual yang otomatis dijalankan.

## Temuan audit

### P1 - Dokumentasi tidak sinkron

`README.md` menyebut bahwa Tauri/UI/packaging belum ada, walaupun implementasi
UI desktop dan workflow packaging sudah tersedia. `src/README.md` juga
menjelaskan backend sebagai mock tanpa mencerminkan command Tauri yang telah
dihubungkan.

Dampak: developer dan pengguna dapat menjalankan langkah atau roadmap yang
tidak lagi sesuai dengan state repository.

### P1 - Verifikasi visual dan integrasi belum lengkap

Walau renderer dan preset memiliki tes string/struktur, tidak ada bukti ujicoba
desktop end-to-end maupun visual renderer ASS di VLC/Aegisub. Test burn-in
dengan sidecar FFmpeg nyata juga diabaikan secara default.

Dampak: timing, outline, glow, rotasi, posisi, dan warna bisa berbeda dengan
hasil ekspektasi meskipun tes unit lulus.

### P2 - Worktree memiliki banyak artefak audit dan utilitas tidak terlacak

Ada report, audit, backup, `fix_api.js`, dan `fix_api.py` yang tidak dilacak.
Status ini dapat membingungkan pelacakan perubahan dan berisiko memasukkan
artefak tidak relevan ke commit berikutnya.

### P2 - Header README dan roadmap perlu revisi

README masih menyatakan fase 0-1 sebagai implementasi saat ini dan menganggap
burn-in/preset sebagai pending verifikasi. Implementasi sesungguhnya mencakup
lapisan Tauri dan fitur UI yang jauh lebih luas.

### P2 - Browser preview adalah simulasi

Pratinjau memakai CSS dan tidak melakukan rendering ASS secara native. POC
libass-wasm berada sebagai proof of concept terpisah, bukan renderer utama
yang sepenuhnya terintegrasi.

### P2 - Proteksi HDR terbatas

Audio/video dapat diprobe dan HDR dikenali, tetapi tone mapping belum
diimplementasikan. Burn-in pada sumber HDR dapat menghasilkan warna yang tidak
dikoreksi.

### P2 - Model dan sidecar tidak tersedia di repo

Model Whisper serta binary FFmpeg/ffprobe tidak dilacak Git. Build release
mengunduh/menyalin binary pada CI, tetapi instalasi/lokal build tetap
membutuhkan setup manual.

### P3 - Fitur UI yang masih ditandai belum tersedia

Buka/simpan proyek dan preferensi masih berupa tombol disabled. Ini sesuai
dengan roadmap, bukan bug, tetapi perlu diberi status eksplisit dalam dokumentasi
pengguna.

### P3 - Ketergantungan FFmpeg berlisensi GPL

Build FFmpeg yang dipin dari gyan.dev dibutuhkan untuk libx264/libass. Karena
tetap didistribusikan bersama aplikasi, dokumentasi distribusi dan kepatuhan
lisensi harus diperjelas.

## Daftar fitur berdasarkan status

| Area | Status |
|---|---|
| Caption core Rust | Implementasi ada; tes unit luas |
| CLI Whisper | Implementasi ada |
| Tauri desktop shell | Implementasi ada |
| 12 preset | Implementasi dan tes ada |
| Preview CSS | Implementasi ada; bersifat simulasi |
| Preview ASS libass-wasm | POC tersedia |
| Editor teks kata | Implementasi ada |
| Ekspor ASS/SRT/VTT/TXT/JSON | Implementasi ada |
| Burn-in MP4 | Implementasi ada; verifikasi bundel diperlukan |
| Impor model | Implementasi dan tes ada |
| Pembatalan proses | Implementasi ada |
| Packaging MSI/NSIS | Workflow tersedia; rilis lokal perlu diuji |
| CI core Windows | Tersedia |
| CI/build visual end-to-end | Belum tersedia |
| Simpan/buka proyek | Belum tersedia |
| Preferensi aplikasi | Belum tersedia |
| Batch processing | Belum tersedia |
| GPU acceleration | Belum tersedia |
| SRT/VTT/TXT/JSON | Sudah ada untuk ekspor |
| Editor timeline penuh | Belum tersedia |

## Risiko teknis

- Transkripsi Whisper dapat salah pada istilah serapan atau nama merek.
- Timing kata mengandalkan penggabungan dan repair heuristik, bukan forced
  alignment.
- Model medium berukuran besar dan berat pada CPU tanpa GPU.
- FFmpeg, ffprobe, dan model perlu tersedia dengan versi/path yang konsisten.
- Font tersimpan sebagai aset OFL; fallback runtime memakai Arial.
- Preview CSS dapat berbeda dari renderer ASS.
- HDR belum memiliki tone mapping.
- CSP dinonaktifkan sehingga hardening keamanan desktop perlu ditinjau kembali.
- Asset protocol Tauri memiliki scope lokal luas (`**`).

## Rekomendasi langkah berikutnya

1. Perbarui `README.md` dan `src/README.md` agar mencerminkan state implementasi
   saat ini.
2. Jalankan aplikasi Tauri dan transkripsi nyata memakai satu model Whisper yang
   valid.
3. Jalankan burn-in dengan binary FFmpeg bundel dan sahkan hasil MP4.
4. Bandingkan preset secara visual di VLC/Aegisub dan preview libass-wasm.
5. Tambahkan screenshot atau golden frame untuk regression visual.
6. Putuskan apakah POC libass-wasm akan dipromosikan menjadi renderer preview
   utama atau hanya tetap sebagai alat audit.
7. Bersihkan atau pisahkan berkas audit/report lama dari worktree aktif.
8. Tambahkan smoke test desktop dan packaging untuk MSI/NSIS.
9. Tambahkan dokumentasi lisensi FFmpeg, Whisper, font, dan third-party assets.
10. Implementasi tone mapping HDR atau tandai dengan jelas sebagai limitation.

## Kesimpulan

Caption Maker saat ini adalah project yang sudah memiliki engine, desktop shell,
editor, preset, ekspor, dan burn-in yang substantif. Test Rust dan frontend
lulus tanpa kegagalan yang terdeteksi pada rerun audit. Pekerjaan terbesar
selanjutnya bukan lagi membangun core dasar, melainkan sinkronisasi dokumentasi,
verifikasi visual/end-to-end, packaging lokal, dan persiapan rilis.
