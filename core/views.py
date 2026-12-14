from django.shortcuts import render


def home(request):
    """Sprint 0 placeholder page that proves the Django + Bootstrap 5 set-up works."""
    return render(request, "core/home.html")
