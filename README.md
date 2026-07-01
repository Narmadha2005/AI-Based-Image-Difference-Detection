# 🔍 AI-Based Image Difference Detection

An AI-powered web application that compares two images or PDF documents, detects visual differences, highlights changed regions, calculates similarity and difference percentages, generates an AI summary, and provides a downloadable PDF report.

---

## 📌 Features

- 📤 Upload two Images or PDF files
- 📄 Automatic PDF to Image conversion
- 🖼 Image preprocessing
- 🔍 Structural Similarity (SSIM) based image comparison
- 📌 Difference detection with bounding boxes
- 🌡 Heatmap generation
- 🎨 Overlay visualization
- 📊 Difference statistics
- 🎯 Automatic scoring system
- 🤖 AI-generated summary using Google Gemini
- 📑 Downloadable PDF report
- 🌐 Interactive Streamlit web interface

---

## 🛠 Technologies Used

- Python
- Streamlit
- OpenCV
- NumPy
- Pillow (PIL)
- Matplotlib
- Scikit-Image
- PyMuPDF
- ReportLab
- Google Generative AI (Gemini)
- Pandas

---

## 🧠 Algorithms Used

### 1. Structural Similarity Index (SSIM)
Compares two images and computes a similarity score while generating a difference map.

### 2. Image Preprocessing
- Resize images
- Convert to grayscale
- Noise reduction

### 3. Thresholding
Converts the difference map into a binary mask to separate changed and unchanged pixels.

### 4. Contour Detection
Uses OpenCV to identify changed regions and draw bounding boxes.

### 5. Heatmap Generation
Creates a color visualization of detected changes.

### 6. Overlay Generation
Blends the highlighted image with the original image for easy visualization.

### 7. AI Summary
Google Gemini generates a natural-language explanation of the comparison results.

---

## 📂 Project Structure

```
AI_Image_Difference_Detector/
│
├── assets/
├── config/
├── data/
│   ├── sample_images/
│   ├── uploads/
│
├── docs/
├── modules/
│   ├── align.py
│   ├── compare.py
│   ├── detect_changes.py
│   ├── pdf_converter.py
│   ├── preprocess.py
│   ├── report_generator.py
│   ├── scoring.py
│   ├── statistics.py
│   ├── summarizer.py
│   └── visualization.py
│
├── outputs/
├── prompts/
├── tests/
├── utils/
│
├── app.py
├── requirements.txt
└── README.md
```

---

## ⚙ Workflow

```
Upload Image/PDF
        │
        ▼
PDF Conversion (PyMuPDF)
        │
        ▼
Image Preprocessing (OpenCV)
        │
        ▼
SSIM Comparison
        │
        ▼
Difference Map
        │
        ▼
Thresholding
        │
        ▼
Contour Detection
        │
        ▼
Bounding Boxes
        │
        ├──────────────┐
        ▼              ▼
Heatmap         Overlay Image
        │              │
        └──────┬───────┘
               ▼
Difference Statistics
               │
               ▼
Score Calculation
               │
               ▼
AI Summary (Gemini)
               │
               ▼
PDF Report
               │
               ▼
Streamlit Interface
```

---

## 📊 Output

The application provides:

- Similarity Percentage
- Difference Percentage
- Changed Regions Count
- Difference Mask
- Heatmap
- Overlay Image
- Highlighted Image
- AI Summary
- Evaluation Score
- Downloadable PDF Report

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/Narmadha2005/AI-Based-Image-Difference-Detection.git
```

Move into the project folder:

```bash
cd AI-Based-Image-Difference-Detection
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶ Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at:

```
http://localhost:8501
```

---

## 📦 Requirements

```
streamlit
opencv-python
numpy
pillow
matplotlib
scikit-image
PyMuPDF
reportlab
google-generativeai
pandas
```

---

## 📸 Screenshots

Add screenshots of:

- Upload Page
- Difference Detection
- Heatmap
- Overlay
- Statistics
- AI Summary
- PDF Report

---

## 🎯 Future Enhancements

- Multi-page PDF comparison
- OCR-based text comparison
- Deep Learning-based change detection
- Cloud deployment
- Batch comparison
- Interactive dashboard
- Real-time document comparison

---

## 👩‍💻 Author

**Narmadha**

AI-Based Image Difference Detection Project

---

## 📄 License

This project is developed for educational and research purposes.
