#!/usr/bin/env python3
from PIL import Image
import os

# Define the hex color values with meaningful names
colors = {
    "bg": "#f0efeb",
    "bg-alt": "#e0dcd4",
    "base0": "#f5f4f2",
    "base1": "#efeeed",
    "base2": "#e5e3e0",
    "base3": "#d8d6d3",
    "base4": "#b8b5b0",
    "base5": "#9a9791",
    "base6": "#7d7a75",
    "base7": "#5f5c58",
    "base8": "#2d2a27",
    "fg": "#1a1d21",
    "fg-alt": "#4a4d51",
    "red": "#8b6666",
    "orange": "#7a6d5a",
    "green": "#5a6b5a",
    "yellow": "#8b7e52",
    "blue": "#5a6b7a",
    "cyan": "#64757d",
    "teal": "#4d6b6b",
    "dark-cyan": "#546470",
}

# Create output directory
output_dir = "lauds"
os.makedirs(output_dir, exist_ok=True)

# Swatch dimensions
swatch_size = 20 # Size in pixels 

# Generate individual swatch files
for name, hex_color in colors.items():
    # Convert hex to RGB
    r = int(hex_color[1:3], 16)
    g = int(hex_color[3:5], 16)
    b = int(hex_color[5:7], 16)
    
    # Create image
    image = Image.new("RGB", (swatch_size, swatch_size), (r, g, b))
    
    # Save with descriptive filename
    filepath = os.path.join(output_dir, f"{name}.png")
    image.save(filepath)
    print(f"Created: {filepath} ({hex_color})")

print(f"\nGenerated {len(colors)} swatches in ./{output_dir}/")
