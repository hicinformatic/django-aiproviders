"""Models for tests.app."""

from django.db import models
from django.utils.translation import gettext_lazy as _


class HandleUsage(models.Model):
    """Example model that could use Handle for tracing."""

    name = models.CharField(
        max_length=255,
        verbose_name=_("Name"),
        help_text=_("Name for the usage"),
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("Created at"),
    )

    class Meta:
        verbose_name = _("Handle Usage")
        verbose_name_plural = _("Handle Usages")
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return self.name
