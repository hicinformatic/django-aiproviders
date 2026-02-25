"""Views for djaiproviders."""

from django.shortcuts import render

from .prompt import prompt


def widget(request):
    """Return widget HTML fragment for AJAX."""
    return render(request, "aiproviders/widget.html")


def assistant(request):
    """Page de test du widget (inputs + zone de texte pour déclencher l'icône)."""
    return render(request, "aiproviders/assistant.html")


__all__ = ["widget", "assistant", "prompt"]
