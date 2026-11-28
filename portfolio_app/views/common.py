from portfolio_app.models import Portfolio, User


def get_active_portfolio(request) -> Portfolio:
    """Giữ nguyên hành vi gốc: người dùng đã đăng nhập dùng portfolio của mình,
    khách xem portfolio demo đầu tiên."""
    if request.user.is_authenticated and hasattr(request.user, "portfolio"):
        return request.user.portfolio
    first_portfolio = Portfolio.objects.select_related("user").first()
    if not first_portfolio:
        demo_user = User.objects.create_user(username="lianaphan", email="liana@example.com", phone="0909123456")
        first_portfolio = demo_user.portfolio
    return first_portfolio


def build_portfolio_context(portfolio: Portfolio, is_public_view: bool = False) -> dict:
    privacy = portfolio.privacy_settings or {}
    show_email = privacy.get("show_email", True)
    show_phone = privacy.get("show_phone", False)
    show_certs = privacy.get("show_certificates", True)

    return {
        "slug": portfolio.slug,
        "headline": portfolio.headline,
        "bio": portfolio.bio,
        "meta_title": portfolio.meta_title or f"{portfolio.user.username} | Portfolio",
        "meta_description": portfolio.meta_description,
        "seo_keywords": portfolio.seo_keywords,
        "og_image_url": portfolio.og_image_url,
        "contact": {
            "full_name": portfolio.user.get_full_name() or portfolio.user.username,
            "email": portfolio.user.email if show_email else None,
            "phone": portfolio.user.phone if show_phone else None,
        },
        "projects": portfolio.projects.all(),
        "skills": portfolio.skills.all(),
        "certificates": portfolio.certificates.all() if show_certs else [],
    }


def page_context(request, active: str, **extra) -> dict:
    """Context chung cho layout ứng dụng (sidebar, portfolio hiện tại)."""
    portfolio = get_active_portfolio(request)
    ctx = {"portfolio": portfolio, "active": active}
    ctx.update(extra)
    return ctx
