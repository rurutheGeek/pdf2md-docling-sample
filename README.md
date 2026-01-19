# pdf2md-docling-sample

[Docling](https://github.com/docling-project/docling) を使用して PDF を Markdown へ変換するサンプルコード。

## セットアップ

```bash
pip install docling

```

## 使い方

実行時に既存の出力ディレクトリがある場合は、削除して更新する。

### 画像を抽出する場合

```bash
python main.py <PDFパス>

```

* 出力: `<PDF名>_out/` 内に Markdown と抽出画像（PNG）を生成。
* 特徴: OCR を有効化し、図表を Markdown 内の適切な位置に埋め込む。

### 画像を抽出しない場合

```bash
python noimage_main.py <PDFパス>

```

* 出力: `<PDF名>.md` を生成。
* 特徴: テキストと構造の変換のみを高速に行う。

## 処理統計の出力例

```text
完了: paper.pdf
時間: 12.34s | 画像: 5個 | 出力: paper_out

```