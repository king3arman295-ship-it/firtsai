from PIL import Image, ImageEnhance

def enhance_image(input_path, output_path):
    img = Image.open(input_path)

    img = ImageEnhance.Contrast(img).enhance(1.3)
    img = ImageEnhance.Sharpness(img).enhance(2.0)
    img = ImageEnhance.Brightness(img).enhance(1.1)

    img.save(output_path)

    print("Image enhanced successfully!")