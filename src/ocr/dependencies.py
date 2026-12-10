from .service import OCRService, ocr_service


async def get_ocr_service() -> OCRService:
    return ocr_service
