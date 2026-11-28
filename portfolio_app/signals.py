from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import User, Portfolio


@receiver(post_save, sender=User)
def create_empty_portfolio_on_user_signup(sender, instance, created, **kwargs):
    if created:
        Portfolio.objects.create(
            user=instance,
            headline=f"Xin chào, mình là {instance.get_full_name() or instance.username}",
            bio="Lập trình viên đam mê xây dựng các sản phẩm Web và tích hợp AI.",
            meta_title=f"{instance.username} - Portfolio",
            meta_description=f"Tổng hợp dự án của {instance.username}.",
        )
