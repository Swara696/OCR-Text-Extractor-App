import streamlit as st
import cv2
import pytesseract
import numpy as np
import re
from PIL import Image

# Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"D:\ocr_1\tesseract.exe"

# OCR config
custom_config = r'--oem 3 --psm 6'

st.set_page_config(
    page_title="OCR Text Extractor",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    .stApp {
        background:
            radial-gradient(circle at top left, rgba(212, 175, 55, 0.12), transparent 28%),
            radial-gradient(circle at top right, rgba(125, 211, 252, 0.09), transparent 26%),
            linear-gradient(180deg, #0b1020 0%, #0d1324 45%, #101827 100%);
        color: #eef2ff;
    }

    .stApp::before,
    .stApp::after {
        content: "";
        position: fixed;
        inset: auto;
        width: 22rem;
        height: 22rem;
        border-radius: 50%;
        pointer-events: none;
        filter: blur(48px);
        opacity: 0.22;
        z-index: 0;
        animation: floatGlow 12s ease-in-out infinite;
    }

    .stApp::before {
        top: -5rem;
        left: -4rem;
        background: rgba(212, 175, 55, 0.32);
    }

    .stApp::after {
        bottom: -6rem;
        right: -5rem;
        background: rgba(125, 211, 252, 0.22);
        animation-delay: -4s;
    }

    @keyframes floatGlow {
        0%, 100% { transform: translate3d(0, 0, 0) scale(1); }
        50% { transform: translate3d(0, 18px, 0) scale(1.06); }
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1280px;
        position: relative;
        z-index: 1;
    }

    .topbar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 1rem;
        margin-bottom: 1rem;
        padding: 0.9rem 1rem;
        border-radius: 20px;
        border: 1px solid rgba(148, 163, 184, 0.14);
        background: rgba(15, 23, 42, 0.52);
        box-shadow: 0 14px 40px rgba(2, 6, 23, 0.25);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
    }

    .brand-mark {
        display: inline-flex;
        align-items: center;
        gap: 0.7rem;
        color: #f8fafc;
        font-weight: 800;
        letter-spacing: -0.02em;
    }

    .brand-dot {
        width: 0.85rem;
        height: 0.85rem;
        border-radius: 50%;
        background: linear-gradient(135deg, #d4af37 0%, #7dd3fc 100%);
        box-shadow: 0 0 18px rgba(212, 175, 55, 0.45);
    }

    .topbar-meta {
        color: rgba(226, 232, 240, 0.72);
        font-size: 0.92rem;
    }

    .hero {
        text-align: center;
        padding: 0.65rem 0 1.25rem 0;
    }

    .hero-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        margin-bottom: 1rem;
        padding: 0.45rem 0.85rem;
        border-radius: 999px;
        border: 1px solid rgba(212, 175, 55, 0.20);
        background: rgba(255, 255, 255, 0.04);
        color: rgba(248, 250, 252, 0.9);
        font-size: 0.9rem;
        font-weight: 600;
        letter-spacing: 0.02em;
    }

    .hero h1 {
        margin: 0;
        font-size: clamp(2.4rem, 5vw, 3.4rem);
        font-weight: 800;
        letter-spacing: -0.04em;
        color: #f8fafc;
        text-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
        line-height: 1;
    }

    .hero h1 .accent {
        background: linear-gradient(135deg, #d4af37 0%, #f6e7b5 50%, #7dd3fc 100%);
        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
    }

    .hero p {
        margin: 0.75rem auto 0;
        max-width: 720px;
        font-size: 1rem;
        line-height: 1.7;
        color: rgba(226, 232, 240, 0.78);
    }

    .feature-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 0.9rem;
        margin: 0.1rem 0 0.95rem 0;
    }

    .feature-card {
        padding: 0.95rem 1rem;
        border-radius: 18px;
        border: 1px solid rgba(212, 175, 55, 0.12);
        background: linear-gradient(180deg, rgba(255, 255, 255, 0.035) 0%, rgba(255, 255, 255, 0.025) 100%);
        box-shadow: 0 12px 28px rgba(2, 6, 23, 0.12);
    }

    .feature-card strong {
        display: block;
        color: #fff7e6;
        margin-bottom: 0.25rem;
    }

    .feature-card span {
        color: rgba(226, 232, 240, 0.72);
        font-size: 0.9rem;
        line-height: 1.5;
    }

    .card {
        background: rgba(15, 23, 42, 0.68);
        border: 1px solid rgba(212, 175, 55, 0.14);
        border-radius: 24px;
        padding: 1.25rem;
        box-shadow: 0 18px 50px rgba(2, 6, 23, 0.30);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        height: 100%;
        transition: transform 0.22s ease, border-color 0.22s ease, box-shadow 0.22s ease;
    }

    .card:hover {
        transform: translateY(-2px);
        border-color: rgba(212, 175, 55, 0.26);
        box-shadow: 0 24px 62px rgba(2, 6, 23, 0.38);
    }

    .upload-card {
        background: linear-gradient(180deg, rgba(15, 23, 42, 0.72) 0%, rgba(15, 23, 42, 0.58) 100%);
        border: 1px solid rgba(212, 175, 55, 0.14);
        border-radius: 24px;
        padding: 1.1rem 1.25rem 0.75rem 1.25rem;
        box-shadow: 0 18px 50px rgba(2, 6, 23, 0.26);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        margin-bottom: 1rem;
    }

    .upload-eyebrow {
        color: rgba(212, 175, 55, 0.95);
        font-size: 0.88rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.12em;
        margin-bottom: 0.45rem;
    }

    .upload-copy {
        color: rgba(226, 232, 240, 0.76);
        font-size: 0.96rem;
        line-height: 1.6;
        margin: 0 0 0.8rem 0;
    }

    .chip-row {
        display: flex;
        flex-wrap: wrap;
        gap: 0.55rem;
        margin-top: 0.9rem;
    }

    .chip {
        border: 1px solid rgba(212, 175, 55, 0.14);
        background: rgba(255, 255, 255, 0.04);
        color: rgba(248, 250, 252, 0.84);
        border-radius: 999px;
        padding: 0.45rem 0.7rem;
        font-size: 0.84rem;
    }

    .result-stack {
        display: grid;
        gap: 0.85rem;
    }

    .empty-state {
        margin-top: 1rem;
        padding: 1.2rem 1.25rem;
        border-radius: 22px;
        border: 1px dashed rgba(212, 175, 55, 0.22);
        background: rgba(255, 255, 255, 0.03);
        color: rgba(226, 232, 240, 0.76);
        text-align: center;
    }

    .empty-state h3 {
        margin: 0 0 0.35rem 0;
        color: #fff7e6;
        font-size: 1.05rem;
    }

    .result-footer {
        margin-top: 0.8rem;
        font-size: 0.9rem;
        color: rgba(226, 232, 240, 0.7);
    }

    .card-title {
        font-size: 1.05rem;
        font-weight: 700;
        color: #f8fafc;
        margin: 0 0 1rem 0;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }

    .soft-note {
        color: rgba(226, 232, 240, 0.72);
        font-size: 0.95rem;
        margin-top: 0.35rem;
    }

    .stDownloadButton button,
    .stButton button {
        border-radius: 14px !important;
        border: 1px solid rgba(212, 175, 55, 0.24) !important;
        background: linear-gradient(135deg, #d4af37 0%, #8b6f3d 100%) !important;
        color: #fffaf0 !important;
        padding: 0.6rem 1rem !important;
        transition: transform 0.2s ease, box-shadow 0.2s ease, filter 0.2s ease;
        box-shadow: 0 10px 24px rgba(212, 175, 55, 0.16);
    }

    .stDownloadButton button:hover,
    .stButton button:hover {
        transform: translateY(-1px);
        filter: brightness(1.05);
        box-shadow: 0 14px 30px rgba(212, 175, 55, 0.22);
    }

    div[data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(212, 175, 55, 0.14);
        border-radius: 18px;
        padding: 0.85rem 1rem;
    }

    div[data-testid="stMetricValue"] {
        color: #fff7e6;
        font-size: 1.8rem;
    }

    div[data-testid="stMetricLabel"] {
        color: rgba(226, 232, 240, 0.8);
    }

    .stImage img {
        border-radius: 18px;
        border: 1px solid rgba(212, 175, 55, 0.14);
        box-shadow: 0 18px 42px rgba(2, 6, 23, 0.24);
    }

    .stCodeBlock {
        border-radius: 18px !important;
    }

    .stFileUploader label {
        color: #f8fafc !important;
        font-weight: 600 !important;
    }

    .stFileUploader section {
        border-radius: 20px !important;
        border: 1px dashed rgba(212, 175, 55, 0.24) !important;
        background: rgba(255, 255, 255, 0.03) !important;
        transition: border-color 0.2s ease, background 0.2s ease, transform 0.2s ease;
    }

    .stFileUploader section:hover {
        border-color: rgba(212, 175, 55, 0.48) !important;
        background: rgba(255, 255, 255, 0.05) !important;
        transform: translateY(-1px);
    }

    .stFileUploader {
        margin-top: 0.25rem;
    }

    .stTextArea textarea,
    .stTextInput input {
        border-radius: 16px !important;
    }

    .stAlert {
        border-radius: 18px !important;
        border: 1px solid rgba(148, 163, 184, 0.16) !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="topbar">
        <div class="brand-mark"><span class="brand-dot"></span> OCR Text Studio</div>
        <div class="topbar-meta">Modern extraction, cleaner output, faster review</div>
    </div>
    <div class="hero">
        <div class="hero-badge">Fast OCR workflow · polished output · one-click export</div>
        <h1>OCR Text <span class="accent">Extractor</span></h1>
        <p>Upload an image, extract text with OCR, and review the result in a polished, readable interface built for fast inspection and export.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="feature-grid">
        <div class="feature-card"><strong>Clean layout</strong><span>Balanced spacing and calm surfaces keep the interface readable and premium.</span></div>
        <div class="feature-card"><strong>Fast review</strong><span>Preview and extracted text sit side by side for quick visual checks.</span></div>
        <div class="feature-card"><strong>Easy export</strong><span>Copy-friendly code formatting and a prominent download action streamline handoff.</span></div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="upload-card">
        <div class="upload-eyebrow">Step 1</div>
        <p class="upload-copy">Drop an image below to start extraction. The app will process the file, compare OCR passes, and show the cleanest result side by side.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Upload image
uploaded_file = st.file_uploader("Choose an image", type=["png", "jpg", "jpeg"], label_visibility="collapsed")

if uploaded_file is not None:
    col_left, col_right = st.columns([1.02, 1.18], gap="large")

    with st.spinner("Processing image with OCR..."):
        # Convert to OpenCV format
        image = Image.open(uploaded_file)
        img = np.array(image)

        # ✅ HANDLE BOTH RGB + GRAYSCALE
        if len(img.shape) == 3:
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        else:
            gray = img

        # 🔥 EXTRA PREPROCESSING (better accuracy)

        # Method 1: Simple threshold
        _, thresh1 = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

        # Method 2: Adaptive threshold
        thresh2 = cv2.adaptiveThreshold(gray, 255,
                                        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                        cv2.THRESH_BINARY, 11, 2)

        # Method 3: Blur + threshold (best for many cases)
        blur = cv2.GaussianBlur(gray, (5,5), 0)
        _, thresh3 = cv2.threshold(blur, 150, 255, cv2.THRESH_BINARY)

        # Method 4: Otsu threshold (auto)
        _, thresh4 = cv2.threshold(gray, 0, 255,
                                   cv2.THRESH_BINARY + cv2.THRESH_OTSU)

        # OCR on all
        text1 = pytesseract.image_to_string(thresh1, config=custom_config)
        text2 = pytesseract.image_to_string(thresh2, config=custom_config)
        text3 = pytesseract.image_to_string(thresh3, config=custom_config)
        text4 = pytesseract.image_to_string(thresh4, config=custom_config)

        results = [text1, text2, text3, text4]

        # 🔥 SMART SCORING
        def score_text(text):
            words = text.split()
            valid_words = [w for w in words if re.match(r'^[A-Za-z]{3,}$', w)]
            return len(valid_words)

        best_text = max(results, key=score_text)

        # 🧹 CLEANING
        def clean_text(text):
            text = re.sub(r'[^A-Za-z0-9\s.,]', ' ', text)
            text = text.upper()
            text = re.sub(r'\s+', ' ', text)

            # Common OCR fixes
            text = text.replace("0", "O")
            text = text.replace("1", "I")
            text = text.replace("LOGEM", "LOREM")
            text = text.replace("KUSQUAM", "NUSQUAM")

            return text.strip()

        # ✨ FORMAT TEXT
        def format_text(text):
            sentences = text.split('.')
            return '.\n'.join(s.strip() for s in sentences if s.strip())

        final_text = format_text(clean_text(best_text))

    word_count = len(final_text.split()) if final_text else 0

    with col_left:
        st.markdown(
            """
            <div class="card">
                <div class="card-title">🖼 Uploaded Image</div>
            """,
            unsafe_allow_html=True,
        )
        st.image(img, use_container_width=True)
        st.markdown(
            "<div class='result-footer'>Preview stays fixed for quick visual comparison while the OCR output updates.</div>",
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with col_right:
        st.markdown(
            """
            <div class="card">
                <div class="card-title">📄 Extracted Text</div>
            """,
            unsafe_allow_html=True,
        )
        metric_col, spacer_col = st.columns([1, 0.35])
        with metric_col:
            st.metric("Words detected", word_count)
        with spacer_col:
            st.markdown("<div class='chip' style='margin-top: 0.25rem;'>Clean text ready</div>", unsafe_allow_html=True)
        st.success("Text extraction completed successfully.")
        st.markdown("<div class='result-stack'>", unsafe_allow_html=True)
        st.code(final_text, language="text")
        st.download_button(
            "Download extracted text",
            final_text,
            file_name="output.txt",
            mime="text/plain",
            use_container_width=True,
        )
        st.markdown(
            "<p class='soft-note'>The text block above is copy-friendly and designed for quick review or transfer into other tools.</p>",
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)
        st.markdown(
            "<div class='chip-row'><span class='chip'>Copy-friendly output</span><span class='chip'>Dark glass UI</span><span class='chip'>OCR pass comparison</span></div>",
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)
else:
    st.markdown(
        """
        <div class="empty-state">
            <h3>No image loaded yet</h3>
            <div>Upload a PNG or JPG to see the preview, detected word count, and extracted text panel.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )