# 文化祭 カードゲーム ルールページ

文化祭の出し物で使う、ブラックジャックと大富豪のルール説明ページです。
お客さんにQRコードを読み取ってもらい、スマホでルールを見てもらうために作りました。

## ページ

| ファイル | 内容 |
| --- | --- |
| `index.html` | トップページ（2つのゲームへのリンク） |
| `blackjack.html` | ブラックジャックのルール |
| `daifugo.html` | 大富豪のルール |
| `assets/style.css` | 3ページ共通のスタイル |

JavaScriptは使っていません。HTMLとCSSだけの静的サイトです。

## 公開のしかた（GitHub Pages）

1. リポジトリの **Settings** → **Pages** を開く
2. **Source** を `Deploy from a branch` にする
3. Branch を `main` / `/ (root)` にして **Save**
4. 1〜2分待つと `https://<ユーザー名>.github.io/<リポジトリ名>/` で公開される

main ブランチに push するたびに、自動で反映されます。

## 公開先URL

- トップ: https://ponzu1014.github.io/rules/
- ブラックジャック: https://ponzu1014.github.io/rules/blackjack.html
- 大富豪: https://ponzu1014.github.io/rules/daifugo.html

## QRコード

`qr/` に生成済みのPNGが入っています。そのまま印刷して使えます。

| ファイル | 内容 |
| --- | --- |
| `qr/blackjack-poster.png` | ブラックジャックの印刷用ポスター（B5 / 200dpi） |
| `qr/daifugo-poster.png` | 大富豪の印刷用ポスター（B5 / 200dpi） |
| `qr/blackjack.png` | QRコード単体 |
| `qr/daifugo.png` | QRコード単体 |

作り直したいときは、`qr/generate.py` を実行します。

```bash
pip install segno pillow
python qr/generate.py
```

用紙サイズを変えたいときは、スクリプト先頭の `PAPER` を `"B5"` か `"A4"` に書き換えてください。
レイアウトは用紙に合わせて自動で拡大・縮小されます。

URLを変えない限りQRコードは作り直す必要がないので、
ルールの文章を直すだけなら push するだけで済みます。印刷したQRもそのまま使えます。

## ルールの文章を直すとき

各ページの `<section>` が、ルールの「1．」「2．」…に対応しています。
文章を直したいときは、該当する `<section>` の中身だけを編集してください。

よく使うクラス:

| クラス | 見た目 |
| --- | --- |
| `.hl` | 黄色いマーカー線 |
| `.bust` | 赤い強調（ブラックジャックの「バースト」用） |
| `ul.dots` | 金色の丸がつく箇条書き |
| `ol.steps` | 番号つきの手順リスト |

配色を変えたいときは `assets/style.css` のいちばん上にある `:root` の変数を書き換えると、
3ページまとめて変わります。

## 当日の注意

- フォントだけGoogle Fontsから読み込んでいます。電波が悪いと端末標準のフォントで表示されますが、レイアウトは崩れません。
- 会場の電波が不安な場合は、ルール確認用に1台スマホを開いたまま置いておくと安心です。
