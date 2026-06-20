import os
import shutil
from pathlib import Path

# ─── CONFIGURATION ────────────────────────────────────────────────────────────
# Set this to the folder you want to organize (or leave as None to be prompted)
TARGET_FOLDER = None

# Category → file extensions mapping (add your own if needed)
CATEGORIES = {
    "Images":     [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".tiff", ".tif", ".heic", ".svg", ".raw", ".cr2", ".nef"],
    "Videos":     [".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm", ".m4v", ".mpeg", ".mpg", ".3gp"],
    "Audio":      [".mp3", ".wav", ".aac", ".flac", ".ogg", ".wma", ".m4a", ".opus", ".aiff"],
    "Documents":  [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".odt", ".rtf", ".csv"],
    "Archives":   [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz"],
    "Code":       [".py", ".js", ".ts", ".html", ".css", ".java", ".cpp", ".c", ".cs", ".php", ".rb", ".go", ".rs", ".json", ".xml", ".yml", ".yaml"],
    "Executables":[".exe", ".msi", ".bat", ".cmd", ".ps1"],
    "Fonts":      [".ttf", ".otf", ".woff", ".woff2"],
}
# ──────────────────────────────────────────────────────────────────────────────


def get_category(extension: str) -> str:
    ext = extension.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"


def organize(folder: Path):
    files = [f for f in folder.iterdir() if f.is_file()]

    if not files:
        print("No files found in the folder.")
        return

    moved = 0
    skipped = 0

    for file in files:
        category = get_category(file.suffix)
        dest_dir = folder / category
        dest_dir.mkdir(exist_ok=True)

        dest_file = dest_dir / file.name

        # Avoid overwriting: rename if a file with the same name already exists
        counter = 1
        while dest_file.exists():
            dest_file = dest_dir / f"{file.stem}_{counter}{file.suffix}"
            counter += 1

        shutil.move(str(file), str(dest_file))
        print(f"  ✓  {file.name}  →  {category}/")
        moved += 1

    print(f"\nDone! {moved} file(s) moved, {skipped} skipped.")


def main():
    global TARGET_FOLDER

    if TARGET_FOLDER:
        folder = Path(TARGET_FOLDER)
    else:
        raw = input("Enter the full path of the folder to organize:\n> ").strip().strip('"')
        folder = Path(raw)

    if not folder.exists() or not folder.is_dir():
        print(f"ERROR: '{folder}' is not a valid folder.")
        return

    print(f"\nOrganizing: {folder}\n")
    organize(folder)
    input("\nPress Enter to close...")


if __name__ == "__main__":
    main()
