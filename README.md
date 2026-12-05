# 📌 PinLens – AI-Powered Pinterest Content Reader

PinLens is an AI-powered visual content analysis application that helps users understand images through Artificial Intelligence, Computer Vision, and Optical Character Recognition (OCR).

The application analyzes uploaded images or images provided through a direct image URL, extracts visible text, and generates meaningful insights using Google's Gemini API.

## Features

- **AI Image Analysis:** Understands image content and generates detailed descriptions.
- **Visual Insights:** Identifies the main subject, category, visual details, and key takeaways.
- **Text Extraction (OCR):** Extracts readable text from images using EasyOCR.
- **Image URL Support:** Analyze images using a direct image link.
- **Detailed Reports:** Combines AI-generated insights and extracted text.
- **Interactive Interface:** Simple and user-friendly interface built with Streamlit.

## 🛠️ Tech Stack

- **Programming Language:** Python
- **Frontend:** Streamlit
- **AI Model:** Google Gemini API
- **Computer Vision:** Vision-Language Model
- **OCR:** EasyOCR
- **Image Processing:** Pillow, NumPy, OpenCV


## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/PinLens.git
cd PinLens
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/app/apikey).

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

##  How It Works

1. The user uploads an image or provides a direct image URL.
2. The image is processed and passed to the Gemini model.
3. The AI analyzes the visual content and generates insights.
4. EasyOCR extracts visible text from the image.
5. The results are displayed through the Streamlit interface.


Developed as a hands-on AI/ML project to explore computer vision, vision-language models, OCR, and AI-powered content understanding.

---

*PinLens – Turning visual content into meaningful insights.*
