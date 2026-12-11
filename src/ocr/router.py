from typing import Optional

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile

from .dependencies import get_ocr_service
from .schemas import APIResponse
from .service import OCRService
from .utils import decode_image

router = APIRouter(tags=["ocr"])


def _error_response(exc: Exception) -> APIResponse:
    if isinstance(exc, HTTPException):
        return APIResponse(code=exc.status_code, message=str(exc.detail))
    return APIResponse(code=500, message=str(exc))


@router.post(
    "/ocr",
    response_model=APIResponse,
    summary="文字识别",
    description="识别单行图片中的文字，支持文件上传或 Base64 输入。",
)
async def ocr_endpoint(
    file: Optional[UploadFile] = File(None),
    image: Optional[str] = Form(None),
    probability: bool = Form(False),
    charsets: Optional[str] = Form(None),
    png_fix: bool = Form(False),
    service: OCRService = Depends(get_ocr_service),
):
    try:
        image_bytes = await decode_image(file or image)
        result = service.ocr_classification(
            image_bytes, probability, charsets, png_fix
        )
        return APIResponse(code=200, message="Success", data=result)
    except Exception as exc:
        return _error_response(exc)


@router.post(
    "/slide_match",
    response_model=APIResponse,
    summary="滑块匹配",
    description="在背景图中定位滑块图，返回匹配位置和置信度。",
)
async def slide_match_endpoint(
    target_file: Optional[UploadFile] = File(None),
    background_file: Optional[UploadFile] = File(None),
    target: Optional[str] = Form(None),
    background: Optional[str] = Form(None),
    simple_target: bool = Form(False),
    service: OCRService = Depends(get_ocr_service),
):
    try:
        target_bytes = await decode_image(target_file or target, "target")
        background_bytes = await decode_image(
            background_file or background, "background"
        )
        result = service.slide_match(target_bytes, background_bytes, simple_target)
        return APIResponse(code=200, message="Success", data=result)
    except Exception as exc:
        return _error_response(exc)


@router.post(
    "/detection",
    response_model=APIResponse,
    summary="目标检测",
    description="检测图片中的目标区域，返回边界框坐标列表。",
)
async def detection_endpoint(
    file: Optional[UploadFile] = File(None),
    image: Optional[str] = Form(None),
    service: OCRService = Depends(get_ocr_service),
):
    try:
        image_bytes = await decode_image(file or image)
        return APIResponse(
            code=200, message="Success", data=service.detection(image_bytes)
        )
    except Exception as exc:
        return _error_response(exc)
