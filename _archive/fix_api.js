const fs = require("fs");
const path = "src/js/api.js";
let src = fs.readFileSync(path, "utf8");

const oldImport = `// ---------- importModel ----------
export async function importModel() {
  if (isTauri()) {
    // Buka dialog file via HTML (bisa diganti plugin-dialog nanti)
    const file = await chooseFile(".bin");
    // Tauri 2: File object punya path via file.path (butuh plugin-fs). Fallback nama.
    return invoke("import_model", { path });
  }
  // MOCK (browser)
  return chooseFile(".bin");
}`;

const newImport = `// ---------- importModel ----------
export async function importModel() {
  if (isTauri() && window.__TAURI__?.dialog) {
    const selected = await window.__TAURI__.dialog.open({
      multiple: false,
      filters: [{ name: "Whisper Model", extensions: ["bin"] }],
    });
    if (!selected) return null;
    return invoke("import_model", { path: selected });
  }
  // MOCK (browser)
  return chooseFile(".bin");
}`;

if (!src.includes(oldImport)) {
  console.error("GAGAL: anchor importModel tidak ditemukan");
  process.exit(1);
}
src = src.replace(oldImport, newImport);

const oldPick = `// ---------- pickInputFile ----------
export async function pickInputFile() {
  if (isTauri()) {
    if (isTauri() && window.__TAURI__.dialog) {
      const selected = await window.__TAURI__.dialog.open({
        multiple: false,
        filters: [{ name: "Media", extensions: ["mp4", "mkv", "mov", "mp3", "wav", "m4a"] }]
      });
      if (!selected) return null;
      return invoke("pick_input_file", { path: selected });
    }
  }
  // MOCK (browser)
  return chooseFile(".mp4,.mkv,.mov,.mp3,.wav,.m4a");
}`;

const newPick = `// ---------- pickInputFile ----------
export async function pickInputFile() {
  if (isTauri() && window.__TAURI__?.dialog) {
    const selected = await window.__TAURI__.dialog.open({
      multiple: false,
      filters: [{ name: "Media", extensions: ["mp4", "mkv", "mov", "mp3", "wav", "m4a"] }],
    });
    if (!selected) return null;
    return invoke("pick_input_file", { path: selected });
  }
  // MOCK (browser)
  return chooseFile(".mp4,.mkv,.mov,.mp3,.wav,.m4a");
}`;

if (!src.includes(oldPick)) {
  console.error("GAGAL: anchor pickInputFile tidak ditemukan");
  process.exit(1);
}
src = src.replace(oldPick, newPick);

fs.writeFileSync(path, src, "utf8");
console.log("OK: importModel + pickInputFile diperbaiki");
