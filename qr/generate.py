#!/usr/bin/env python3
"""
QRコードと印刷用ポスターを作るスクリプト。

使い方:
    pip install segno pillow
    python qr/generate.py

qr/ フォルダに次の4つのPNGができます。

    blackjack.png         QRコード単体
    blackjack-poster.png  印刷用ポスター
    daifugo.png
    daifugo-poster.png

用紙サイズを変えたいときは PAPER を "B5" か "A4" に書き換えてください。
"""

from pathlib import Path
import segno
from PIL import Image, ImageDraw, ImageFont

# ★ 公開先のURL（末尾のスラッシュは不要）
BASE_URL = "https://ponzu1014.github.io/rules"

# ★ 用紙サイズと解像度
PAPER = "B5"
DPI = 200
PAPER_MM = {
    "A4": (210, 297),
    "B5": (182, 257),   # JIS B5（日本の一般的なB5）
}

GAMES = [
    {"slug": "blackjack", "page": "blackjack.html", "title": "ブラックジャック"},
    {"slug": "daifugo",   "page": "daifugo.html",   "title": "大 富 豪"},
]

# 配色（assets/style.css と合わせてあります）
FELT = (15, 61, 46)
GOLD = (196, 160, 82)
CREAM = (247, 243, 232)

OUT = Path(__file__).parent

# フォント（Windowsの場合は下のコメント側に書き換えてください）
F_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
F_BLACK = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"
F_MED = "/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc"
# F_BOLD = F_BLACK = F_MED = "C:/Windows/Fonts/meiryob.ttc"

# 用紙の画素数を求める
mm_w, mm_h = PAPER_MM[PAPER]
W = round(mm_w / 25.4 * DPI)
H = round(mm_h / 25.4 * DPI)

# レイアウトはA4・200dpi（1654px幅）を基準に作ってあるので、
# 用紙が変わったぶんだけ全体を拡大・縮小する
S = W / 1654


def px(v: float) -> int:
    """基準デザインの寸法を、いまの用紙サイズに合わせて変換する"""
    return round(v * S)


def make_qr(url: str, path: Path) -> None:
    """QRコード単体のPNGを作る（誤り訂正レベルH = 約30%まで復元可能）"""
    segno.make(url, error="h").save(
        str(path), scale=16, border=3, dark="#0f3d2e", light="white"
    )


def make_poster(qr_path: Path, title: str, out_path: Path) -> None:
    """印刷用ポスターを作る"""
    sheet = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(sheet)

    f_title = ImageFont.truetype(F_BLACK, px(118 if len(title) <= 5 else 104))
    f_sub = ImageFont.truetype(F_BOLD, px(52))
    f_cap = ImageFont.truetype(F_BOLD, px(56))
    f_small = ImageFont.truetype(F_MED, px(42))
    f_suit = ImageFont.truetype(F_BOLD, px(64))

    def center(y, text, font, fill):
        """テキストの上端を y に合わせて中央寄せで描く。描いたあとの下端を返す"""
        bb = d.textbbox((0, 0), text, font=font)
        d.text(((W - (bb[2] - bb[0])) / 2 - bb[0], y - bb[1]), text, font=font, fill=fill)
        return y + (bb[3] - bb[1])

    # 上の緑の帯
    d.rectangle([0, 0, W, px(430)], fill=FELT)
    y = center(px(56), "♠  ♥  ♦  ♣", f_suit, GOLD) + px(42)
    y = center(y, title, f_title, CREAM) + px(34)
    center(y, "ル ー ル 説 明", f_sub, GOLD)

    # QRコード
    qs = px(980)
    qr_img = Image.open(qr_path).convert("RGB").resize((qs, qs), Image.NEAREST)
    qx, qy = (W - qs) // 2, px(700)
    d.rectangle([qx - px(44), qy - px(44), qx + qs + px(44), qy + qs + px(44)],
                outline=GOLD, width=max(3, px(5)))
    sheet.paste(qr_img, (qx, qy))

    # 案内文
    y = center(qy + qs + px(150), "スマホのカメラで読み取ってください", f_cap, FELT) + px(44)
    center(y, "ルールがそのままスマホで見られます", f_small, (120, 120, 120))

    # 下の緑の帯
    d.rectangle([0, H - px(130), W, H], fill=FELT)
    center(H - px(95), "♠  ♥  ♦  ♣", f_suit, GOLD)

    sheet.save(out_path, dpi=(DPI, DPI))


def main() -> None:
    print(f"用紙: {PAPER}（{mm_w}×{mm_h}mm / {DPI}dpi / {W}×{H}px）")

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
