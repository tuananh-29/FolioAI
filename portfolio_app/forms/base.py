from django import forms


class StyledFormMixin:
    """Gắn class CSS thống nhất cho mọi field."""

    def _style_fields(self):
        for field in self.fields.values():
            widget = field.widget
            if isinstance(widget, forms.CheckboxInput):
                widget.attrs.setdefault("class", "check")
            elif isinstance(widget, forms.ClearableFileInput):
                widget.attrs.setdefault("class", "input input-file")
            else:
                widget.attrs.setdefault("class", "input")
