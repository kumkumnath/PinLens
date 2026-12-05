
import base64
from pathlib import Path
import requests
from io import BytesIO
from urllib.parse import urlparse

import streamlit as st

from services.vision_analyzer import analyze_image
from services.ocr_engine import extract_text


# PAGE CONFIGURATION

st.set_page_config(
    page_title="PinLens",
    page_icon="🍓",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent


# STRAWBERRY BACKGROUND

background_path = BASE_DIR / "strawberry-bg.webp"

if background_path.exists():

    with open(background_path, "rb") as image_file:
        encoded_bg = base64.b64encode(
            image_file.read()
        ).decode()

    st.markdown(f"""
    <style>

    .stApp {{
        background-image: url(
            "data:image/webp;base64,{encoded_bg}"
        );
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}

    h1, h2, h3, p {{
        text-align: center !important;
    }}

    h1 {{
        color: #b52e57 !important;
        font-size: 48px !important;
        font-weight: 800 !important;
    }}

    h2, h3 {{
        color: #a83255 !important;
    }}

    .stMarkdown p {{
        color: #85435a;
        font-size: 16px;
    }}

    [data-testid="stFileUploader"] {{
        max-width: 650px;
        margin: 25px auto;
        padding: 22px;
        background: rgba(255,255,255,0.85);
        border-radius: 22px;
        box-shadow: 0 8px 25px rgba(190,70,110,0.12);
    }}

    div[data-testid="stButton"] {{
        display: flex;
        justify-content: center;
    }}

    .stButton > button {{
        background-color: #d9436b;
        color: white;
        border: none;
        border-radius: 25px;
        padding: 10px 28px;
        font-weight: bold;
    }}

    .stButton > button:hover {{
        background-color: #b52e57;
        color: white;
    }}

    .stDownloadButton {{
        display: flex;
        justify-content: center;
    }}

    .stDownloadButton > button {{
        background-color: #d9436b;
        color: white;
        border-radius: 25px;
        border: none;
    }}

    </style>
    """, unsafe_allow_html=True)

else:
    st.warning("Strawberry background image not found.")


# HEADER

st.markdown(
    "<div style='text-align:center;font-size:28px;'>"
    "🍓 🌸 🎀 ✨ 🍓"
    "</div>",
    unsafe_allow_html=True
)

st.title("📌 PinLens")

st.subheader("AI-powered Pinterest Content Reader")

st.write(
    "Upload an image to understand its content, "
    "extract text and generate AI insights."
)



# IMAGE INPUT

st.markdown("## 🍓 Choose Your Image")

uploaded_image = st.file_uploader(
    "Upload your Pinterest image",
    type=["jpg", "jpeg", "png", "webp"]
)

st.markdown("### OR")

image_url = st.text_input(
    "Paste a direct image URL 🔗",
    placeholder="https://example.com/image.jpg"
)

# SELECT IMAGE SOURCE

if uploaded_image:
    image_to_analyze = uploaded_image
    st.image(
        uploaded_image,
        caption="Uploaded Pinterest image",
        use_container_width=True
    )

elif image_url:
    st.info("Image URL entered. Click Analyze Image to load it.")

else:
    image_to_analyze = None
    st.info("Upload an image or paste an image URL.")

# ANALYZE BUTTON

if st.button("🍓 Analyze Image", type="primary"):

    try:
        if uploaded_image:
            image_to_analyze = uploaded_image

        elif image_url:
            parsed_url = urlparse(image_url.strip())

            if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:
                st.error("Please enter a valid HTTP or HTTPS image URL.")
                st.stop()

            with st.spinner("Loading your image..."):
                response = requests.get(
                    image_url.strip(),
                    timeout=15,
                    stream=True
                )
                response.raise_for_status()

                content_type = response.headers.get(
                    "Content-Type", ""
                ).split(";")[0].lower()

                if not content_type.startswith("image/"):
                    st.error("This URL does not point directly to an image.")
                    st.stop()

                image_data = response.content

                if len(image_data) > 10 * 1024 * 1024:
                    st.error("Image is too large. Maximum size is 10 MB.")
                    st.stop()

                image_to_analyze = BytesIO(image_data)
                image_to_analyze.type = content_type
                image_to_analyze.name = "linked_image"

            st.image(
                image_data,
                caption="Image loaded from URL",
                use_container_width=True
            )

        else:
            st.warning("Please upload an image or enter its URL.")
            st.stop()

        # GEMINI ANALYSIS

        with st.spinner("🍓 AI is analyzing your image..."):
            report = analyze_image(image_to_analyze)

        st.success("AI analysis completed! 🎀")
        st.header("✨ AI Analysis")
        st.markdown(report)

        # OCR EXTRACTION

        with st.spinner("🌸 Extracting text..."):
            extracted_text = extract_text(image_to_analyze)

        st.header("📝 Extracted Text")

        if extracted_text:
            st.text(extracted_text)
        else:
            st.info("No readable text detected.")

        # DOWNLOAD REPORT

        complete_report = (
            "PINLENS ANALYSIS\n\n"
            + report
            + "\n\nEXTRACTED TEXT\n\n"
            + extracted_text
        )

        st.download_button(
            label="📥 Download Your Analysis",
            data=complete_report,
            file_name="pinlens_report.txt",
            mime="text/plain"
        )

    except Exception as e:
        st.error(f"Analysis failed: {e}")


        # OCR EXTRACTION

        try:
            with st.spinner(
                "🌸 Extracting text from your image..."
            ):
                extracted_text = extract_text(uploaded_image)

            st.header("📝 Extracted Text")

            if extracted_text:
                st.text(extracted_text)
            else:
                st.info(
                    "No readable text detected in this image."
                )

        except Exception as e:
            st.error(f"OCR extraction failed: {e}")

        # DOWNLOAD REPORT

        if report:

            complete_report = (
                "PINLENS ANALYSIS\n\n"
                + report
                + "\n\nEXTRACTED TEXT\n\n"
                + extracted_text
            )

            st.download_button(
                label="📥 Download Your Analysis",
                data=complete_report,
                file_name="pinlens_report.txt",
                mime="text/plain"
            )


# FOOTER

st.markdown(
    """
    <div style="
        text-align:center;
        color:#a83255;
        padding:35px;
        font-size:14px;
    ">
        Made with 🍓 | PinLens
    </div>
    """,
    unsafe_allow_html=True
)
