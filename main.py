from rembg import remove
from PIL import Image

input_path = "image1.jpeg"
output_path = "output.png"

input_file = Image.open(input_path)
output_file = remove(input_file)
output_file.save(output_path)