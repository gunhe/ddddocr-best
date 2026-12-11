from typing import List, Optional, Union

import ddddocr


class OCRService:
    def __init__(self):
        self.ocr = ddddocr.DdddOcr()
        self.det = ddddocr.DdddOcr(det=True)
        self.slide = ddddocr.DdddOcr(det=False, ocr=False)

    def ocr_classification(
        self,
        image: bytes,
        probability: bool = False,
        charsets: Optional[str] = None,
        png_fix: bool = False,
    ) -> Union[str, dict]:
        if charsets:
            self.ocr.set_ranges(charsets)
        return self.ocr.classification(image, probability=probability, png_fix=png_fix)

    def slide_match(
        self, target: bytes, background: bytes, simple_target: bool = False
    ) -> List[int]:
        return self.slide.slide_match(
            target, background, simple_target=simple_target
        )

    def detection(self, image: bytes) -> List[List[int]]:
        return self.det.detection(image)


ocr_service = OCRService()

if __name__ == "__main__":
    import base64

    with open("../../examples/ocr/example.png", "rb") as f:
        image_bytes = f.read()
    result = ocr_service.ocr_classification(image_bytes, probability=False)
    print(result)