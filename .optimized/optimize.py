#!/usr/bin/env python3
from PIL import Image
import os

input_path = "/home/coder/repo/.optimized/aazi_original.jpg"
output_path = "/home/coder/repo/aazi.jpg"

try:
    with Image.open(input_path) as img:
        if img.mode != 'RGB':
            img = img.convert('RGB')
        img.save(output_path, quality=85, optimize=True)
        print(f"Optimized image saved to {output_path}")
except Exception as e:
    print(f"Failed to optimize: {e}")
    # Fallback: copy the original
    os.system(f"cp {input_path} {output_path}")