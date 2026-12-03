import re, pathlib

p = pathlib.Path("src/js/api.js")
src = p.read_text(encoding="utf-8")

# ---------- Perbaiki importModel ----------
old_import = """// ---------- importModel ----------
export async function importModel() {
  if (isTauri()) {
    // Buka dialog file via HTML (bisa diganti plugin-dialog nanti)
    const file = await chooseFile(".bin");
    // Tauri 2: File object punya path via file.path (butuh plugin-fs). Fallback nama.
    return invoke("import_model", { path });
  }
  // MOCK (browser)
  return chooseFile(".bin");
}"""

new_import = """// ---------- importModel ----------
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
}"""

if old_import not in src:
    print("GAGAL: anchor importModel tidak ditemukan")
    raise SystemExit(1)
src = src.replace(old_import, new_import, 1)

# ---------- Perbaiki pickInputFile ----------
old_pick = """// ---------- pickInputFile ----------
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
}"""

new_pick = """// ---------- pickInputFile ----------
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
}"""

if old_pick not in src:
    print("GAGAL: anchor pickInputFile tidak ditemukan")
    raise SystemExit(1)
src = src.replace(old_pick, new_pick, 1)

p.write_text(src, encoding="utf-8")
print("OK: importModel + pickInputFile diperbaiki")
