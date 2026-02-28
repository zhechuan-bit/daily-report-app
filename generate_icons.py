"""
generate_icons.py
PWA 用アイコン生成スクリプト
需要: pip install Pillow
"""
from PIL import Image, ImageDraw, ImageFont
import os

def make_icon(size):
    img = Image.new("RGB", (size, size), color="#2E86AB")
    draw = ImageDraw.Draw(img)

    # 外枠の丸角っぽい白枠
    margin = size // 10
    draw.rounded_rectangle(
        [margin, margin, size - margin, size - margin],
        radius=size // 8,
        outline="white",
        width=max(2, size // 40)
    )

    # テキスト「日報」
    font_size = size // 4
    try:
        font = ImageFont.truetype("C:/Windows/Fonts/meiryo.ttc", font_size)
    except:
        font = ImageFont.load_default()

    text = "日報"
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text(((size - tw) / 2, (size - th) / 2 - size//16), text, fill="white", font=font)

    # 小さい「ツール」テキスト
    sub_size = size // 8
    try:
        sub_font = ImageFont.truetype("C:/Windows/Fonts/meiryo.ttc", sub_size)
    except:
        sub_font = ImageFont.load_default()

    sub = "ツール"
    sbbox = draw.textbbox((0, 0), sub, font=sub_font)
    sw = sbbox[2] - sbbox[0]
    draw.text(((size - sw) / 2, size // 2 + size // 8), sub, fill="white", font=sub_font)

    return img

for sz in [192, 512]:
    icon = make_icon(sz)
    filename = f"icon-{sz}.png"
    icon.save(filename)
    print(f"✅ 生成: {filename}")

print("\nアイコン生成完了！")
