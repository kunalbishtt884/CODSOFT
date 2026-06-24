from flask import Flask, render_template_string, request
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration
import os

app = Flask(__name__)

print("Loading AI model... Please wait.")
processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
print("Model loaded successfully!")

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Image Caption Generator</title>
</head>
<body style="font-family:Arial;text-align:center;padding:40px">
    <h1>AI Image Caption Generator</h1>
    <form method="POST" enctype="multipart/form-data">
        <input type="file" name="image" required>
        <button type="submit">Generate Caption</button>
    </form>

    {% if caption %}
    <h2>Generated Caption:</h2>
    <p><b>{{caption}}</b></p>
    <img src="{{img_path}}" width="400">
    {% endif %}
</body>
</html>
"""

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def home():
    caption = None
    img_path = None

    if request.method == "POST":
        file = request.files["image"]

        path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(path)

        image = Image.open(path).convert("RGB")

        inputs = processor(images=image, return_tensors="pt")
        output = model.generate(**inputs, max_length=40)

        caption = processor.decode(output[0], skip_special_tokens=True)
        img_path = path

    return render_template_string(HTML, caption=caption, img_path=img_path)

if __name__ == "__main__":
    app.run(debug=True)
