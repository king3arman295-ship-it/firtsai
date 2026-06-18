from flask import Flask, render_template, request
import os

from modules.remove_bg import remove_background
from modules.replace_bg import replace_background
from modules.enhancer import enhance_image
from modules.ai_generator import generate_background

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
OUTPUT_FOLDER = "static/outputs"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

os.makedirs("outputs", exist_ok=True)
os.makedirs("assets/backgrounds", exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():

    image = request.files["image"]
    prompt = request.form["prompt"]

    image_path = os.path.join(
        UPLOAD_FOLDER,
        image.filename
    )

    image.save(image_path)

    remove_background(
        image_path,
        "outputs/person_no_bg.png"
    )

    generate_background(
        prompt,
        "assets/backgrounds/generated.png"
    )

    replace_background(
        "outputs/person_no_bg.png",
        "assets/backgrounds/generated.png",
        "static/outputs/final.png"
    )

    return render_template(
    "index.html",
    original=f"uploads/{image.filename}",
    result="outputs/final.png"
)


if __name__ == "__main__":
    app.run(debug=True)