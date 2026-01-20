import sys
import time
import shutil
from pathlib import Path
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions, TableFormerMode
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling_core.types.doc import ImageRefMode, PictureItem

def main():
    if len(sys.argv) < 2:
        sys.exit("Usage: python main.py <PDF_PATH>")

    pdf_path = Path(sys.argv[1])
    doc_stem = pdf_path.stem
    out_dir = pdf_path.parent / f"{doc_stem}_out"
    
    # ディレクトリ初期化
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)

    opts = PdfPipelineOptions()
    opts.do_ocr = True
    opts.images_scale = 2.0
    opts.generate_picture_images = True
    opts.table_structure_options.mode = TableFormerMode.ACCURATE

    converter = DocumentConverter(
        format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=opts)}
    )

    try:
        start_ts = time.time()
        result = converter.convert(pdf_path)
        
        img_count = 0
        for item, _ in result.document.iterate_items():
            if isinstance(item, PictureItem):
                img_count += 1
                img_name = f"fig_{img_count}.png"
                img_path = out_dir / img_name
                
                # 画像の保存
                item.image.pil_image.save(img_path, "PNG")
                
                # 'url' ではなく 'uri' を使用して、Markdown上の参照パスを指定
                item.image.uri = img_name

        # REFERENCED モードで画像ファイルへのリンクとして出力
        md_content = result.document.export_to_markdown(image_mode=ImageRefMode.REFERENCED)
        (out_dir / f"{doc_stem}.md").write_text(md_content, encoding="utf-8")

        print(f"完了: {pdf_path.name}")
        print(f"時間: {time.time() - start_ts:.2f}s | 画像: {img_count}個 | 出力: {out_dir}")

    except Exception as e:
        sys.exit(f"Error: {e}")

if __name__ == "__main__":
    main()