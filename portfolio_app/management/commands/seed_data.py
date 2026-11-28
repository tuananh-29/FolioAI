import random
from datetime import timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone
from portfolio_app.models import User, Project, Skill, Certificate, PageView
from portfolio_app.services import create_snapshot


class Command(BaseCommand):
    help = "Khởi tạo dữ liệu mẫu cho cả 5 Task"

    def handle(self, *args, **options):
        user, created = User.objects.get_or_create(
            username="lianaphan",
            defaults={
                "first_name": "Huyền",
                "last_name": "My (Liana Phan)",
                "email": "liana.dev@example.com",
                "phone": "0909888777",
            },
        )
        if created:
            user.set_password("demo123456")
            user.save()

        portfolio = user.portfolio
        if portfolio.projects.exists():
            self.stdout.write(self.style.WARNING("ℹ️ Dữ liệu mẫu đã tồn tại, bỏ qua bước ghi đè."))
            return

        portfolio.headline = "Sinh viên Kỹ thuật Phần mềm & Web Developer"
        portfolio.bio = "Đam mê lập trình hệ thống Backend với Python, xây dựng ứng dụng Web và phát triển Game."
        portfolio.is_published = True
        portfolio.meta_title = "Portfolio ngắn"
        portfolio.meta_description = "Trang cá nhân chưa tối ưu SEO."
        portfolio.seo_keywords = ""
        portfolio.save()

        Project.objects.create(
            portfolio=portfolio,
            title="Hệ thống Đặt phòng Khách sạn Đa nền tảng",
            description="Xây dựng website và ứng dụng đặt phòng khách sạn, quản lý phòng trống, thanh toán trực tuyến và thống kê doanh thu.",
            tech_stack="Python, Django, React, PostgreSQL",
            image_alt="",
            demo_url="",
            order=1,
        )

        Skill.objects.bulk_create([
            Skill(portfolio=portfolio, name="Python & Django", category="backend", proficiency=90),
            Skill(portfolio=portfolio, name="HTMX & Tailwind CSS", category="frontend", proficiency=85),
            Skill(portfolio=portfolio, name="React & Next.js", category="frontend", proficiency=80),
            Skill(portfolio=portfolio, name="Docker & Git", category="devops", proficiency=75),
        ])

        Certificate.objects.create(
            portfolio=portfolio,
            name="Google AI Essentials & Python Architect Certificate",
            issuer="Coursera / Google",
            credential_url="https://coursera.org/verify/demo123",
        )

        create_snapshot(portfolio, version_name="v1.0 - Bản gốc (Chưa tối ưu AI)")

        now = timezone.now()
        for days_back in range(14, -1, -1):
            day_time = now - timedelta(days=days_back)
            for _ in range(random.randint(4, 22)):
                pv = PageView.objects.create(portfolio=portfolio, viewer_ip="103.199.1.1", user_agent="Mozilla/5.0")
                PageView.objects.filter(id=pv.id).update(viewed_at=day_time)

        self.stdout.write(self.style.SUCCESS("✅ Đã khởi tạo thành công toàn bộ dữ liệu mẫu cho 'lianaphan'!"))
