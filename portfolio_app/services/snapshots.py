from django.db import transaction
from portfolio_app.models import Portfolio, PortfolioVersion, Project, Skill, Certificate


def create_snapshot(portfolio: Portfolio, version_name: str = "Bản lưu tự động") -> PortfolioVersion:
    payload = {
        "headline": portfolio.headline,
        "bio": portfolio.bio,
        "template_choice": portfolio.template_choice,
        "privacy_settings": portfolio.privacy_settings,
        "meta_title": portfolio.meta_title,
        "meta_description": portfolio.meta_description,
        "seo_keywords": portfolio.seo_keywords,
        "projects": list(
            portfolio.projects.values(
                "title", "description", "tech_stack", "image_alt", "demo_url", "source_url", "order"
            )
        ),
        "skills": list(portfolio.skills.values("name", "category", "proficiency")),
        "certificates": list(portfolio.certificates.values("name", "issuer", "credential_url")),
    }
    return PortfolioVersion.objects.create(
        portfolio=portfolio, version_name=version_name, snapshot_data=payload
    )


@transaction.atomic
def restore_snapshot(version_id: int, user) -> Portfolio:
    version = PortfolioVersion.objects.select_related("portfolio").get(
        id=version_id, portfolio__user=user
    )
    portfolio = version.portfolio
    data = version.snapshot_data

    portfolio.headline = data.get("headline", "")
    portfolio.bio = data.get("bio", "")
    portfolio.template_choice = data.get("template_choice", "theme_1")
    portfolio.privacy_settings = data.get("privacy_settings", {})
    portfolio.meta_title = data.get("meta_title", "")
    portfolio.meta_description = data.get("meta_description", "")
    portfolio.seo_keywords = data.get("seo_keywords", "")
    portfolio.save()

    portfolio.projects.all().delete()
    Project.objects.bulk_create([Project(portfolio=portfolio, **p) for p in data.get("projects", [])])

    portfolio.skills.all().delete()
    Skill.objects.bulk_create([Skill(portfolio=portfolio, **s) for s in data.get("skills", [])])

    portfolio.certificates.all().delete()
    Certificate.objects.bulk_create([Certificate(portfolio=portfolio, **c) for c in data.get("certificates", [])])
    return portfolio
