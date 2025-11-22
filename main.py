#!/usr/bin/env python3
"""
Image Combiner Script
Combines images from product folders into composite images (4 images per composite).
"""

import os
import argparse
from pathlib import Path
from PIL import Image, ImageDraw
import math


def get_image_files(folder_path):
    """Get all image files from a folder."""
    image_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'}
    image_files = []

    for file in sorted(os.listdir(folder_path)):
        file_path = os.path.join(folder_path, file)
        if os.path.isfile(file_path):
            if Path(file).suffix.lower() in image_extensions:
                image_files.append(file_path)

    return image_files


def find_product_folders(data_dir):
    """
    Find all product folders and their images.
    If a folder has no images but has a single subfolder, use that subfolder instead.

    Returns:
        List of tuples: (product_id, list_of_image_paths)
    """
    product_data = []

    for item in sorted(os.listdir(data_dir)):
        item_path = os.path.join(data_dir, item)

        if not os.path.isdir(item_path):
            continue

        # Try to get images from this folder
        images = get_image_files(item_path)

        # If no images found, check for a single subfolder
        if not images:
            subfolders = [f for f in os.listdir(item_path)
                         if os.path.isdir(os.path.join(item_path, f))]

            if len(subfolders) == 1:
                # Use the subfolder
                subfolder_path = os.path.join(item_path, subfolders[0])
                images = get_image_files(subfolder_path)
                product_id = subfolders[0]
            else:
                # No images and either no subfolders or multiple subfolders
                continue
        else:
            product_id = item

        if images:
            product_data.append((product_id, images))

    return product_data


def create_composite_image(image_paths, output_path, max_size=2000, images_per_composite=4, draw_gridlines=False, gridline_width=3, vertical_layout=False):
    """
    Create a composite image from multiple images in a grid layout.

    Args:
        image_paths: List of image file paths
        output_path: Path to save the composite image
        max_size: Maximum dimension for each individual image before compositing
        images_per_composite: Maximum number of images to include in this composite
        draw_gridlines: Whether to draw lines separating the images
        gridline_width: Width of gridlines in pixels
        vertical_layout: If True, arrange images in 2 columns vertically; if False, use square/horizontal layout
    """
    num_images = len(image_paths)
    if num_images == 0:
        return

    # Padding around each image in pixels
    padding = 50

    # Load and resize images
    images = []
    for img_path in image_paths[:images_per_composite]:
        try:
            img = Image.open(img_path)
            # Convert to RGB if necessary
            if img.mode in ('RGBA', 'LA', 'P'):
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                if 'A' in img.mode:
                    background.paste(img, mask=img.split()[-1])
                else:
                    background.paste(img)
                img = background
            elif img.mode != 'RGB':
                img = img.convert('RGB')

            # Resize if too large while maintaining aspect ratio
            # Account for padding when setting max size
            max_size_with_padding = max_size - (2 * padding)
            img.thumbnail((max_size_with_padding, max_size_with_padding), Image.Resampling.LANCZOS)
            images.append(img)
        except Exception as e:
            print(f"  Warning: Could not load {img_path}: {e}")

    if not images:
        return

    # Determine grid layout based on number of images
    num_images_actual = len(images)

    if vertical_layout:
        # Vertical layout: 2 columns, rows based on number of images
        if num_images_actual == 1:
            rows, cols = 1, 1
        else:
            cols = 2
            rows = math.ceil(num_images_actual / 2)
    else:
        # Default square/horizontal layout
        if num_images_actual == 1:
            rows, cols = 1, 1
        elif num_images_actual == 2:
            rows, cols = 1, 2
        elif num_images_actual == 3:
            rows, cols = 2, 2  # Will leave one spot empty
        elif num_images_actual == 4:
            rows, cols = 2, 2
        elif num_images_actual <= 6:
            rows, cols = 2, 3
        elif num_images_actual <= 9:
            rows, cols = 3, 3
        else:  # 10+ images
            rows, cols = math.ceil(num_images_actual / 4), 4

    # Find the maximum dimensions to make a uniform grid
    # Add padding to cell dimensions
    max_width = max(img.width for img in images) + (2 * padding)
    max_height = max(img.height for img in images) + (2 * padding)

    # Create the composite canvas
    canvas_width = int(max_width * cols)
    canvas_height = int(max_height * rows)
    composite = Image.new('RGB', (canvas_width, canvas_height), (255, 255, 255))

    # Paste images onto the canvas with padding
    for idx, img in enumerate(images):
        row = idx // cols
        col = idx % cols

        # Center the image in its grid cell with padding
        x_offset = int(col * max_width + (max_width - img.width) / 2)
        y_offset = int(row * max_height + (max_height - img.height) / 2)

        composite.paste(img, (x_offset, y_offset))

    # Draw gridlines if requested
    if draw_gridlines and (rows > 1 or cols > 1):
        draw = ImageDraw.Draw(composite)
        gridline_color = (0, 0, 0)  # Black gridlines

        # Draw vertical lines (between columns)
        for i in range(1, cols):
            x = i * max_width
            draw.line([(x, 0), (x, canvas_height)], fill=gridline_color, width=gridline_width)

        # Draw horizontal lines (between rows)
        for i in range(1, rows):
            y = i * max_height
            draw.line([(0, y), (canvas_width, y)], fill=gridline_color, width=gridline_width)

    # Save the composite image
    composite.save(output_path, 'JPEG', quality=95)
    print(f"  Created: {output_path}")


def process_product(product_id, image_paths, output_dir, images_per_composite=4, max_size=2000, draw_gridlines=False, gridline_width=3, vertical_layout=False):
    """
    Process all images for a product, creating composite images.

    Args:
        product_id: The product identifier
        image_paths: List of all image paths for this product
        output_dir: Directory to save composite images
        images_per_composite: Number of images to include per composite
        max_size: Maximum dimension for each individual image
        draw_gridlines: Whether to draw gridlines
        gridline_width: Width of gridlines in pixels
        vertical_layout: Whether to use vertical layout (2 columns)
    """
    num_images = len(image_paths)
    num_composites = math.ceil(num_images / images_per_composite)

    print(f"\nProcessing {product_id}: {num_images} images -> {num_composites} composite(s)")

    for i in range(num_composites):
        start_idx = i * images_per_composite
        end_idx = min(start_idx + images_per_composite, num_images)
        batch = image_paths[start_idx:end_idx]

        # Create output filename
        if num_composites == 1:
            output_filename = f"{product_id}.jpg"
        else:
            output_filename = f"{product_id}_{i+1}.jpg"

        output_path = os.path.join(output_dir, output_filename)
        create_composite_image(batch, output_path, max_size, images_per_composite, draw_gridlines, gridline_width, vertical_layout)


def main():
    parser = argparse.ArgumentParser(
        description='Combine images from product folders into composite images',
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    parser.add_argument(
        '--input',
        default='test_data',
        help='Input directory containing product folders'
    )
    parser.add_argument(
        '--output',
        default='output',
        help='Output directory for composite images'
    )
    parser.add_argument(
        '--images-per-composite',
        type=int,
        default=4,
        help='Number of images to combine per composite image (1-20)'
    )
    parser.add_argument(
        '--max-resolution',
        type=int,
        default=2000,
        help='Maximum width/height (in pixels) for each individual image before compositing. Higher values create larger, higher quality composites (recommended: 2000-5000 for up to 10 images)'
    )
    parser.add_argument(
        '--gridlines',
        action='store_true',
        help='Draw black gridlines to separate images in the composite'
    )
    parser.add_argument(
        '--gridline-width',
        type=int,
        default=3,
        help='Width of gridlines in pixels (default: 3)'
    )
    parser.add_argument(
        '--vertical',
        action='store_true',
        help='Use vertical layout (2 columns) instead of square/horizontal layout'
    )

    args = parser.parse_args()

    # Validate arguments
    if args.images_per_composite < 1 or args.images_per_composite > 20:
        print("Error: --images-per-composite must be between 1 and 20")
        return 1

    if args.max_resolution < 100 or args.max_resolution > 10000:
        print("Error: --max-resolution must be between 100 and 10000")
        return 1

    if args.gridline_width < 1 or args.gridline_width > 50:
        print("Error: --gridline-width must be between 1 and 50")
        return 1

    # Get absolute paths
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_dir = os.path.join(script_dir, args.input)
    output_dir = os.path.join(script_dir, args.output)

    # Validate input directory
    if not os.path.exists(input_dir):
        print(f"Error: Input directory '{input_dir}' does not exist")
        return 1

    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    print(f"Input directory: {input_dir}")
    print(f"Output directory: {output_dir}")
    print(f"Images per composite: {args.images_per_composite}")
    print(f"Max resolution per image: {args.max_resolution}px")
    print(f"Layout: {'Vertical (2 columns)' if args.vertical else 'Square/Horizontal'}")
    print(f"Gridlines: {'Yes' if args.gridlines else 'No'}{f' ({args.gridline_width}px)' if args.gridlines else ''}")
    print("=" * 60)

    # Find all product folders and their images
    product_data = find_product_folders(input_dir)

    if not product_data:
        print("No product folders with images found!")
        return 1

    print(f"Found {len(product_data)} product folder(s) with images")

    # Process each product
    for product_id, image_paths in product_data:
        process_product(product_id, image_paths, output_dir, args.images_per_composite, args.max_resolution, args.gridlines, args.gridline_width, args.vertical)

    print("\n" + "=" * 60)
    print(f"Processing complete! Output saved to: {output_dir}")
    return 0


if __name__ == '__main__':
    exit(main())
