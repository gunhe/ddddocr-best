import base64
import binascii
from typing import Optional, Union

from fastapi import HTTPException
from starlette.datastructures import UploadFile


async def decode_image(
    image: Optional[Union[UploadFile, str]], field: str = "image"
) -> bytes:
    if image is None:
        raise HTTPException(status_code=400, detail="%s must be provided" % field)

    if isinstance(image, UploadFile):
        data = await image.read()
    elif isinstance(image, str):
        try:
            if image.startswith(("data:image/", "data:application/")):
                image = image.split(",", 1)[1]
            data = base64.b64decode(image)
        except (binascii.Error, ValueError, IndexError):
            raise HTTPException(status_code=400, detail="Invalid base64 string")
    else:
        raise HTTPException(status_code=400, detail="Invalid image input")

    if not data:
        raise HTTPException(status_code=400, detail="Empty image")
    return data
