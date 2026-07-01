from io import BytesIO
import cv2
import tempfile
import os

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image
)

from reportlab.lib.styles import getSampleStyleSheet


def save_temp(image):

    temp = tempfile.NamedTemporaryFile(
        suffix=".png",
        delete=False
    )

    cv2.imwrite(temp.name, image)

    return temp.name


def generate_report(
        img1,
        img2,
        highlighted,
        stats,
        score,
        summary
):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    story = []

    # -----------------------------

    story.append(
        Paragraph(
            "<b><font size=20>AI Image Difference Detection Report</font></b>",
            styles["Title"]
        )
    )

    story.append(Spacer(1,20))

    story.append(
        Paragraph(
            f"<b>Similarity :</b> {stats['similarity']:.2f} %",
            styles["BodyText"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Difference :</b> {stats['difference']:.2f} %",
            styles["BodyText"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Changed Regions :</b> {stats['regions']}",
            styles["BodyText"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Changed Pixels :</b> {stats['changed_pixels']}",
            styles["BodyText"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Evaluation Marks :</b> {score}/100",
            styles["BodyText"]
        )
    )

    story.append(Spacer(1,15))

    story.append(
        Paragraph(
            "<b>AI Generated Summary</b>",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph(
            summary.replace("\n","<br/>"),
            styles["BodyText"]
        )
    )

    story.append(Spacer(1,20))

    # -----------------------------
    # Images
    # -----------------------------

    img1_path = save_temp(img1)

    img2_path = save_temp(img2)

    highlight_path = save_temp(highlighted)

    story.append(
        Paragraph(
            "<b>Reference Image</b>",
            styles["Heading2"]
        )
    )

    story.append(
        Image(
            img1_path,
            width=250,
            height=180
        )
    )

    story.append(Spacer(1,10))

    story.append(
        Paragraph(
            "<b>Comparison Image</b>",
            styles["Heading2"]
        )
    )

    story.append(
        Image(
            img2_path,
            width=250,
            height=180
        )
    )

    story.append(Spacer(1,10))

    story.append(
        Paragraph(
            "<b>Detected Changes</b>",
            styles["Heading2"]
        )
    )

    story.append(
        Image(
            highlight_path,
            width=250,
            height=180
        )
    )

    doc.build(story)

    buffer.seek(0)

    os.remove(img1_path)
    os.remove(img2_path)
    os.remove(highlight_path)

    return buffer