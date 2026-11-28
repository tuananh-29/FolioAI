from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Portfolio, Project, Skill, Certificate, PortfolioVersion, PageView

admin.site.register(User, UserAdmin)
admin.site.register(Portfolio)
admin.site.register(Project)
admin.site.register(Skill)
admin.site.register(Certificate)
admin.site.register(PortfolioVersion)
admin.site.register(PageView)
