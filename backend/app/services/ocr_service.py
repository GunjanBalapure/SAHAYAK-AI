from io import BytesIO
import os
import sys
import subprocess
from pypdf import PdfReader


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
            try:
                import torch
                import easyocr
                gpu_available = torch.cuda.is_available()
                print(f"Initializing EasyOCR reader (GPU enabled: {gpu_available})...")
                cls._reader = easyocr.Reader(['en'], gpu=gpu_available)
            except Exception as e:
                print(f"EasyOCR initialization warning: {e}")
                return None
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
        if len(text.strip()) > 30:
            print("Using embedded PDF text.")
            return {
                "text": text,
                "pages": len(text_pages),
            }
        
        # 2. Fall back to OCR using pdf2image and EasyOCR if available
        print("Embedded text not found or too short. Attempting EasyOCR fallback...")
        poppler_path = get_poppler_path()
        
        try:
            import pdf2image
            import numpy as np
            images = pdf2image.convert_from_bytes(file_content, poppler_path=poppler_path, first_page=1, last_page=3)
            
            ocr_reader = OCRService.get_easyocr_reader()
            if ocr_reader is None:
                return {
                    "text": text,
                    "pages": len(text_pages),
                    "warning": "OCR engine not available; returned embedded text."
                }

            ocr_pages = []
            for img in images:
                img_np = np.array(img)
                results = ocr_reader.readtext(img_np, detail=0)
                page_text = "\n".join(results)
                ocr_pages.append(page_text.strip())
                
            text = "\n\n".join([p for p in ocr_pages if p])
            return {
                "text": text,
                "pages": len(images),
            }
        except Exception as e:
            print(f"OCR image conversion fallback failed: {e}")
            return {
                "text": text,
                "pages": len(text_pages),
                "error": f"OCR fallback skipped: {str(e)}"
            }