import json

from django import forms
from django.urls import reverse

from froide.helper.content_urls import get_content_url
from froide.helper.vite import ViteWidget


def get_widget_context():
    return {
        "url": {
            "searchPublicBody": reverse("api:publicbody-search"),
            "listLaws": reverse("api:law-list"),
            "getPublicBody": reverse("api:publicbody-detail", kwargs={"pk": "0"}),
            "helpAbout": get_content_url("about"),
        },
    }


class PublicBodySelect(forms.Widget, ViteWidget):
    input_type = "text"
    template_name = "publicbody/_chooser.html"
    vite_asset = "publicbody"

    def set_initial_object(self, obj):
        self.object = obj

    def get_context(self, name, value=None, attrs=None):
        context = super().get_context(name, value, attrs)
        objects = None
        if hasattr(self, "object") and self.object:
            objects = [self.object.as_simple_data()]
        context["widget"].update(
            {
                "json": json.dumps(
                    {"fields": {name: {"value": value, "objects": objects}}}
                )
            }
        )
        context["config"] = json.dumps(get_widget_context())
        return context
