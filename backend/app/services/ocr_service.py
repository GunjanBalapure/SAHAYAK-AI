from io import BytesIO
import os
import sys
import subprocess
from pypdf import PdfReader
import pdf2image
import numpy as np
import easyocr
import torch


def get_poppler_path():
    if sys.platform != 'win32':
        return None
    # 1. Check if pdftoppm is in path
    try:
        subprocess.run(["pdftoppm", "-v"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
        return None
    except Exception:
        pass

    # 2. Check in local poppler directory
    workspace_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    poppler_dir = os.path.join(workspace_dir, "poppler")
    if os.path.exists(poppler_dir):
        for root, dirs, files in os.walk(poppler_dir):
            if "pdftoppm.exe" in files:
                return root
    return None


class OCRService:
    _reader = None

    @classmethod
    def get_easyocr_reader(cls):
        if cls._reader is None:
            # Check if GPU is available
            gpu_available = torch.cuda.is_available()
            print(f"Initializing EasyOCR reader (GPU enabled: {gpu_available})...")
            cls._reader = easyocr.Reader(['en'], gpu=gpu_available)
        return cls._reader

    @staticmethod
    def extract_text(file_content: bytes) -> dict:
        # 1. Try to extract embedded text using pypdf
        stream = BytesIO(file_content)
        reader = PdfReader(stream)
        text_pages = []
        for page in reader.pages:
            page_text = page.extract_text() or ""
            text_pages.append(page_text.strip())
        
        text = "\n\n".join([p for p in text_pages if p])
        
        # If text is not empty and has a reasonable length, return it
        if len(text.strip()) > 50:
            print("Using embedded PDF text.")
            return {
                "text": text,
                "pages": len(text_pages),
            }
        
        # 2. Fall back to OCR using pdf2image and EasyOCR
        print("Embedded text not found or too short. Falling back to EasyOCR pipeline...")
        poppler_path = get_poppler_path()
        print(f"Using poppler_path: {poppler_path}")
        
        try:
            # Convert PDF bytes to PIL images, limiting to first 3 pages to prevent timeout
            images = pdf2image.convert_from_bytes(file_content, poppler_path=poppler_path, first_page=1, last_page=3)
        except Exception as e:
            print(f"pdf2image conversion failed: {e}")
            return {
                "text": text,
                "pages": len(text_pages),
                "error": f"pdf2image failed: {str(e)}"
            }

        
        ocr_reader = OCRService.get_easyocr_reader()
        ocr_pages = []
        for i, img in enumerate(images):
            # Convert PIL image to numpy array
            img_np = np.array(img)
            # Run EasyOCR
            results = ocr_reader.readtext(img_np, detail=0)
            page_text = "\n".join(results)
            ocr_pages.append(page_text.strip())
            
        text = "\n\n".join([p for p in ocr_pages if p])
        return {
            "text": text,
            "pages": len(images),
        }