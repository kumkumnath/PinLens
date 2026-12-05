
from io import BytesIO
from PIL import Image
from google import genai

from config import GEMINI_API_KEY, MODEL_ID

client = genai.Client(api_key=GEMINI_API_KEY)


def analyze_image(uploaded_image):

    try:
        # Read uploaded image
        img = Image.open(
            BytesIO(uploaded_image.getvalue())
        ).convert("RGB")

        # Analysis prompt
        prompt = """
        You are PinLens, an intelligent Pinterest
        visual content analyst.

        Analyze the uploaded image carefully.

        Generate a detailed report using these sections:

        1. IMAGE DESCRIPTION
        2. MAIN SUBJECT
        3. CATEGORY
        4. VISUAL DETAILS
        5. KEY TAKEAWAYS
        6. PRACTICAL INSIGHTS
        7. OVERALL SUMMARY

        Describe visible objects, colors, background,
        composition and visual style.

        Be accurate. Do not invent information.
        """

        # Gemini image analysis
        response = client.models.generate_content(
            model=MODEL_ID,
            contents=[prompt, img]
        )

        if not response.text:
            raise ValueError(
                "Gemini returned an empty response."
            )

        return response.text

    except Exception as e:
        raise RuntimeError(
            f"Gemini analysis error: {e}"
        ) from e



