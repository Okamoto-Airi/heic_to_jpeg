# 必要なライブラリのインストール:
# ターミナルまたはコマンドプロンプトで以下を実行してください:
# pip install Pillow pillow-heif

import os
from PIL import Image
from pillow_heif import register_heif_opener

# PillowにHEIF/HEICファイルの読み込みサポートを追加
register_heif_opener()


def convert_heic_to_image(input_path, output_dir, output_format="JPEG"):
    """
    HEIC画像を読み込み、指定されたフォルダに指定されたフォーマットで保存します。
    """
    # 出力先のフォルダが存在しない場合は作成
    os.makedirs(output_dir, exist_ok=True)

    # ファイル名のみを取得し、拡張子を外す
    base_name = os.path.basename(input_path)
    name_without_ext = os.path.splitext(base_name)[0]

    # 出力ファイルの拡張子とパスを決定
    ext = ".jpg" if output_format.upper() == "JPEG" else f".{output_format.lower()}"
    output_path = os.path.join(output_dir, f"{name_without_ext}{ext}")

    try:
        # 画像を開く
        image = Image.open(input_path)

        # JPEGの場合、RGBA（透過あり）だとエラーになるためRGBに変換
        if output_format.upper() == "JPEG" and image.mode in ("RGBA", "P"):
            image = image.convert("RGB")

        # 画像を保存
        image.save(output_path, format=output_format)
        print(f"成功: {input_path} -> {output_path}")

    except Exception as e:
        print(f"エラー ({input_path}): {e}")


if __name__ == "__main__":
    # --- 1つのファイルを変換する例 ---
    # input_file = "sample.heic"
    # output_folder = "converted_images"
    # if os.path.exists(input_file):
    #     convert_heic_to_image(input_file, output_folder, "JPEG") # PNGにする場合は "PNG" を指定

    # --- フォルダ内の全てのHEICファイルを一括変換する例 ---
    target_dir = "."  # 変換元のHEIC画像があるフォルダ
    output_dir = "converted_images"  # 変換後の画像を保存する別フォルダ

    print(f"変換を開始します... (出力先: {output_dir}/)")
    for filename in os.listdir(target_dir):
        if filename.lower().endswith((".heic", ".heif")):
            file_path = os.path.join(target_dir, filename)
            convert_heic_to_image(file_path, output_dir, output_format="JPEG")

    print("変換処理が完了しました。")
