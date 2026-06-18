from PIL import Image

def replace_background(
    foreground_path,
    background_path,
    output_path
):
    # Load images
    foreground = Image.open(foreground_path).convert("RGBA")
    background = Image.open(background_path).convert("RGBA")

    # Match background size to foreground
    background = background.resize(foreground.size)

    # Merge images
    result = Image.alpha_composite(
        background,
        foreground
    )

    result.save(output_path)

    print("Background replaced successfully!")