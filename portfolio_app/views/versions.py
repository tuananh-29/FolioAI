from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .common import page_context


@login_required
def version_history(request):
    portfolio = request.user.portfolio
    versions = list(portfolio.versions.all())
    for v in versions:
        data = v.snapshot_data or {}
        v.counts = {
            "projects": len(data.get("projects", [])),
            "skills": len(data.get("skills", [])),
            "certificates": len(data.get("certificates", [])),
        }
    return render(request, "versions/index.html", page_context(request, "versions", versions=versions))
