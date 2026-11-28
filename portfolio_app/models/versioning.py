from django.db import models

from .portfolio import Portfolio


class PortfolioVersion(models.Model):
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE, related_name="versions")
    version_name = models.CharField(max_length=100, default="Snapshot")
    snapshot_data = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
