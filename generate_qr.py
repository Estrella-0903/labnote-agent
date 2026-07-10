from pathlib import Path
from urllib.parse import urlparse


PUBLIC_URL = "https://YOUR-PUBLIC-LABNOTE-PROFILE-URL"

PLACEHOLDER_URL = "https://estrella-0903.github.io/labnote-agent/"
PNG_PATH = Path("assets/qr/labnote_project_qr.png")
SVG_PATH = Path("assets/qr/labnote_project_qr.svg")
MIN_PNG_SIZE = 2000


def validate_public_url(url: str) -> None:
    if url == PLACEHOLDER_URL or "YOUR-PUBLIC-LABNOTE-PROFILE-URL" in url:
        raise SystemExit("请先部署网页，并将 PUBLIC_URL 替换为真实公网地址后再生成二维码。")

    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise SystemExit("PUBLIC_URL 必须是 http 或 https 开头的真实公网地址。")

    blocked_hosts = {"localhost", "127.0.0.1", "0.0.0.0", "::1"}
    hostname = (parsed.hostname or "").lower()
    if parsed.scheme == "file" or hostname in blocked_hosts or hostname.endswith(".local"):
        raise SystemExit("不能使用 localhost、127.0.0.1、file:// 或本地文件路径生成印刷二维码。")


def build_qr(url: str):
    import qrcode

    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=20,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)
    return qr


def save_png(qr) -> None:
    from PIL import Image

    image = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    width, height = image.size
    scale = max(MIN_PNG_SIZE / width, MIN_PNG_SIZE / height, 1)

    if scale > 1:
        image = image.resize((round(width * scale), round(height * scale)), Image.Resampling.NEAREST)

    PNG_PATH.parent.mkdir(parents=True, exist_ok=True)
    image.save(PNG_PATH)


def save_svg(qr) -> None:
    import qrcode.image.svg

    SVG_PATH.parent.mkdir(parents=True, exist_ok=True)
    svg_image = qr.make_image(image_factory=qrcode.image.svg.SvgPathImage)
    svg_image.save(SVG_PATH)


def main() -> None:
    validate_public_url(PUBLIC_URL)
    qr = build_qr(PUBLIC_URL)
    save_png(qr)
    save_svg(qr)

    print("QR Code Generated Successfully")
    print(f"Target URL: {PUBLIC_URL}")
    print(f"PNG: {PNG_PATH.as_posix()}")
    print(f"SVG: {SVG_PATH.as_posix()}")


if __name__ == "__main__":
    main()
