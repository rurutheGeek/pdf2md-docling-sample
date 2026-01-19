import sys
import os
from pathlib import Path
from docling.document_converter import DocumentConverter

def main():
    # 引数のチェック
    if len(sys.argv) < 2:
        print("使用法: python main.py <PDFファイルパス>")
        sys.exit(1)

    input_path = sys.argv[1]

    # ファイルの存在確認
    if not os.path.exists(input_path):
        print(f"エラー: ファイルが見つかりません: {input_path}")
        sys.exit(1)

    # 拡張子の確認
    if not input_path.lower().endswith('.pdf'):
        print("エラー: PDFファイルを指定してください。")
        sys.exit(1)

    try:
        print(f"変換中: {input_path}")
        
        # Doclingコンバーターの初期化
        converter = DocumentConverter()
        
        # 変換実行
        result = converter.convert(input_path)
        
        # Markdown形式で書き出し
        markdown_content = result.document.export_to_markdown()

        # 出力ファイル名の設定（拡張子を.mdに変更）
        output_path = Path(input_path).with_suffix(".md")

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(markdown_content)

        print(f"変換成功: {output_path}")

    except Exception as e:
        print(f"エラーが発生しました: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
