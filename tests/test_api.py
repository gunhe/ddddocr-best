import asyncio
import base64

from httpx import ASGITransport, AsyncClient

from src.config import settings
from src.main import app
from src.ocr.dependencies import get_ocr_service

API = settings.API_PATH


class FakeOCRService:
    def ocr_classification(self, image, probability=False, charsets=None, png_fix=False):
        return "abcd"

    def slide_match(self, target, background, simple_target=False):
        return [1, 2, 3, 4]

    def detection(self, image):
        return [[1, 2, 3, 4, 5, 6]]


async def fake_service():
    return FakeOCRService()


app.dependency_overrides[get_ocr_service] = fake_service


def request(method: str, url: str, **kwargs):
    async def run():
        async with AsyncClient(
            transport=ASGITransport(app=app), base_url="http://test"
        ) as client:
            return await client.request(method, url, **kwargs)

    return asyncio.run(run())


def post(url: str, **kwargs):
    return request("POST", url, **kwargs)


def test_demo_page():
    response = request("GET", "/")

    assert response.status_code == 200
    assert "DdddOcr Demo" in response.text


def test_demo_css():
    response = request("GET", "/static/app.css")

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/css")


def b64(data: bytes) -> str:
    return base64.b64encode(data).decode()


def test_ocr_base64():
    response = post(f"{API}/ocr", data={"image": b64(b"fake-image")})

    assert response.json() == {"code": 200, "message": "Success", "data": "abcd"}


def test_ocr_file_upload():
    response = post(
        f"{API}/ocr", files={"file": ("image.png", b"fake-image", "image/png")}
    )

    assert response.json() == {"code": 200, "message": "Success", "data": "abcd"}


def test_ocr_missing_input():
    response = post(f"{API}/ocr", data={})

    assert response.json()["code"] == 400


def test_ocr_invalid_base64():
    response = post(f"{API}/ocr", data={"image": "%%%"})

    assert response.json()["code"] == 400


def test_slide_match_requires_both_images():
    response = post(
        f"{API}/slide_match", data={"target": b64(b"target")}
    )

    assert response.json() == {
        "code": 400,
        "message": "background must be provided",
        "data": None,
    }


def test_slide_match():
    response = post(
        f"{API}/slide_match",
        data={"target": b64(b"target"), "background": b64(b"background")},
    )

    assert response.json()["data"] == [1, 2, 3, 4]


def test_detection():
    response = post(
        f"{API}/detection", data={"image": "data:image/png;base64," + b64(b"image")}
    )

    assert response.json()["data"] == [[1, 2, 3, 4, 5, 6]]
