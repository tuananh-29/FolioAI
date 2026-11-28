from django import forms

from portfolio_app.models import Portfolio


class PortfolioSettingsForm(forms.Form):
    template_choice = forms.ChoiceField(choices=Portfolio.THEME_CHOICES, required=False)
    is_published = forms.BooleanField(required=False)
    show_email = forms.BooleanField(required=False)
    show_phone = forms.BooleanField(required=False)
    show_certificates = forms.BooleanField(required=False)
