# 🚀 DdddOcr API

基于 FastAPI 和 DdddOcr 的 OCR API 服务。

## 系统要求

| 组件 | 版本 |
|------|------|
| Python | 3.12（直接运行时）|
| Docker | 20.10 或更高 |

## 安装和启动

```bash
git clone https://github.com/your-repo/ddddocr-best.git
cd ddddocr-best
```

使用 Docker：

```bash
docker build -t ddddocr-best .
docker run -d -p 8000:8000 --name ddddocr-best ddddocr-best
```

直接运行：

```bash
pip install -r requirements.txt
python -m src.main
```

开发模式（热重载）：

```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

修改 `src/templates/index.html` 后重新生成页面样式：

```bash
npx @tailwindcss/cli -i src/templates/tailwind.css -o src/static/app.css --minify
```

启动后访问 <http://localhost:8000/> 上传图片试用，<http://localhost:8000/docs> 查看接口文档。

## OCR 识别

`POST /api/v1/ocr`

| 参数 | 类型 | 说明 |
|------|------|------|
| `file` | File | 图片文件（与 `image` 二选一） |
| `image` | String | Base64 图片字符串（与 `file` 二选一） |
| `probability` | Boolean | 返回概率，默认 `false` |
| `charsets` | String | 字符集，可选 |
| `png_fix` | Boolean | PNG 修复，默认 `false` |

## 调用示例

Base64 方式：

```python
import base64
import requests

with open("image.jpg", "rb") as f:
    image = base64.b64encode(f.read()).decode()

r = requests.post("http://localhost:8000/api/v1/ocr", data={"image": image})
print(r.json())
```

文件上传方式：

```bash
curl -X POST http://localhost:8000/api/v1/ocr -F "file=@image.jpg"
```

## 配置

`src/config.py` 从环境变量或 `src/.env` 读取：

| 变量 | 默认值 | 说明 |
|------|--------|------|
| `APP_HOST` | `0.0.0.0` | 监听地址 |
| `APP_PORT` | `8000` | 监听端口 |
| `APP_DEBUG` | `false` | FastAPI 调试模式 |
| `API_PATH` | `/api/v1` | 接口路径前缀 |
