# 🔥 OCR Text Extractor App

An advanced OCR (Optical Character Recognition) application that extracts text from images using multiple preprocessing techniques and presents results through an interactive web UI.

---

## 🚀 Features

✅ Upload images (PNG, JPG, JPEG)  
✅ Multiple preprocessing techniques:
- Thresholding
- Adaptive Thresholding
- Otsu Thresholding
- Gaussian Blur  

✅ Contrast enhancement using CLAHE (for low-light images)  
✅ Automatic best-result selection using scoring algorithm  
✅ Handles both RGB and grayscale images  
✅ Clean & formatted text output  
✅ Download extracted text as a file  
✅ Interactive UI built with Streamlit  

---

## 🛠 Tech Stack

- Python  
- OpenCV  
- Tesseract OCR  
- Streamlit  
- NumPy  

---

## 🧠 How It Works

1. Image is uploaded through UI  
2. Multiple preprocessing techniques are applied  
3. OCR is performed on each processed image  
4. Best result is selected using a scoring function  
5. Output is cleaned and formatted for readability  

---


---

## ▶️ Run Locally

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/OCR-Text-Extractor-App.git

# Navigate to project folder
cd OCR-Text-Extractor-App

# Install dependencies
pip install -r requirements.txt

# Run the app
python -m streamlit run app.py
