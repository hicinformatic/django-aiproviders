"""Admin for provider model."""

from django.contrib import admin

from django_boosted import admin_boost_view
from djproviderkit.admin.provider import BaseProviderAdmin
from virtualqueryset.queryset import VirtualQuerySet

from djaiproviders.models import AIProviderModel

_MODELS_LIST_DISPLAY = ["id", "object", "owner", "created_at", "default"]
_MODELS_EMPTY = [dict.fromkeys(_MODELS_LIST_DISPLAY, "")]


@admin.register(AIProviderModel)
class ProviderAdmin(BaseProviderAdmin):
    """Admin for AI providers."""

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    @admin_boost_view("list", "Models", requires_object=True)
    def models_view(self, request, obj):
        """Display LLM models from provider.get_models()."""
        provider = getattr(obj, "_provider", None)
        if not provider or not hasattr(provider, "get_models"):
            return {"queryset": VirtualQuerySet(data=_MODELS_EMPTY), "list_display": _MODELS_LIST_DISPLAY}
        try:
            provider.call_service("get_models")
            models = provider.get_service_normalize("get_models")
        except Exception:
            return {"queryset": VirtualQuerySet(data=_MODELS_EMPTY), "list_display": _MODELS_LIST_DISPLAY}
        if isinstance(models, dict) and "error" in models:
            return {"queryset": VirtualQuerySet(data=_MODELS_EMPTY), "list_display": _MODELS_LIST_DISPLAY}
        data = models if isinstance(models, list) else [models]
        return {"queryset": VirtualQuerySet(data=data), "list_display": _MODELS_LIST_DISPLAY}
