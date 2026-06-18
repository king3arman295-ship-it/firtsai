from rembg import remove
import os

def remove_background(input_path, output_path):
    with open(input_path, "rb") as inp:
        input_data = inp.read()

    output_data = remove(input_data)

    with open(output_path, "wb") as out:
        out.write(output_data)

    return output_path