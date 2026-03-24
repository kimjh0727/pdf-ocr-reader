import sys
import numpy as np
from pathlib import Path
from pdf2image import convert_from_path
import easyocr


def ocr_pdf(pdf_path: str) -> str:
    pdf_path = Path(pdf_path)
    if not pdf_path.exists():
        raise FileNotFoundError(f"파일을 찾을 수 없습니다: {pdf_path}")

    print(f"PDF 변환 중: {pdf_path.name}")
    images = convert_from_path(str(pdf_path), dpi=300)
    print(f"총 {len(images)} 페이지")

    reader = easyocr.Reader(["ko", "en"], gpu=False)

    full_text = []
    for i, image in enumerate(images, 1):
        print(f"OCR 처리 중... ({i}/{len(images)} 페이지)")
        results = reader.readtext(np.array(image), detail=0, paragraph=True)
        page_text = "\n".join(results)
        full_text.append(f"--- 페이지 {i} ---\n{page_text}")

    return "\n\n".join(full_text)


def main():
    if len(sys.argv) < 2:
        # 인수 없으면 resources 폴더의 첫 번째 PDF 사용
        resources = Path("resources")
        pdfs = list(resources.glob("*.pdf"))
        if not pdfs:
            print("사용법: uv run main.py <pdf_파일_경로>")
            sys.exit(1)
        pdf_path = pdfs[0]
    else:
        pdf_path = Path(sys.argv[1])

    text = ocr_pdf(str(pdf_path))

    output_path = Path(pdf_path).with_suffix(".txt")
    output_path.write_text(text, encoding="utf-8")

    print(f"\n결과 저장: {output_path}")
    print("\n===== 추출된 텍스트 =====")
    print(text)


if __name__ == "__main__":
    main()
