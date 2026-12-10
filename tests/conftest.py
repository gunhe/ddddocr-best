import sys
import types


class FakeDdddOcr:
    def __init__(self, *args, **kwargs):
        pass

    def classification(self, image, probability=False, png_fix=False):
        return ""

    def set_ranges(self, charsets):
        pass

    def slide_match(self, target, background, simple_target=False):
        return []

    def detection(self, image):
        return []


# 单元测试不加载 ONNX 模型，用最小桩替代
fake_ddddocr = types.ModuleType("ddddocr")
fake_ddddocr.DdddOcr = FakeDdddOcr
sys.modules["ddddocr"] = fake_ddddocr
