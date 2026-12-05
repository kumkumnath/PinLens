
from io import BytesIO

import easyocr
import numpy as np
from PIL import Image

# Initialize OCR once
reader = easyocr.Reader(["en"], gpu=False)


def extract_text(uploaded_image):

    try:
        # Convert uploaded image to RGB
        img = Image.open(
            BytesIO(uploaded_image.getvalue())
        ).convert("RGB")

        # Convert image into NumPy array
        image_array = np.array(img)

        # Extract text
        results = reader.readtext(image_array)

        extracted_text = []

        for detection in results:
            text = detection[1]
            confidence = detection[2]

            if confidence > 0.35:
                extracted_text.append(text)

        return "\n".join(extracted_text)

    except Exception as e:
        raise RuntimeError(
            f"OCR extraction error: {e}"
        ) from e

