import pathlib

import customtkinter as ctk

ctk.set_appearance_mode("dark")   # dark / light / system
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("400x300")
app.title("批量重命名工具")
# txt 文件创建在脚本所在目录
BASE_DIR = pathlib.Path(__file__).parent
FILE_PATH = BASE_DIR / "test.txt"

def oninput_text():
    dialog = ctk.CTkInputDialog(text="请输入文件内容：", title="创建文件")
    result = dialog.get_input()  # 点击确认返回输入内容，点击取消返回 None
    if result:
        FILE_PATH.write_text(result, encoding="utf-8")
        status_label.configure(text=f"✅ 已创建 {FILE_PATH.name}")
        print(f"输入文本：{result}，创建文件成功 -> {FILE_PATH}")
    else:
        print("用户点击取消或未输入文本，未创建文件")

def oncreate_file():
    FILE_PATH.write_text("", encoding="utf-8")
    status_label.configure(text=f"✅ 已创建空白 {FILE_PATH.name}")
    print(f"已创建空白文件 -> {FILE_PATH}")


status_label = ctk.CTkLabel(app, text="点击「打开输入框」输入内容，确认后创建 txt 文件")
status_label.pack(pady=10)

ctk.CTkButton(app, text="打开输入框", command=oninput_text).pack(expand=True)
ctk.CTkButton(app, text="创建文件", command=oncreate_file).pack(pady=10)

app.mainloop()
