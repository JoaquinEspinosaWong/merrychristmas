from pathlib import Path

# Folder containing your images (change this)
folder = Path("unedited")

# Image extensions to include
exts = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff", ".gif"}

files = sorted([p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in exts])

# Step 1: rename to temporary names to avoid collisions
temp_files = []
for idx, p in enumerate(files, start=1):
    tmp = p.with_name(f"__tmp__{idx}{p.suffix.lower()}")
    p.rename(tmp)
    temp_files.append(tmp)

# Step 2: convert/rename to picture{i}.png
# If the file is already png, this just renames. If not, we convert.
from PIL import Image  # pip install pillow

for i, p in enumerate(temp_files, start=1):
    out = folder / f"picture{i}.png"
    with Image.open(p) as img:
        img = img.convert("RGBA") if img.mode in ("P", "LA") else img.convert("RGB")
        img.save(out, format="PNG")
    p.unlink()  # remove the temp original
