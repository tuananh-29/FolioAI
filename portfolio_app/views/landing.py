from django.shortcuts import render

from portfolio_app.models import Portfolio


def landing_page(request):
    demo = Portfolio.objects.filter(is_published=True).order_by("-updated_at").first()
    return render(request, "landing/index.html", {"demo_portfolio": demo})
