# Resume Perbaikan Bug dan Gaya Caption

## Perbaikan bug dan preview

- Preview CSS diselaraskan dengan hasil ASS: lebar caption mengikuti margin, skala/font dan glow diperbaiki, bayangan keras disamakan dengan offset ASS, dan outline dicat di luar fill teks.
- Integrasi preview libass-wasm diperbaiki. Inisialisasi memakai track ASS kosong yang valid; font Poppins ExtraBold, Poppins, Anton, dan Bangers dipetakan ke file masing-masing.
- Canvas libass mengikuti area video yang terlihat, dibatasi DPR 2, dan di-resize saat stage/video berubah. Sinkronisasi waktu mencakup playback, seek, pause, dan playback rate.
- Jika worker/libass gagal, canvas dinonaktifkan dan preview CSS kembali tampil.
- Saat preset dipilih setelah transkripsi, ASS untuk preset tersebut kini dibuat ulang agar preview libass ikut diperbarui.

## Edit gaya caption

- `kata-tebal-putih` mendapat animasi pop. Aturannya di Rust dan preview CSS memakai skala awal 85%, overshoot 108%, durasi naik 90 ms, total 160 ms, dan batas minimum 40 ms.
- `kata-kotak-merah` juga mendapat animasi pop dan bayangan keras: `shadow: 6`, warna `#000000A0`.
- Padding kotak merah dipisah per sumbu: horizontal tetap 22, vertikal menjadi 8. Render ASS dan preview CSS menggunakan nilai yang sama; tinggi kotak hasil render berkurang 28 px pada frame 1080p.
- Nilai gaya preset lain tidak diubah dalam edit kotak merah. Detail tes dan contoh ASS/PNG tercatat di [REPORT_KOTAK_MERAH.md](./REPORT_KOTAK_MERAH.md).

## Commit yang sudah dibuat

| Commit | Isi |
|---|---|
| `27293d4` | Font, ukuran canvas, sinkronisasi waktu, dan fallback libass (Batch 6A) |
| `0062fb9` | Animasi pop untuk `kata-tebal-putih` |
| `b2e736c` | Pop dan bayangan untuk `kata-kotak-merah` |
| `9c2b4ae` | Padding vertikal kotak merah diperkecil dan preview preset disegarkan |

Cabang kerja tetap `poc/libass-wasm-preview`. Perubahan di atas sudah dikomit. Berkas audit/laporan dan utilitas yang tidak terlacak di working tree tidak dimasukkan ke commit tersebut.

## Validasi dan batas verifikasi

- Tes JavaScript terakhir: 43 lulus.
- `cargo fmt --all -- --check` dan `cargo clippy --workspace --all-targets -- -D warnings` lulus untuk perubahan padding.
- Tes ASS khusus padding vertikal lulus sebelum refactor kecil untuk memenuhi Clippy.
- Tes workspace penuh sebelumnya lulus; run penuh setelah refactor padding tidak selesai karena proses `cargo tauri dev` lain memakai build lock.
- Render CLI/FFmpeg memastikan padding vertikal berbeda dari padding penuh. Aplikasi desktop belum diperiksa ulang secara visual setelah perubahan terakhir.

## Langkah berikutnya

1. Restart/reload aplikasi agar perubahan Rust dan JavaScript terbaru termuat.
2. Pilih media dan jalankan **Buat Subtitle**; galeri preset aktif setelah kata terdeteksi.
3. Pilih `Kata Kotak Merah`, lalu cek jarak atas/bawah dan animasi saat playback serta setelah ekspor.
4. Jika jarak kotak belum sesuai selera, sesuaikan `padding_vertical` pada preset merah saja; padding kiri/kanan saat ini tetap 22.
