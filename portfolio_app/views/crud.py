"""Khung CRUD dùng chung cho Projects / Skills / Certificates."""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .common import page_context


def make_crud_views(*, model, form_class, active, url_prefix, template_dir, label, services_snapshot=None):
    list_name = f"{url_prefix}_list"

    @login_required
    def list_view(request):
        items = getattr(request.user.portfolio, model._meta.model_name + "s").all()
        ctx = page_context(request, active, items=items, label=label, url_prefix=url_prefix)
        return render(request, f"{template_dir}/list.html", ctx)

    @login_required
    def form_view(request, pk=None):
        portfolio = request.user.portfolio
        instance = get_object_or_404(model, pk=pk, portfolio=portfolio) if pk else None
        form = form_class(request.POST or None, request.FILES or None, instance=instance)
        if request.method == "POST" and form.is_valid():
            obj = form.save(commit=False)
            obj.portfolio = portfolio
            obj.save()
            messages.success(request, f"Đã lưu {label.lower()}.")
            return redirect(list_name)
        ctx = page_context(request, active, form=form, instance=instance, label=label, url_prefix=url_prefix)
        return render(request, f"{template_dir}/form.html", ctx)

    @login_required
    @require_POST
    def delete_view(request, pk):
        obj = get_object_or_404(model, pk=pk, portfolio=request.user.portfolio)
        obj.delete()
        messages.success(request, f"Đã xóa {label.lower()}.")
        return redirect(list_name)

    return list_view, form_view, delete_view
