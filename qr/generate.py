#!/usr/bin/env python3
"""
QRコードと印刷用ポスターを作るスクリプト。

使い方:
    pip install segno pillow
    python qr/generate.py

BASE_URL を公開先のURLに書き換えてから実行してください。
qr/ フォルダに次の4つのPNGができます。

    blackjack.png         QRコード単体
    blackjack-poster.png  A4の印刷用ポスター
    daifugo.png
    daifugo-poster.png
"""

from pathlib import Path
import segno
from PIL import Image, ImageDraw, ImageFont

# ★ GitHub Pages のURLに書き換える（末尾のスラッシュは不要）
BASE_URL = "https://ponzu1014.github.io/rules"

GAMES = [
    {"slug": "blackjack", "page": "blackjack.html", "title": "ブラックジャック"},
    {"slug": "daifugo",   "page": "daifugo.html",   "title": "大 富 豪"},
]

# 配色（assets/style.css と合わせてあります）
FELT = (15, 61, 46)
GOLD = (196, 160, 82)
CREAM = (247, 243, 232)

# A4縦 / 200dpi
W, H = 1654, 2339

OUT = Path(__file__).parent

# フォント（Windowsの場合は下のコメント側に書き換えてください）
F_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
F_BLACK = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"
F_MED = "/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc"
# F_BOLD = F_BLACK = F_MED = "C:/Windows/Fonts/meiryob.ttc"


def make_qr(url: str, path: Path) -> None:
    """QRコード単体のPNGを作る（誤り訂正レベルH = 約30%まで復元可能）"""
    segno.make(url, error="h").save(
        str(path), scale=16, border=3, dark="#0f3d2e", light="white"
    )


def make_poster(qr_path: Path, title: str, out_path: Path) -> None:
    """A4の印刷用ポスターを作る"""
    sheet = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(sheet)

    f_title = ImageFont.truetype(F_BLACK, 118 if len(title) <= 5 else 104)
    f_sub = ImageFont.truetype(F_BOLD, 52)
    f_cap = ImageFont.truetype(F_BOLD, 56)
    f_small = ImageFont.truetype(F_MED, 42)
    f_suit = ImageFont.truetype(F_BOLD, 64)

    def center(y, text, font, fill):
        """テキストの上端を y に合わせて中央寄せで描く。描いたあとの下端を返す"""
        bb = d.textbbox((0, 0), text, font=font)
        d.text(((W - (bb[2] - bb[0])) / 2 - bb[0], y - bb[1]), text, font=font, fill=fill)
        return y + (bb[3] - bb[1])

    # 上の緑の帯
    d.rectangle([0, 0, W, 430], fill=FELT)
    y = center(56, "♠  ♥  ♦  ♣", f_suit, GOLD) + 42
    y = center(y, title, f_title, CREAM) + 34
    center(y, "ル ー ル 説 明", f_sub, GOLD)

    # QRコード
    qr_img = Image.open(qr_path).convert("RGB").resize((980, 980), Image.NEAREST)
    qx, qy = (W - 980) // 2, 700
    d.rectangle([qx - 44, qy - 44, qx + 980 + 44, qy + 980 + 44], outline=GOLD, width=5)
    sheet.paste(qr_img, (qx, qy))

    # 案内文
    y = center(qy + 980 + 150, "スマホのカメラで読み取ってください", f_cap, FELT) + 44
    center(y, "ルールがそのままスマホで見られます", f_small, (120, 120, 120))

    # 下の緑の帯
    d.rectangle([0, H - 130, W, H], fill=FELT)
    center(H - 95, "♠  ♥  ♦  ♣", f_suit, GOLD)

    sheet.save(out_path, dpi=(200, 200))


def main() -> None:
    if "REPO_NAME" in BASE_URL:
        print("!! BASE_URL を公開先のURLに書き換えてから実行してください")
        return

    for g in GAMES:
        url = f"{BASE_URL}/{g['page']}"
        qr_path = OUT / f"{g['slug']}.png"
        poster_path = OUT / f"{g['slug']}-poster.png"

        make_qr(url, qr_path)
        make_poster(qr_path, g["title"], poster_path)
        print(f"{g['slug']}: {url}")
        print(f"  -> {qr_path.name} / {poster_path.name}")


if __name__ == "__main__":
    main()
