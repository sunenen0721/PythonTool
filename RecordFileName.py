from pathlib import Path


def extract_map_filenames(target_dir, output_file="map_list.txt"):
    """
    扫描指定目录下（不含子目录）所有的 .map 文件，提取文件名并用逗号隔开保存到 txt 中
    """
    target_path = Path(target_dir)

    if not target_path.exists():
        print(f"❌ 错误：目录 {target_dir} 不存在")
        return

    # 1. 仅扫描当前目录下的 .map 文件 (使用 glob 替代 rglob)
    map_files = list(target_path.glob("*.map"))

    if not map_files:
        print("⚠️ 警告：未找到任何 .map 文件")
        return

    # 2. 提取纯文件名（带 .map 后缀）
    # 提示：如果不需要后缀，把 file.name 改为 file.stem
    file_names = [file.stem for file in map_files]

    # 3. 用逗号拼接
    result_str = ",".join(file_names)

    # 4. 写入 txt 文件
    output_path = target_path / output_file
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(result_str)

    print(f"✅ 成功！共找到 {len(file_names)} 个 .map 文件。")
    print(f"📄 结果已保存至：{output_path.resolve()}")


if __name__ == "__main__":
    # 填入你要扫描的文件夹路径，如果是当前目录直接填 "."
    scan_directory = r"C:\Users\Administrator\Desktop\source\Data"

    extract_map_filenames(scan_directory)