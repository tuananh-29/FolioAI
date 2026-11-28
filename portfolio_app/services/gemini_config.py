import os

# Tên model Gemini dùng chung cho toàn bộ dự án.
# Đổi bằng biến môi trường GEMINI_MODEL khi Google ngừng/đổi model, không cần sửa code.
DEFAULT_GEMINI_MODEL = "gemini-3.8-flash"


def get_gemini_model() -> str:
    return os.environ.get("GEMINI_MODEL", "").strip() or DEFAULT_GEMINI_MODEL
