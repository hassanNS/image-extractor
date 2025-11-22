# Image Extractor - Product Image Combiner

A Python tool that combines multiple product images into composite grid images, making it easier to manage and view product photos.

## Features

- ✨ Combine up to 20 images per composite
- 📐 Automatic grid layout (2x2, 3x3, etc.)
- 🎨 Optional gridlines for visual separation
- 🖼️ Configurable image resolution and quality
- 📁 Smart folder scanning with nested folder support
- 💾 High-quality JPEG output with 95% quality

## Quick Start (Windows)

### 1. First-Time Setup

1. **Install Python** (if not already installed)
   - Download Python 3.8 or higher from [python.org](https://www.python.org/downloads/)
   - ⚠️ **Important**: Check "Add Python to PATH" during installation

2. **Run Setup**
   - Double-click `setup.bat`
   - Wait for installation to complete

### 2. Organize Your Images

Place your product images in the `data` folder:
```
data/
├── product_001/
│   ├── image1.jpg
│   ├── image2.jpg
│   └── image3.jpg
├── product_002/
│   ├── photo1.jpg
│   └── photo2.jpg
└── ...
```

**Note**: If a folder has no images but contains a single subfolder, the script will automatically use that subfolder's images.

### 3. Run the Program

**Option A: Quick Run (Default Settings)**
- Double-click `run.bat`
- Processes `data` folder → outputs to `output` folder
- Default: 4 images per composite with gridlines

**Option B: Custom Settings**
- Double-click `run_custom.bat`
- Enter your preferred settings when prompted

## Windows Batch Scripts

| Script | Purpose |
|--------|---------|
| `setup.bat` | One-time setup: creates virtual environment and installs dependencies |
| `run.bat` | Quick run with default settings (data → output, 4 images, gridlines on) |
| `run_custom.bat` | Interactive mode - customize all settings |

## Command-Line Usage (Advanced)

### Basic Usage

```bash
# Activate virtual environment first (Windows)
venv\Scripts\activate

# Run with defaults
python main.py

# Specify custom input/output folders
python main.py --input my_images --output my_output
```

### All Options

```bash
python main.py [OPTIONS]

Options:
  --input FOLDER              Input folder (default: test_data)
  --output FOLDER             Output folder (default: output)
  --images-per-composite N    Images per composite (1-20, default: 4)
  --max-resolution PIXELS     Max resolution per image (100-10000, default: 2000)
  --vertical                  Use vertical layout (2 columns) - creates taller images
  --gridlines                 Draw black gridlines between images
  --gridline-width PIXELS     Gridline thickness (1-50, default: 3)
  -h, --help                  Show help message
```

### Examples

```bash
# Process data folder with gridlines
python main.py --input data --output output --gridlines

# High-resolution composites with 10 images each
python main.py --input data --images-per-composite 10 --max-resolution 4000 --gridlines

# 6 images per composite, thick gridlines
python main.py --images-per-composite 6 --gridlines --gridline-width 10

# No gridlines, custom folders
python main.py --input products --output processed

# Vertical layout (2 columns) - creates taller, portrait-oriented composites
python main.py --vertical --gridlines --input data --output output

# Vertical layout with 6 images per composite
python main.py --vertical --images-per-composite 6 --gridlines
```

## Output

The program creates composite images named after the product ID:

- **Single composite**: `product_id.jpg`
- **Multiple composites**: `product_id_1.jpg`, `product_id_2.jpg`, etc.

### Example

If product `12345` has 9 images and you set `--images-per-composite 4`:
- Output: `12345_1.jpg` (4 images), `12345_2.jpg` (4 images), `12345_3.jpg` (1 image)

## Grid Layouts

### Default (Square/Horizontal) Layout

The program automatically chooses the best grid layout:

| Images | Grid Layout |
|--------|-------------|
| 1 | 1x1 |
| 2 | 1x2 |
| 3-4 | 2x2 |
| 5-6 | 2x3 |
| 7-9 | 3x3 |
| 10+ | 4 columns, variable rows |

### Vertical Layout (`--vertical`)

When using the `--vertical` flag, images are arranged in 2 columns:

| Images | Grid Layout | Result |
|--------|-------------|--------|
| 1 | 1x1 | Single image |
| 2 | 2x1 | 2 rows, 1 column each |
| 4 | 2x2 | 2 rows, 2 columns |
| 6 | 3x2 | 3 rows, 2 columns |
| 8 | 4x2 | 4 rows, 2 columns |
| 10 | 5x2 | 5 rows, 2 columns |

**Use vertical layout when:**
- You want taller, portrait-oriented composite images
- You're viewing images on mobile devices
- You prefer a 2-column magazine-style layout

## Features Explained

### Gridlines
- Creates visual separation between images
- Forms a cross pattern for 2x2 grids
- Fully customizable width (1-50 pixels)
- Black color for clear contrast

### Padding
- 50px automatic padding around each image
- Prevents images from touching each other or gridlines
- Creates a clean, professional look

### Resolution
- Higher `--max-resolution` = larger, higher quality composites
- Recommended settings:
  - 4 images: 2000px (default)
  - 6-9 images: 3000-4000px
  - 10+ images: 4000-5000px

## Troubleshooting

### "Python is not installed or not in PATH"
- Reinstall Python and check "Add Python to PATH"
- Or manually add Python to your system PATH

### "Virtual environment not found"
- Run `setup.bat` first

### "No product folders with images found"
- Check that your input folder exists
- Verify images have supported extensions: .jpg, .jpeg, .png, .gif, .bmp, .tiff

### Images look blurry
- Increase `--max-resolution` value
- Try 3000-5000 for high-quality composites

### Composites are too large
- Decrease `--max-resolution` value
- Reduce `--images-per-composite` number

## System Requirements

- **Operating System**: Windows 7 or higher (batch scripts), macOS/Linux (command-line)
- **Python**: 3.8 or higher
- **Dependencies**: Pillow (PIL) - automatically installed by setup.bat
- **Disk Space**: Enough for input images + output composites

## Technical Details

- **Output Format**: JPEG with 95% quality
- **Color Mode**: RGB (automatically converts RGBA, LA, P modes)
- **Resampling**: LANCZOS for high-quality downscaling
- **Padding**: 50px around each image
- **Background**: White (#FFFFFF)

## License

Free to use for personal and commercial projects.

## Support

For issues or questions, check the error messages printed by the program. They usually explain what went wrong and how to fix it.

---

**Happy Image Processing! 🎨📸**
