from django import forms

from froide.helper.vite import ViteWidget


class ProofImageWidget(forms.widgets.FileInput, ViteWidget):
    input_type = "file"
    template_name = "proof/widget.html"
    vite_asset = "proofupload"

    def get_context(self, name, value=None, attrs=None):
        context = super().get_context(name, value, attrs)
        return context
