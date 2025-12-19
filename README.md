# 🎨 AI Mural Art Generator

An AI-powered web application that generates customized mural artworks from text prompts and previews them on real wall images using color matching techniques.

---

## 🚀 Features
- Text-to-image mural generation using AI
- Optional wall photo upload for realistic preview
- Automatic color matching for better realism
- Download-ready high-quality mural images
- Clean, modern UI built with HTML, CSS, and JavaScript

---

## 🖼️ Screenshots

### Home Interface
![Home UI](static/screenshots/home_ui.png)

### Prompt Input
![Prompt Input](static/screenshots/prompt_input.png)

### Generated Mural
![Generated Mural](static/screenshots/generated_mural.png)

### Wall Preview
![Wall Preview](static/screenshots/wall_preview.png)

---

## 🛠️ Tech Stack
- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python (Flask)
- **AI Model:** Stability AI API
- **Image Processing:** Pillow, OpenCV
- **Environment Variables:** python-dotenv

---

## 📂 Project Structure
AI-Mural-Art-Generator/
├── app.py
├── templates/
├── static/
├── requirements.txt
└── README.md


---

## ⚙️ Installation & Setup

1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/AI-Mural-Art-Generator.git
cd AI-Mural-Art-Generator


2️⃣ Create virtual environment (recommended)
python -m venv venv
venv\Scripts\activate   # Windows

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Setup environment variable

Create a .env file:

STABILITY_API_KEY=your_api_key_here

5️⃣ Run the application
python app.py


Open browser:

http://127.0.0.1:5000