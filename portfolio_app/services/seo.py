import re
from portfolio_app.models import Portfolio


def calculate_seo_score(portfolio: Portfolio) -> dict:
    score = 0
    breakdown = []

    t_len = len((portfolio.meta_title or "").strip())
    if 30 <= t_len <= 60:
        score += 20
        breakdown.append({"criteria": "Độ dài Meta Title", "points": "20/20", "ok": True, "detail": f"Tối ưu ({t_len} ký tự)"})
    elif t_len > 0:
        score += 8
        breakdown.append({"criteria": "Độ dài Meta Title", "points": "8/20", "ok": False, "detail": f"Hiện tại {t_len} ký tự (Chuẩn: 30-60)"})
    else:
        breakdown.append({"criteria": "Độ dài Meta Title", "points": "0/20", "ok": False, "detail": "Chưa thiết lập Meta Title"})

    d_len = len((portfolio.meta_description or "").strip())
    if 120 <= d_len <= 160:
        score += 20
        breakdown.append({"criteria": "Độ dài Meta Description", "points": "20/20", "ok": True, "detail": f"Tối ưu ({d_len} ký tự)"})
    elif d_len > 0:
        score += 8
        breakdown.append({"criteria": "Độ dài Meta Description", "points": "8/20", "ok": False, "detail": f"Hiện tại {d_len} ký tự (Chuẩn: 120-160)"})
    else:
        breakdown.append({"criteria": "Độ dài Meta Description", "points": "0/20", "ok": False, "detail": "Chưa có Meta Description"})

    kws = [k.strip().lower() for k in (portfolio.seo_keywords or "").split(",") if k.strip()]
    if len(kws) >= 3:
        corpus = f"{portfolio.headline} {portfolio.bio} {portfolio.meta_description}".lower()
        matched = [k for k in kws if k in corpus]
        if len(matched) >= 2:
            score += 20
            breakdown.append({"criteria": "Từ khóa SEO", "points": "20/20", "ok": True, "detail": f"Khớp {len(matched)}/{len(kws)} từ khóa trong nội dung"})
        else:
            score += 10
            breakdown.append({"criteria": "Từ khóa SEO", "points": "10/20", "ok": False, "detail": "Từ khóa chưa xuất hiện trong Headline/Bio"})
    else:
        breakdown.append({"criteria": "Từ khóa SEO", "points": "0/20", "ok": False, "detail": "Thiếu danh sách từ khóa SEO (tối thiểu 3)"})

    projects = list(portfolio.projects.all())
    if projects:
        alt_ok = sum(1 for p in projects if p.image_alt and len(p.image_alt.strip()) >= 5)
        link_ok = sum(1 for p in projects if p.demo_url or p.source_url)
        pts = round((alt_ok / len(projects)) * 10) + round((link_ok / len(projects)) * 10)
        score += pts
        breakdown.append({
            "criteria": "Thẻ Alt ảnh & Link Demo",
            "points": f"{pts}/20",
            "ok": pts == 20,
            "detail": f"{alt_ok}/{len(projects)} dự án có Alt ảnh, {link_ok}/{len(projects)} có Link Demo",
        })
    else:
        breakdown.append({"criteria": "Thẻ Alt ảnh & Link Demo", "points": "0/20", "ok": False, "detail": "Chưa có dự án nào"})

    if projects:
        metric_ok = sum(
            1 for p in projects if re.search(r"\b\d+(\.\d+)?(%|x|ms|s|k|\+)?\b", p.description.lower())
        )
        m_pts = round((metric_ok / len(projects)) * 20)
        score += m_pts
        breakdown.append({
            "criteria": "Số liệu định lượng (Metrics)",
            "points": f"{m_pts}/20",
            "ok": m_pts == 20,
            "detail": f"{metric_ok}/{len(projects)} dự án có số liệu cụ thể (%, ms, users)",
        })
    else:
        breakdown.append({"criteria": "Số liệu định lượng", "points": "0/20", "ok": False, "detail": "Chưa có mô tả dự án"})

    return {
        "total_score": score,
        "grade": "Chuẩn SEO Xuất Sắc" if score >= 85 else ("Khá" if score >= 65 else "Cần AI Tối Ưu Ngay"),
        "breakdown": breakdown,
    }
