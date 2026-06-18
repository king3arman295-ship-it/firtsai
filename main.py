from modules.remove_bg import remove_background
from modules.replace_bg import replace_background
from modules.enhancer import enhance_image
from modules.ai_generator import download_background

input_image = "uploads/input.jpg"
background_image = "assets/backgrounds/beach.jpg"

no_bg_image = "outputs/no_bg.png"
final_image = "outputs/final.png"
enhanced_image = "outputs/enhanced.png"

print("Removing background...")
remove_background(input_image, no_bg_image)

print("Replacing background...")
replace_background(
    no_bg_image,
    background_image,
    final_image
)

print("Enhancing image...")
enhance_image(
    final_image,
    enhanced_image
)
download_background(
    "beach",
    "assets/backgrounds/generated.jpg"
)

print("Done!")