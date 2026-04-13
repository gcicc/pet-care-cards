#!/usr/bin/env python3
"""Generate PWA icons for Pet Care Cards app."""

from PIL import Image, ImageDraw
import os

def create_icon(size, output_path):
    """Create a paw print icon at the specified size."""
    # Create image with dark background
    img = Image.new('RGB', (size, size), color='#0d1117')
    draw = ImageDraw.Draw(img)

    # Draw paw print
    # Main pad (center bottom)
    center_x, center_y = size // 2, size // 2 + size // 6
    main_pad_radius = size // 5

    # Draw main pad
    draw.ellipse(
        [center_x - main_pad_radius, center_y - main_pad_radius + size // 3,
         center_x + main_pad_radius, center_y + main_pad_radius + size // 3],
        fill='#c4a882'
    )

    # Draw toe pads
    toe_radius = size // 9
    toe_positions = [
        (center_x - size // 4, center_y - size // 4),  # left
        (center_x, center_y - size // 3.5),            # center top
        (center_x + size // 4, center_y - size // 4),  # right
        (center_x - size // 5.5, center_y - size // 5.5)  # left bottom
    ]

    for toe_x, toe_y in toe_positions:
        draw.ellipse(
            [toe_x - toe_radius, toe_y - toe_radius,
             toe_x + toe_radius, toe_y + toe_radius],
            fill='#c4a882'
        )

    # Save the image
    img.save(output_path)
    print(f"Created {output_path}")

def main():
    """Generate all icon sizes."""
    script_dir = os.path.dirname(os.path.abspath(__file__))

    sizes = [180, 192, 512]
    for size in sizes:
        output_path = os.path.join(script_dir, f'icon-{size}.png')
        create_icon(size, output_path)

    print("Icon generation complete!")

if __name__ == '__main__':
    main()
