
import os
import base64
import io
from flask import Flask, render_template, request, jsonify
import requests
from PIL import Image
from dotenv import load_dotenv


load_dotenv()

STABILITY_KEY = os.getenv("STABILITY_API_KEY")
if not STABILITY_KEY:
    raise RuntimeError("ERROR: STABILITY_API_KEY missing in .env")


STABILITY_URL = "https://api.stability.ai/v2beta/stable-image/generate/sd3"

app = Flask(__name__, static_folder="static", template_folder="templates")


def generate_image(prompt: str):
    headers = {
        "Authorization": f"Bearer {STABILITY_KEY}",
        "Accept": "application/json"
    }

    files = {
        "prompt": (None, prompt),
        "output_format": (None, "png")
    }

    response = requests.post(STABILITY_URL, headers=headers, files=files)

    print("STATUS:", response.status_code)
    print("RAW:", response.text[:300])

    if response.status_code != 200:
        raise RuntimeError(response.text)

    data = response.json()

    # Stability SD3.5 ALWAYS returns:
    # data["image"]  -> base64 string
    b64_image = data.get("image")

    if not b64_image:
        raise RuntimeError("No base64 image received.")

    # Convert to PIL
    img_bytes = base64.b64decode(b64_image)
    img = Image.open(io.BytesIO(img_bytes)).convert("RGB")

    return img, b64_image


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    prompt = request.form.get("prompt", "")

    try:
        img, b64_img = generate_image(prompt)
        return jsonify({"mural_b64": b64_img})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
