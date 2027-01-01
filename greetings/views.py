from django.shortcuts import render

from .models import UserName


def home(request):
    name = ""
    error = ""

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        if not name:
            error = "Пожалуйста, введите имя."
        else:
            UserName.objects.create(name=name)

    return render(
        request,
        "greetings/home.html",
        {"name": name if not error else "", "error": error},
    )
