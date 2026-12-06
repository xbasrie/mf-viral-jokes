import os

TEXT = "My AI assistant is so polite it apologizes to the bug before fixing it — then charges me for the therapy."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
