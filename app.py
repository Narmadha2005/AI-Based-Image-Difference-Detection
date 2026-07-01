import streamlit as st
import tempfile
import cv2
import os

from modules.pdf_converter import pdf_to_image
from modules.preprocess import preprocess_images
from modules.compare import compare_images
from modules.detect_changes import detect_changes
from modules.visualization import (
    create_overlay,
    create_heatmap,
    create_side_by_side,
    save_outputs
)
from modules.statistics import calculate_statistics
from modules.scoring import calculate_score
from modules.summarizer import generate_summary
from modules.report_generator import generate_report


# -------------------------------------------------
# Page Configuration
# -------------------------------------------------

st.set_page_config(
    page_title="AI Image Difference Detector",
    page_icon="🔍",
    layout="wide"
)


# -------------------------------------------------
# Custom UI
# -------------------------------------------------

st.markdown(
"""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #e8f1ff,
        #ffffff,
        #e8fff5
    );
}


/* Title */

h1 {
    font-size:55px !important;
    font-weight:900 !important;
    color:#0b2e59 !important;
    text-align:center;
}


h2 {
    font-size:35px !important;
    color:#12355b !important;
    font-weight:800 !important;
}


h3 {
    font-size:26px !important;
}


/* Text */

p, div {
    font-size:18px;
}


/* Sidebar */

section[data-testid="stSidebar"] {

    background:
    linear-gradient(
        180deg,
        #0f172a,
        #1d4ed8
    );
}


section[data-testid="stSidebar"] * {

    color:white !important;

}


/* Upload */

[data-testid="stFileUploader"] {

    background:white;

    padding:25px;

    border-radius:25px;

    border:3px dashed #2563eb;

    box-shadow:
    0 10px 30px rgba(0,0,0,0.12);

}


/* Button */

.stButton button {

    height:65px;

    width:100%;

    border-radius:25px;

    background:
    linear-gradient(
        90deg,
        #2563eb,
        #06b6d4
    );

    color:white;

    font-size:24px;

    font-weight:bold;

    border:none;

}


.stButton button:hover {

    transform:scale(1.03);

}


/* Cards */

[data-testid="metric-container"] {

    background:white;

    padding:25px;

    border-radius:25px;

    box-shadow:
    0px 10px 30px rgba(0,0,0,0.15);

}


/* Images */

img {

    border-radius:25px;

    box-shadow:
    0px 10px 25px rgba(0,0,0,0.18);

}


/* Alerts */

.stAlert {

    border-radius:20px;

}


/* Download */

.stDownloadButton button {

    height:60px;

    width:100%;

    border-radius:25px;

    background:
    linear-gradient(
        90deg,
        #059669,
        #22c55e
    );

    color:white;

    font-size:22px;

    font-weight:bold;

}

</style>

""",
unsafe_allow_html=True
)


# -------------------------------------------------
# Header
# -------------------------------------------------

st.markdown(
"""
<div style="
background:white;
padding:35px;
border-radius:30px;
box-shadow:0px 15px 40px rgba(0,0,0,0.15);
">

<h1>
🔍 AI-Based Image Difference Detection
</h1>

<p style="
text-align:center;
font-size:25px;
color:#334155;
">
AI Powered PDF / Image Comparison System
</p>

</div>
""",
unsafe_allow_html=True
)


st.markdown(
"""
Compare two PDF/Image files and automatically:

- Detect visual differences
- Highlight changed regions
- Calculate similarity
- Generate statistics
- Generate AI Summary
- Download PDF Report
"""
)


# -------------------------------------------------
# Sidebar
# -------------------------------------------------

with st.sidebar:

    st.header("📋 Project")

    st.success("AI Image Difference Detector")

    st.divider()

    st.write("Supported Formats")

    st.info(
"""
✔ PDF

✔ JPG

✔ PNG

✔ JPEG
"""
)

    st.divider()

    st.write("Workflow")

    st.write(
"""
1️⃣ Upload Files

2️⃣ Convert PDF

3️⃣ Preprocess

4️⃣ Compare

5️⃣ Detect Changes

6️⃣ Statistics

7️⃣ Report
"""
)


# -------------------------------------------------
# Upload
# -------------------------------------------------

st.header("📤 Upload Files")


left,right = st.columns(2)


with left:

    reference_file = st.file_uploader(
        "Reference Image / PDF",
        type=["pdf","png","jpg","jpeg"]
    )


with right:

    comparison_file = st.file_uploader(
        "Comparison Image / PDF",
        type=["pdf","png","jpg","jpeg"]
    )


st.divider()


compare = st.button(
    "🚀 Compare Images"
)



# -------------------------------------------------
# Processing
# -------------------------------------------------

if compare:


    if reference_file is None:

        st.error("Upload Reference File")
        st.stop()


    if comparison_file is None:

        st.error("Upload Comparison File")
        st.stop()



    temp_ref = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=os.path.splitext(reference_file.name)[1]
    )


    temp_cmp = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=os.path.splitext(comparison_file.name)[1]
    )


    temp_ref.write(reference_file.read())
    temp_cmp.write(comparison_file.read())


    temp_ref.close()
    temp_cmp.close()



    with st.spinner("🔍 Analysing Images..."):


        image1 = pdf_to_image(temp_ref.name)

        image2 = pdf_to_image(temp_cmp.name)



        gray1,gray2 = preprocess_images(
            image1,
            image2
        )


        similarity,diff = compare_images(
            gray1,
            gray2
        )


        highlighted,mask,contours = detect_changes(
            gray1,
            gray2,
            diff
        )


        overlay = create_overlay(
            image2,
            highlighted
        )


        heatmap = create_heatmap(mask)


        side_by_side = create_side_by_side(
            image1,
            image2
        )


        save_outputs(
            image1,
            highlighted,
            mask,
            overlay,
            heatmap
        )


    st.success("✅ Comparison Completed")


    st.header("🖼 Original Images")


    c1,c2 = st.columns(2)


    with c1:

        st.image(
            cv2.cvtColor(image1,cv2.COLOR_BGR2RGB),
            caption="Reference",
            use_container_width=True
        )


    with c2:

        st.image(
            cv2.cvtColor(image2,cv2.COLOR_BGR2RGB),
            caption="Comparison",
            use_container_width=True
        )


    st.header("📷 Side By Side")


    st.image(
        cv2.cvtColor(side_by_side,cv2.COLOR_BGR2RGB),
        use_container_width=True
    )


    st.header("🔍 Difference Detection")


    a,b = st.columns(2)


    with a:

        st.image(
            mask,
            caption="Difference Mask",
            use_container_width=True
        )


    with b:

        st.image(
            cv2.cvtColor(
                highlighted,
                cv2.COLOR_BGR2RGB
            ),
            caption="Detected Changes",
            use_container_width=True
        )


    st.header("🌡 Heatmap")


    st.image(
        cv2.cvtColor(
            heatmap,
            cv2.COLOR_BGR2RGB
        ),
        use_container_width=True
    )


    st.header("🧩 Overlay")


    st.image(
        cv2.cvtColor(
            overlay,
            cv2.COLOR_BGR2RGB
        ),
        use_container_width=True
    )



    stats = calculate_statistics(
        mask,
        contours,
        similarity
    )


    score = calculate_score(
        stats["similarity"]
    )


    summary = generate_summary(
        stats,
        score
    )


    st.header("📊 Statistics")


    m1,m2,m3,m4 = st.columns(4)


    m1.metric(
        "Similarity",
        f"{stats['similarity']:.2f}%"
    )


    m2.metric(
        "Difference",
        f"{stats['difference']:.2f}%"
    )


    m3.metric(
        "Regions",
        stats["regions"]
    )


    m4.metric(
        "Score",
        f"{score}/100"
    )


    st.header("🤖 AI Summary")


    st.success(summary)



    report = generate_report(
        image1,
        image2,
        highlighted,
        stats,
        score,
        summary
    )


    st.download_button(
        "📄 Download AI Report",
        report,
        "AI_Image_Difference_Report.pdf",
        "application/pdf"
    )


    try:
        os.remove(temp_ref.name)
        os.remove(temp_cmp.name)

    except:
        pass