import os

# ================= 配置区域 =================
# 1. 目标文件夹路径 (请修改为你自己的路径)
TARGET_DIR = r"C:\Users\Administrator\Desktop\source"

# 2. 操作模式选择:
# "replace"  : 查找并替换
# "prefix"   : 添加前缀
# "suffix"   : 添加后缀
# "sequence" : 按序号重命名 (如 img_001.png)
MODE = "replace"

# 3. 具体参数配置
SEARCH_TEXT = "old_name"  # 查找的内容 (用于 replace 模式)
REPLACE_TEXT = "new_name"  # 替换的内容 (用于 replace 模式)
ADD_TEXT = "瓦片_"  # 要添加的前缀或后缀 (用于 prefix/suffix 模式)
EXTENSION_FILTER = ".png"  # 只处理特定后缀的文件，如 ".png", ".txt"，留空 "" 则处理所有文件

# 4. 安全开关：True 为预览模式(只打印不修改)，确认无误后改为 False 执行修改
DRY_RUN = True


# ===========================================

def batch_rename():
    if not os.path.exists(TARGET_DIR):
        print(f"❌ 错误：路径不存在 -> {TARGET_DIR}")
        return

    # 获取目录下所有文件
    files = [f for f in os.listdir(TARGET_DIR) if os.path.isfile(os.path.join(TARGET_DIR, f))]

    # 过滤后缀
    if EXTENSION_FILTER:
        files = [f for f in files if f.lower().endswith(EXTENSION_FILTER.lower())]

    if not files:
        print("⚠️ 该目录下没有找到符合条件的文件。")
        return

    print(f"📂 正在处理目录: {TARGET_DIR}")
    print(f"📄 共找到 {len(files)} 个文件，当前模式: {MODE} {'(预览模式)' if DRY_RUN else '(执行模式)'}")
    print("-" * 50)

    success_count = 0

    for index, old_name in enumerate(files, start=1):
        name, ext = os.path.splitext(old_name)
        new_name = old_name  # 默认不变

        # --- 执行不同的重命名逻辑 ---
        if MODE == "replace":
            if SEARCH_TEXT in name:
                new_name = name.replace(SEARCH_TEXT, REPLACE_TEXT) + ext

        elif MODE == "prefix":
            new_name = f"{ADD_TEXT}{name}{ext}"

        elif MODE == "suffix":
            new_name = f"{name}{ADD_TEXT}{ext}"

        elif MODE == "sequence":
            # 格式化序号，例如 001, 002...
            new_name = f"{ADD_TEXT}{index:03d}{ext}"

        # --- 执行重命名 ---
        if new_name != old_name:
            old_path = os.path.join(TARGET_DIR, old_name)
            new_path = os.path.join(TARGET_DIR, new_name)

            # 检查目标文件名是否已存在
            if os.path.exists(new_path):
                print(f"⚠️ 跳过: '{old_name}' -> '{new_name}' (目标文件已存在)")
                continue

            if DRY_RUN:
                print(f"[预览] {old_name}  ==>  {new_name}")
            else:
                try:
                    os.rename(old_path, new_path)
                    print(f"✅ 成功: {old_name}  ->  {new_name}")
                    success_count += 1
                except Exception as e:
                    print(f"❌ 失败: {old_name} (错误: {e})")

    print("-" * 50)
    if DRY_RUN:
        print("👀 预览结束。如果结果符合预期，请将代码中的 DRY_RUN 改为 False 后重新运行。")
    else:
        print(f"🎉 全部完成！共成功重命名 {success_count} 个文件。")


if __name__ == "__main__":
    batch_rename()