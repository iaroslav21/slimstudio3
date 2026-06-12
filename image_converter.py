#!/usr/bin/env python3
"""
SLIM STUDIO - IMAGE TO BASE64 CONVERTER
Converts images to Base64 and generates HTML replacement code

Usage:
    python3 image_converter.py hero-trainer.jpg
    python3 image_converter.py C:\path\to\image.jpg
"""

import sys
import base64
import os
from pathlib import Path

def image_to_base64(image_path):
    """Convert image file to Base64 string"""
    try:
        with open(image_path, 'rb') as image_file:
            return base64.b64encode(image_file.read()).decode('utf-8')
    except FileNotFoundError:
        print(f"❌ ERROR: File not found: {image_path}")
        sys.exit(1)

def get_image_format(image_path):
    """Determine image format from extension"""
    ext = Path(image_path).suffix.lower()
    formats = {'.jpg': 'jpeg', '.jpeg': 'jpeg', '.png': 'png', '.gif': 'gif', '.webp': 'webp'}
    return formats.get(ext, 'jpeg')

def generate_html_tag(base64_string, image_format, alt_text="Image"):
    """Generate HTML img tag with Base64 src"""
    return f'<img src="data:image/{image_format};base64,{base64_string}" alt="{alt_text}" style="width:100%;height:100%;object-fit:cover;border-radius:8px;">'

def main():
    if len(sys.argv) < 2:
        print("=" * 80)
        print("SLIM STUDIO - IMAGE TO BASE64 CONVERTER")
        print("=" * 80)
        print("\nUSAGE:")
        print("  python3 image_converter.py <image_path>")
        print("\nEXAMPLE:")
        print("  python3 image_converter.py hero-trainer.jpg")
        print("  python3 image_converter.py C:\\Users\\YourName\\Desktop\\photo.jpg")
        print("\n" + "=" * 80)
        sys.exit(0)

    image_path = sys.argv[1]

    # Check if file exists
    if not os.path.exists(image_path):
        print(f"❌ ERROR: File not found: {image_path}")
        print(f"   Current directory: {os.getcwd()}")
        sys.exit(1)

    # Get image info
    file_size = os.path.getsize(image_path)
    file_size_kb = file_size / 1024
    image_format = get_image_format(image_path)

    print("\n" + "=" * 80)
    print(f"Converting: {os.path.basename(image_path)}")
    print("=" * 80)
    print(f"Path:       {image_path}")
    print(f"Format:     {image_format.upper()}")
    print(f"Size:       {file_size_kb:.1f} KB")
    print("=" * 80)
    print("\n⏳ Converting to Base64...\n")

    # Convert to Base64
    base64_string = image_to_base64(image_path)
    base64_size_kb = len(base64_string) / 1024

    print(f"✅ Conversion complete!")
    print(f"   Base64 size: {base64_size_kb:.1f} KB\n")

    # Generate HTML
    alt_text = os.path.splitext(os.path.basename(image_path))[0]
    html_tag = generate_html_tag(base64_string, image_format, alt_text)

    print("=" * 80)
    print("COPY THIS CODE AND PASTE IN YOUR HTML:")
    print("=" * 80)
    print(html_tag)
    print("=" * 80)

    # Also output just the Base64 string for reference
    print("\nOR JUST THE BASE64 STRING (for reference):")
    print("-" * 80)
    print(f"data:image/{image_format};base64,{base64_string[:100]}...")
    print(f"... (total {len(base64_string)} characters)")
    print("-" * 80)

    # Save to file for easy copying
    output_file = "base64_output.txt"
    with open(output_file, 'w') as f:
        f.write(f"IMAGE: {os.path.basename(image_path)}\n")
        f.write(f"FORMAT: {image_format}\n")
        f.write(f"SIZE: {file_size_kb:.1f} KB\n")
        f.write("=" * 80 + "\n\n")
        f.write("HTML TAG:\n")
        f.write(html_tag + "\n\n")
        f.write("=" * 80 + "\n\n")
        f.write("BASE64 STRING:\n")
        f.write(f"data:image/{image_format};base64,{base64_string}\n")

    print(f"\n✅ Output saved to: {output_file}")
    print("   Open this file to copy the HTML tag or Base64 string")

if __name__ == "__main__":
    main()
