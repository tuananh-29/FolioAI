"""AI Assistant: gọi Gemini thật để viết lại Headline / Bio hoặc trả lời tự do.

Nếu chưa cấu hình GEMINI_API_KEY, ném AssistantUnavailable để giao diện báo rõ
cho người dùng (không trả nội dung giả).
"""
import os

from portfolio_app.models import Portfolio
from .gemini_config import get_gemini_model


class AssistantUnavailable(Exception):
    pass


MODES = {
    "headline": "Viết lại headline portfolio (1 dòng, tối đa 90 ký tự, giàu từ khóa).",
    "bio": "Viết lại phần giới thiệu bản thân (60-90 từ, ngôi thứ nhất, có số liệu nếu có).",
    "free": "Trả lời yêu cầu của người dùng về portfolio của họ.",
}


def run_assistant(portfolio: Portfolio, prompt: str, mode: str = "free") -> str:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise AssistantUnavailable("Chưa cấu hình GEMINI_API_KEY nên AI Assistant chưa thể trả lời.")

    mode = mode if mode in MODES else "free"
    skills = ", ".join(portfolio.skills.values_list("name", flat=True)) or "chưa có"
    projects = "; ".join(portfolio.projects.values_list("title", flat=True)) or "chưa có"
    context = (
        f"Headline hiện tại: {portfolio.headline}\n"
        f"Bio hiện tại: {portfolio.bio}\n"
        f"Kỹ năng: {skills}\n"
        f"Dự án: {projects}\n"
    )
    instruction = (
        "Bạn là trợ lý viết portfolio cho lập trình viên. Trả lời bằng tiếng Việt, "
        "chỉ đưa ra nội dung kết quả, không giải thích dài dòng.\n"
        f"Nhiệm vụ: {MODES[mode]}\n\nHồ sơ:\n{context}\nYêu cầu của người dùng: {prompt}"
    )
    try:
        from google import genai
        from google.genai import types

        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=get_gemini_model(),
            contents=instruction,
            config=types.GenerateContentConfig(temperature=0.5),
        )
        return (response.text or "").strip()
    except Exception as exc:  # lỗi mạng, quota, key sai...
        raise AssistantUnavailable(f"Gọi Gemini thất bại: {exc}") from exc
