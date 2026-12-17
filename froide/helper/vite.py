import json
import logging
from pathlib import Path

from django import forms
from django.utils.translation import get_language

from django_vite.core.asset_loader import (
    DEFAULT_APP_NAME,
    DjangoViteAppClient,
    DjangoViteAssetLoader,
    ManifestClient,
    ManifestEntry,
)
from django_vite.core.exceptions import (
    DjangoViteAssetNotFoundError,
    DjangoViteManifestError,
)
from django_vite.core.tag_generator import TagGenerator

logger = logging.getLogger(__name__)


class TranslationManifestClient:
    def __init__(self, translations_path: Path) -> None:
        self.translations_path = translations_path
        self.load_translations()

    def load_translations(self):
        try:
            with open(self.translations_path) as translations_file:
                self.translations = json.load(translations_file)
        except (IOError, FileNotFoundError, json.JSONDecodeError) as e:
            raise DjangoViteManifestError(
                "Could not parse translations manifest"
            ) from e


class FroideViteAppClient(DjangoViteAppClient):
    def __init__(self, config, app_name):
        super().__init__(config, app_name)
        translations_path = self.manifest.manifest_path.parent / "translations.json"
        self.translation_manifest = TranslationManifestClient(translations_path)

    def get_translation_preloads(self, path: str):
        language = get_language()
        translations = self.translation_manifest.translations
        module = self.manifest.get(path)
        module_file = module.file

        try:
            url = self.get_production_server_url(translations[module_file][language])
            yield TagGenerator.preload(
                url,
                attrs={
                    "crossorigin": "anonymous",
                    "rel": "preload",
                    "as": "fetch",
                },
            )
        except KeyError:
            pass

        if module.imports:
            for imported in module.imports:
                yield from self.get_translation_preloads(imported)

    def generate_vite_asset(self, path: str, **kwargs) -> str:
        """
        Complements Django Vite's asset generation with <link preload> tags
        for the frontend's translation files
        """
        tags = [super().generate_vite_asset(path, **kwargs)]
        tags += list(self.get_translation_preloads(path))

        return "\n".join(tags)


class ViteDevManifestClient(ManifestClient):
    dev_mode = True

    def __init__(self, config, app_name):
        super().__init__(config, app_name)
        self._load_dev_manifest()

    def _load_dev_manifest(self):
        # transform dev manifest (https://github.com/owlsdepartment/vite-plugin-dev-manifest)
        # into production-like manifest

        try:
            with open(self.manifest_path) as manifest_file:
                dev_manifest = json.load(manifest_file)

                for name, path in dev_manifest["inputs"].items():
                    self._entries[name] = ManifestEntry(file=path, name=name)
        except (IOError, FileNotFoundError, json.JSONDecodeError):
            logger.warning(
                "Could not load Vite dev manifest. Is the devserver running?"
            )


class ViteDevAppClient(DjangoViteAppClient):
    dev_mode = True
    ManifestClient = ViteDevManifestClient

    def get_dev_server_url(self, path: str) -> str:
        try:
            entry = self.manifest.get(path)
            return super().get_dev_server_url(entry.file)
        except DjangoViteAssetNotFoundError:
            return super().get_dev_server_url(path)


# TODO: django's Media class is quite ancient and does not support preload tags
class ViteMedia(forms.Media):
    def __init__(self, vite_asset: str):
        self.vite_asset = vite_asset
        manifest = (
            DjangoViteAssetLoader.instance()._get_app_client(DEFAULT_APP_NAME).manifest
        )

        entry = manifest.get(vite_asset)
        super().__init__(None, js=[entry.file], css={"all": entry.css or []})

    def __repr__(self) -> str:
        return f"Vite Asset ({self.vite_asset})"


class ViteWidget:
    vite_asset: str

    @property
    def media(self):
        return ViteMedia(self.vite_asset)
