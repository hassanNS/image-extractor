# Quick Start Guide

## Windows Users (Easiest Method)

### First Time Setup
1. Double-click **`setup.bat`**
2. Wait for installation to complete
3. Done! ✅

### Running the Program

**Simple Method:**
- Double-click **`run.bat`**
- Your images from the `data` folder will be processed
- Results appear in the `output` folder

**Custom Settings:**
- Double-click **`run_custom.bat`**
- Answer the questions to customize settings

---

## Mac/Linux Users

### First Time Setup
```bash
./setup.sh
```

### Running the Program
```bash
source venv/bin/activate
python main.py --input data --output output --gridlines
```

---

## What the Program Does

1. **Scans** your product folders
2. **Combines** multiple images into grid composites (4 images per composite by default)
3. **Saves** high-quality JPEG files to the output folder

---

## Folder Structure

```
image_extractor/
├── data/              ← Put your product folders here
│   ├── product_001/
│   │   ├── img1.jpg
│   │   └── img2.jpg
│   └── product_002/
│       └── photo.jpg
├── output/            ← Composite images appear here
├── setup.bat          ← Windows: Run this first
├── run.bat            ← Windows: Run this to process images
└── main.py            ← The main program
```

---

## Common Commands

### Windows
```batch
REM Default settings
run.bat

REM Custom settings (interactive)
run_custom.bat
```

### Mac/Linux
```bash
# Default settings (square layout)
source venv/bin/activate
python main.py --input data --output output --gridlines

# Vertical layout (2 columns, taller images)
python main.py --input data --output output --vertical --gridlines

# 10 images per composite, high resolution
python main.py --input data --images-per-composite 10 --max-resolution 4000 --gridlines

# No gridlines
python main.py --input data --output output
```

---

## Tips

✅ **DO:**
- Place all product images in separate folders under `data/`
- Use descriptive folder names (they become the output filename)
- Run `setup.bat` (Windows) or `setup.sh` (Mac/Linux) before first use

❌ **DON'T:**
- Put images directly in the `data/` folder (use subfolders)
- Delete the `venv` folder (it's needed to run the program)

---

## Need Help?

See **[README.md](README.md)** for detailed documentation and all options.

---

**That's it! You're ready to go! 🚀**
