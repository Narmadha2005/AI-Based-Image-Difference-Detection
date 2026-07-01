import fitz  # PyMuPDF
import cv2
import numpy as np
from PIL import Image


def pdf_to_image(file_path):
    """
    Converts a PDF (first page) or image file into an OpenCV image.
    Supports:
        - PDF
        - PNG
        - JPG
        - JPEG
    """

    extension = file_path.split(".")[-1].lower()

    # -------------------------------
    # PDF
    # -------------------------------
    if extension == "pdf":

        document = fitz.open(file_path)

        page = document.load_page(0)

        pix = page.get_pixmap(matrix=fitz.Matrix(3, 3))

        img = Image.frombytes(
            "RGB",
            [pix.width, pix.height],
            pix.samples
        )

        image = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)

        document.close()

        return image

    # -------------------------------
    # JPG PNG
    # -------------------------------

    image = cv2.imread(file_path)

    if image is None:
        raise ValueError("Unable to read uploaded file.")

    return image