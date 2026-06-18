import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

import customtkinter as ctk
from tkinter import filedialog
from PIL import Image, ImageTk

from modules.remove_bg import remove_background
from modules.replace_bg import replace_background
from modules.enhancer import enhance_image
from modules.ai_generator import generate_background

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("UMC AI Image Editor")
app.geometry("1200x800")

selected_image = None

# ------------------------
# IMAGE DISPLAY FUNCTION
# ------------------------

def show_image(path, label):

    img = Image.open(path)

    img.thumbnail((450, 450))

    photo = ImageTk.PhotoImage(img)

    label.configure(
        image=photo,
        text=""
    )

    label.image = photo


# ------------------------
# UPLOAD IMAGE
# ------------------------

def upload_image():

    global selected_image

    selected_image = filedialog.askopenfilename(
        filetypes=[
            ("Images", "*.jpg *.jpeg *.png")
        ]
    )

    if selected_image:

        status_label.configure(
            text="Image Uploaded"
        )

        show_image(
            selected_image,
            original_preview
        )


# ------------------------
# GENERATE COMPLETE IMAGE
# ------------------------

def generate_bg_action():

    global selected_image

    if not selected_image:

        status_label.configure(
            text="Please upload image first"
        )

        return

    prompt = prompt_entry.get()

    if not prompt:

        status_label.configure(
            text="Enter background prompt"
        )

        return

    try:

        status_label.configure(
            text="Removing background..."
        )

        remove_background(
            selected_image,
            "outputs/person_no_bg.png"
        )

        status_label.configure(
            text="Generating AI background..."
        )

        generate_background(
            prompt,
            "assets/backgrounds/generated.png"
        )

        status_label.configure(
            text="Replacing background..."
        )

        replace_background(
            "outputs/person_no_bg.png",
            "assets/backgrounds/generated.png",
            "outputs/final.png"
        )

        status_label.configure(
            text="Enhancing image..."
        )

        enhance_image(
            "outputs/final.png",
            "outputs/final_enhanced.png"
        )

        show_image(
            "outputs/final_enhanced.png",
            result_preview
        )

        status_label.configure(
            text="Done!"
        )

    except Exception as e:

        status_label.configure(
            text=f"Error: {str(e)}"
        )


# ------------------------
# TITLE
# ------------------------

title = ctk.CTkLabel(
    app,
    text="UMC AI Image Editor",
    font=("Arial", 32, "bold")
)

title.pack(pady=15)

# ------------------------
# PROMPT
# ------------------------

prompt_entry = ctk.CTkEntry(
    app,
    width=500,
    placeholder_text="Describe background (e.g. Luxury Office, Beach, Cyberpunk City)"
)

prompt_entry.pack(pady=10)

# ------------------------
# BUTTONS
# ------------------------

button_frame = ctk.CTkFrame(app)

button_frame.pack(pady=10)

upload_btn = ctk.CTkButton(
    button_frame,
    text="Upload Image",
    command=upload_image
)

upload_btn.pack(
    side="left",
    padx=10
)

generate_btn = ctk.CTkButton(
    button_frame,
    text="Generate AI Background",
    command=generate_bg_action
)

generate_btn.pack(
    side="left",
    padx=10
)

# ------------------------
# PREVIEW AREA
# ------------------------

preview_frame = ctk.CTkFrame(app)

preview_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=20
)

original_preview = ctk.CTkLabel(
    preview_frame,
    text="Original Image",
    width=500,
    height=500
)

original_preview.pack(
    side="left",
    padx=20
)

result_preview = ctk.CTkLabel(
    preview_frame,
    text="AI Generated Result",
    width=500,
    height=500
)

result_preview.pack(
    side="right",
    padx=20
)

# ------------------------
# STATUS
# ------------------------

status_label = ctk.CTkLabel(
    app,
    text="Ready"
)

status_label.pack(pady=15)

app.mainloop()