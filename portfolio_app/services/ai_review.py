import os
from pydantic import BaseModel, Field
from portfolio_app.models import Portfolio, Project
from .gemini_config import get_gemini_model


class AIReviewOutputSchema(BaseModel):
    critique: str = Field(description="Nhận xét chi tiết mô tả dự án dưới góc nhìn nhà tuyển dụng.")
    missing_metrics: list[str] = Field(description="Các số liệu định lượng còn thiếu (%, latency, users).")
    suggested_headline: str = Field(description="Headline ấn tượng và giàu từ khóa cho Portfolio.")
    improved_description: str = Field(description="Mô tả dự án viết lại theo chuẩn STAR có chứa số liệu % và quy mô.")
    suggested_meta_title: str = Field(description="Meta Title chuẩn SEO dài từ 45 đến 58 ký tự.")
    suggested_meta_description: str = Field(description="Meta Description chuẩn SEO dài từ 130 đến 155 ký tự.")
    suggested_keywords: str = Field(description="5 từ khóa SEO phân cách bởi dấu phẩy.")
    suggested_image_alt: str = Field(description="Mô tả thẻ Alt ảnh chuẩn SEO.")


def run_gemini_portfolio_review(project: Project, portfolio: Portfolio) -> dict:
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key:
        try:
            from google import genai
            from google.genai import types

            client = genai.Client(api_key=api_key)
            prompt = f"""
            Đóng vai Senior Tech Recruiter và Chuyên gia SEO. Hãy đánh giá dự án sau:
            - Tên dự án: {project.title}
            - Tech stack: {project.tech_stack}
            - Mô tả hiện tại: {project.description}
            - Headline hiện tại của ứng viên: {portfolio.headline}
            Hãy chỉ ra lỗi thiếu dẫn chứng số liệu và viết lại toàn bộ nội dung chuẩn SEO để đạt 100/100 điểm.
            """
            response = client.models.generate_content(
                model=get_gemini_model(),
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=AIReviewOutputSchema,
                    temperature=0.3,
                ),
            )
            return response.parsed.model_dump()
        except Exception as e:
            print(f"[AI Fallback Warning] Lỗi gọi API Gemini: {e}. Chuyển sang dữ liệu Demo.")

    return {
        "critique": "Mô tả hiện tại mới chỉ liệt kê tính năng cơ bản, thiếu hoàn toàn động từ hành động (Action Verbs) và chưa có số liệu đo lường hiệu năng hệ thống thực tế.",
        "missing_metrics": [
            "Thiếu tỷ lệ % tối ưu hóa tốc độ truy vấn cơ sở dữ liệu",
            "Thiếu số lượng người dùng/request xử lý đồng thời",
            "Chưa nêu rõ điểm số SEO Lighthouse hoặc mức giảm thời gian phản hồi API (ms)",
        ],
        "suggested_headline": "Full-stack Python & AI Engineer | Tối ưu hiệu năng Web & Kiến trúc SEO",
        "improved_description": (
            f"Thiết kế và phát triển hệ thống {project.title} sử dụng {project.tech_stack}, "
            "phục vụ hơn 1,500 người dùng hoạt động. Tối ưu hóa truy vấn ORM giúp giảm 45% độ trễ API "
            "(xuống còn 85ms) và tự động hóa quy trình kiểm duyệt nội dung bằng AI giúp tăng 60% hiệu suất làm việc."
        ),
        "suggested_meta_title": f"{portfolio.user.username} | Full-stack Python & AI Engineer Portfolio",
        "suggested_meta_description": (
            f"Khám phá hồ sơ năng lực và các dự án phần mềm thực chiến của {portfolio.user.username} "
            "chuyên sâu về Python, Django, HTMX và tích hợp trí tuệ nhân tạo AI."
        ),
        "suggested_keywords": "python, django, full-stack engineer, ai portfolio, software developer",
        "suggested_image_alt": f"Giao diện kiến trúc hệ thống dự án {project.title} viết bằng Python Django",
    }

