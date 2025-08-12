import os
from PIL import Image
import pytesseract
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()
tpath = os.getenv("image")
if tpath:
    pytesseract.pytesseract.tesseract_cmd = tpath

def ocr_file(path: Path):
    img = Image.open(path)
    text = pytesseract.image_to_string(img, lang='eng+tur')  # dil paketleri kurulu olmalı
    return text

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("image", help="image path")
    parser.add_argument("--out", help="output txt file", default=None)
    args = parser.parse_args()
    txt = ocr_file(Path(args.image))
    print("---- OCR RESULT ----")
    print(txt)
    if args.out:
        Path(args.out).write_text(txt, encoding="utf-8")
        print("Saved to", args.out)
