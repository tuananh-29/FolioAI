from django.db import models

from .portfolio import Portfolio


class Project(models.Model):
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE, related_name="projects")
    title = models.CharField(max_length=200)
    description = models.TextField()
    tech_stack = models.CharField(max_length=255, default="Python, Django, HTMX")
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    image_alt = models.CharField(max_length=150, blank=True)
    demo_url = models.URLField(blank=True)
    source_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "-id"]


class Skill(models.Model):
    CATEGORY_CHOICES = [
        ("backend", "Backend"),
        ("frontend", "Frontend"),
        ("devops", "DevOps & Tools"),
    ]
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE, related_name="skills")
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default="backend")
    proficiency = models.PositiveSmallIntegerField(default=80)


class Certificate(models.Model):
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE, related_name="certificates")
    name = models.CharField(max_length=200)
    issuer = models.CharField(max_length=150)
    issue_date = models.DateField(null=True, blank=True)
    credential_url = models.URLField(blank=True)
