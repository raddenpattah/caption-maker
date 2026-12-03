# REPORT_BATCH3

## 1. Salin font dan lisensi

### File dan baris

File binary tidak memiliki nomor baris. Sumber berada di `caption-core/assets/fonts/`; file yang disalin berada di `src/assets/fonts/`:

- `Poppins-Bold.ttf`
- `Poppins-ExtraBold.ttf`
- `Anton-Regular.ttf`
- `Bangers-Regular.ttf`
- `Poppins-OFL.txt`
- `Anton-OFL.txt`
- `Bangers-OFL.txt`
- `OFL.txt`

Direktori sumber tidak memiliki satu file bernama `OFL.txt`; terdapat tiga lisensi keluarga font. Ketiganya disalin tanpa perubahan. `OFL.txt` dibuat sebagai bundel berisi ketiga teks lisensi lengkap dengan penanda nama sumber.

### Daftar salinan dan SHA256 mentah

```text
Poppins-Bold.ttf      155996 983676516167748B74DE6F4771FB384C664FD913ACB8B471122ECACF5DA5EA6C
Poppins-ExtraBold.ttf 154836 F2AB17C1A63A0ECC12C2461848FC8A469395E3CD2D641803E889C643D9F958E1
Anton-Regular.ttf     170812 A4BA3A92350EBB031DA0CB47630AC49EB265082CA1BC0450442F4A83AB947CAB
Bangers-Regular.ttf    93148 4160A7311DE9342674CCE9160CDE9FCBB30F48190397D86FF1B70B455AF65824
Poppins-OFL.txt         4385 6BE04893D770899A015649C7AA3B582F871B272F8747A92B78B17C3E5C8B2573
Anton-OFL.txt           4391 EEE1D24FF8F553EB732237C7DD9B945A78313ED49AD6DE02872A47277741B44A
Bangers-OFL.txt         4388 C36AD22AE5DAF9BB19FA6DECB3D9EC51CB9DC5B89C04C630AEBE34EF26FB962E
OFL.txt                13256 6833DB98EDB1004386DA90AC967BDFE6DF632A413AC2446BCAFA380AD882A85C
```

```text
caption-core/assets/fonts/Poppins-Bold.ttf -> src/assets/fonts/Poppins-Bold.ttf
caption-core/assets/fonts/Poppins-ExtraBold.ttf -> src/assets/fonts/Poppins-ExtraBold.ttf
caption-core/assets/fonts/Anton-Regular.ttf -> src/assets/fonts/Anton-Regular.ttf
caption-core/assets/fonts/Bangers-Regular.ttf -> src/assets/fonts/Bangers-Regular.ttf
caption-core/assets/fonts/Poppins-OFL.txt -> src/assets/fonts/Poppins-OFL.txt
caption-core/assets/fonts/Anton-OFL.txt -> src/assets/fonts/Anton-OFL.txt
caption-core/assets/fonts/Bangers-OFL.txt -> src/assets/fonts/Bangers-OFL.txt
```

File binary disalin identik; tidak ada diff teks untuk konten binary.

## 2. Deklarasi `@font-face`

### File dan baris yang diubah

- `src/css/app.css:1–31` — empat deklarasi ditambahkan sebelum `:root`.

### Diff mentah

```diff
diff --git a/src/css/app.css b/src/css/app.css
@@
+@font-face {
+  font-family: "Poppins ExtraBold";
+  src: url("../assets/fonts/Poppins-ExtraBold.ttf") format("truetype");
+  font-weight: 400;
+  font-style: normal;
+  font-display: block;
+}
+
+@font-face {
+  font-family: "Poppins";
+  src: url("../assets/fonts/Poppins-Bold.ttf") format("truetype");
+  font-weight: 700;
+  font-style: normal;
+  font-display: block;
+}
+
+@font-face {
+  font-family: "Anton";
+  src: url("../assets/fonts/Anton-Regular.ttf") format("truetype");
+  font-weight: 400;
+  font-style: normal;
+  font-display: block;
+}
+
+@font-face {
+  font-family: "Bangers";
+  src: url("../assets/fonts/Bangers-Regular.ttf") format("truetype");
+  font-weight: 400;
+  font-style: normal;
+  font-display: block;
+}
+
 :root {
```

## 3. CSP Tauri

### File dan baris

- `src-tauri/tauri.conf.json:20–26` diperiksa dan tidak diubah. Nilai `"csp": null`; tidak ada directive CSP yang memblokir font dari asal aplikasi.

### Bagian `security`/CSP apa adanya

```json
    "security": {
      "csp": null,
      "assetProtocol": {
        "enable": true,
        "scope": ["**"]
      }
    },
```

```diff
# Tidak ada diff; konfigurasi CSP tidak diubah.
```

## 4. Memuat font sebelum render pertama dan saat preset berubah

### File dan baris yang diubah

- `src/js/preview.js:1–43` — menghapus pemeriksaan ukuran teks lewat canvas; menambahkan pemuatan font dan pemeriksaan `document.fonts`.
- `src/js/main.js:13` — import `loadPreviewFont`.
- `src/js/main.js:54–56` — state untuk key font yang sudah siap dan pemuatan yang sedang berjalan.
- `src/js/main.js:199–252` — menunda render pertama untuk preset sampai pemuatan selesai, lalu render ulang; kegagalan dicatat dan preview dirender dengan fallback.
- `src/tests/preview.test.mjs:4,79–117` — tes loader dan pemeriksaan empat family.

### Implementasi `fontAvailability` sebelum dihapus, apa adanya

```javascript
const fontAvailability = new Map();

function isFontAvailable(family) {
  if (fontAvailability.has(family)) return fontAvailability.get(family);

  const context = document.createElement("canvas").getContext("2d");
  if (!context) {
    fontAvailability.set(family, false);
    return false;
  }

  const samples = ["mmmmmmmmmmlli", "WWWWWWWWWW", "0123456789"];
  const measure = (fontStack, sample) => {
    context.font = `72px ${fontStack}`;
    return context.measureText(sample).width;
  };
  const available = samples.some((sample) => {
    const fallbackWidth = measure("monospace", sample);
    const familyWidth = measure(`"${family}", monospace`, sample);
    return Math.abs(familyWidth - fallbackWidth) > 0.1;
  });
  fontAvailability.set(family, available);
  return available;
}
```

Fungsi itu membandingkan lebar tiga contoh teks di canvas dengan `monospace`, lalu menyimpan boolean. Pada file sebelum perubahan, fungsi tersebut tidak memiliki pemanggil. Fungsi itu tidak menunggu font face dimuat; tidak diperlukan untuk alur ini dan diganti dengan `document.fonts.load()`/`document.fonts.check()`.

### Loader di `src/js/preview.js` saat ini, apa adanya

```javascript
const previewFontFamilies = ["Poppins ExtraBold", "Poppins", "Anton", "Bangers"];
const pendingFontLoads = new Map();
let fontChecksPromise = null;
let fontChecksLogged = false;

function loadFontDescriptor(descriptor) {
  const pending = pendingFontLoads.get(descriptor);
  if (pending) return pending;

  const loading = Promise.resolve()
    .then(() => document.fonts.load(descriptor))
    .finally(() => pendingFontLoads.delete(descriptor));
  pendingFontLoads.set(descriptor, loading);
  return loading;
}

export function loadPreviewFont(preset) {
  const family = preset?.font?.family;
  const size = Number(preset?.font?.size);
  if (!family || !Number.isFinite(size) || size <= 0) return Promise.resolve();

  return loadFontDescriptor(`${size}px "${family}"`).then(() => {
    if (fontChecksLogged) return;
    if (!fontChecksPromise) {
      const descriptors = previewFontFamilies
        .filter((name) => name !== family)
        .map((name) => `${size}px "${name}"`);
      fontChecksPromise = Promise.all(descriptors.map(loadFontDescriptor))
        .then(() => {
          const availability = Object.fromEntries(
            previewFontFamilies.map((name) => [
              name,
              document.fonts.check(`${size}px "${name}"`),
            ]),
          );
          console.log("Preview font checks", availability);
          fontChecksLogged = true;
        })
        .catch((error) => {
          fontChecksPromise = null;
          throw error;
        });
    }
    return fontChecksPromise;
  });
}
```

### Diff mentah loader dan pemanggil render

```diff
diff --git a/src/js/preview.js b/src/js/preview.js
@@
-const fontAvailability = new Map();
-
-function isFontAvailable(family) {
-  if (fontAvailability.has(family)) return fontAvailability.get(family);
-
-  const context = document.createElement("canvas").getContext("2d");
-  if (!context) {
-    fontAvailability.set(family, false);
-    return false;
-  }
-
-  const samples = ["mmmmmmmmmmlli", "WWWWWWWWWW", "0123456789"];
-  const measure = (fontStack, sample) => {
-    context.font = `72px ${fontStack}`;
-    return context.measureText(sample).width;
-  };
-  const available = samples.some((sample) => {
-    const fallbackWidth = measure("monospace", sample);
-    const familyWidth = measure(`"${family}", monospace`, sample);
-    return Math.abs(familyWidth - fallbackWidth) > 0.1;
-  });
-  fontAvailability.set(family, available);
-  return available;
-}
+const previewFontFamilies = ["Poppins ExtraBold", "Poppins", "Anton", "Bangers"];
+const pendingFontLoads = new Map();
+let fontChecksPromise = null;
+let fontChecksLogged = false;
+
+function loadFontDescriptor(descriptor) {
+  const pending = pendingFontLoads.get(descriptor);
+  if (pending) return pending;
+  const loading = Promise.resolve()
+    .then(() => document.fonts.load(descriptor))
+    .finally(() => pendingFontLoads.delete(descriptor));
+  pendingFontLoads.set(descriptor, loading);
+  return loading;
+}
+
+export function loadPreviewFont(preset) {
+  const family = preset?.font?.family;
+  const size = Number(preset?.font?.size);
+  if (!family || !Number.isFinite(size) || size <= 0) return Promise.resolve();
+  return loadFontDescriptor(`${size}px "${family}"`).then(() => {
+    if (fontChecksLogged) return;
+    if (!fontChecksPromise) {
+      const descriptors = previewFontFamilies
+        .filter((name) => name !== family)
+        .map((name) => `${size}px "${name}"`);
+      fontChecksPromise = Promise.all(descriptors.map(loadFontDescriptor))
+        .then(() => {
+          const availability = Object.fromEntries(
+            previewFontFamilies.map((name) => [
+              name,
+              document.fonts.check(`${size}px "${name}"`),
+            ]),
+          );
+          console.log("Preview font checks", availability);
+          fontChecksLogged = true;
+        })
+        .catch((error) => {
+          fontChecksPromise = null;
+          throw error;
+        });
+    }
+    return fontChecksPromise;
+  });
+}
diff --git a/src/js/main.js b/src/js/main.js
@@
-import { renderPreview } from "./preview.js";
+import { loadPreviewFont, renderPreview } from "./preview.js";
@@
+let loadedPreviewFontKey = null;
+let pendingPreviewFontKey = null;
+let pendingPreviewFont = null;
@@ function renderPreviewText() {
   const { words, currentMs, settings } = state.get();
+  const preset = selectedPreset();
+  const font = preset?.font;
+  const fontKey = font ? `${preset.id}:${font.size}px "${font.family}"` : null;
+  if (fontKey && loadedPreviewFontKey !== fontKey) {
+    if (pendingPreviewFontKey !== fontKey) {
+      const fontLoad = loadPreviewFont(preset);
+      pendingPreviewFontKey = fontKey;
+      pendingPreviewFont = fontLoad;
+      fontLoad.then(
+        () => {
+          if (pendingPreviewFont !== fontLoad || pendingPreviewFontKey !== fontKey) return;
+          pendingPreviewFont = null;
+          pendingPreviewFontKey = null;
+          loadedPreviewFontKey = fontKey;
+          if (!burnedPreviewActive && selectedPreset()?.id === preset.id) {
+            renderPreviewText();
+          }
+        },
+        (error) => {
+          console.error("Gagal memuat font pratinjau:", error);
+          if (pendingPreviewFont !== fontLoad || pendingPreviewFontKey !== fontKey) return;
+          pendingPreviewFont = null;
+          pendingPreviewFontKey = null;
+          loadedPreviewFontKey = fontKey;
+          if (!burnedPreviewActive && selectedPreset()?.id === preset.id) {
+            renderPreviewText();
+          }
+        },
+      );
+    }
+    return;
+  }
@@
-    preset: selectedPreset(),
+    preset,
```

## 5. Padding dan radius kotak preview

### File dan baris yang diubah

- `src/js/preview.js:210–211` — padding semua sisi menjadi `(preset.box.padding ?? 0) * scale`; `borderRadius` menjadi nol.

### Diff mentah

```diff
diff --git a/src/js/preview.js b/src/js/preview.js
@@
   if (hasBox) {
     content.style.backgroundColor = preset.box.color;
-    content.style.padding = `${Math.max(4, (preset.box.padding ?? 0) * scale)}px ${Math.max(8, (preset.box.padding ?? 0) * 1.5 * scale)}px`;
-    content.style.borderRadius = "4px";
+    content.style.padding = `${(preset.box.padding ?? 0) * scale}px`;
+    content.style.borderRadius = "0";
   }
```

## 6. Log pemeriksaan font sementara

### File dan baris yang diubah

- `src/js/preview.js:17–44` — setelah family preset dimuat, loader juga memuat descriptor tiga family lainnya, menjalankan `document.fonts.check()` untuk keempat family, lalu mencetak hasil.
- Log ini sementara dan belum dikomit.

### Kode log apa adanya

```javascript
const descriptors = previewFontFamilies
  .filter((name) => name !== family)
  .map((name) => `${size}px "${name}"`);
fontChecksPromise = Promise.all(descriptors.map(loadFontDescriptor))
  .then(() => {
    const availability = Object.fromEntries(
      previewFontFamilies.map((name) => [
        name,
        document.fonts.check(`${size}px "${name}"`),
      ]),
    );
    console.log("Preview font checks", availability);
    fontChecksLogged = true;
  })
```

## 7. Output mentah validasi

### `node --test src/tests/preview.test.mjs`

Node tidak tersedia di PATH sistem. Node v22.14.0 sementara diunduh dari distribusi resmi, checksum SHA256 diverifikasi terhadap `SHASUMS256.txt`, tes dijalankan, lalu runtime sementara dihapus.

```text
TAP version 13
# Subtest: mengelompokkan satu kata per baris
ok 1 - mengelompokkan satu kata per baris
  ---
  duration_ms: 4.4159
  ...
# Subtest: mengelompokkan dua kata per baris
ok 2 - mengelompokkan dua kata per baris
  ---
  duration_ms: 0.2344
  ...
# Subtest: mengelompokkan tiga kata per baris
ok 3 - mengelompokkan tiga kata per baris
  ---
  duration_ms: 0.3599
  ...
# Subtest: mengembalikan array kosong untuk masukan kosong
ok 4 - mengembalikan array kosong untuk masukan kosong
  ---
  duration_ms: 0.1536
  ...
# Subtest: mempertahankan urutan kata dan tidak mengubah masukan
ok 5 - mempertahankan urutan kata dan tidak mengubah masukan
  ---
  duration_ms: 0.4305
  ...
# Subtest: menolak jumlah kata per baris di luar 1 sampai 3
ok 6 - menolak jumlah kata per baris di luar 1 sampai 3
  ---
  duration_ms: 0.9361
  ...
# Subtest: menghitung rect video portrait di stage landscape
ok 7 - menghitung rect video portrait di stage landscape
  ---
  duration_ms: 0.3558
  ...
# Subtest: menghitung rect video landscape
ok 8 - menghitung rect video landscape
  ---
  duration_ms: 0.1616
  ...
# Subtest: memakai ukuran referensi portrait jika videoWidth nol
ok 9 - memakai ukuran referensi portrait jika videoWidth nol
  ---
  duration_ms: 0.4342
  ...
# Subtest: memuat preset font dan memeriksa semua family sebelum menyelesaikan
ok 10 - memuat preset font dan memeriksa semua family sebelum menyelesaikan
  ---
  duration_ms: 1.1674
  ...
1..10
# tests 10
# suites 0
# pass 10
# fail 0
# cancelled 0
# skipped 0
# todo 0
# duration_ms 447.2644
```

### `cargo fmt --all -- --check`

```text
```

Proses selesai dengan exit code `0`; stdout dan stderr kosong.

## Tidak bisa dijalankan / tidak diverifikasi

- Node tidak tersedia di PATH sistem. Tes dijalankan dengan Node v22.14.0 sementara; checksum SHA256 diverifikasi dan runtime sementara dihapus.
- `src-tauri/tauri.conf.json` memiliki `"csp": null`; tidak ada konfigurasi CSP yang memblokir font, sehingga file tersebut tidak diubah.
- Tes Node memakai mock `document.fonts`; font belum diverifikasi melalui render visual aktual di WebView2/Tauri.
- Tidak ada tes visual kotak caption setelah padding dan radius diubah.
- `caption-core/assets/fonts/` tidak memiliki file bernama `OFL.txt`; ketiga file lisensi keluarga font disalin tanpa perubahan dan isi lengkapnya dibundel ke `src/assets/fonts/OFL.txt`.
- Tidak ada commit yang dibuat.
