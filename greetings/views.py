from django.shortcuts import render


def home(request):
    name = ""
    error = ""

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        if not name:
            error = "Пожалуйста, введите имя."

    return render(
        request,
        "greetings/home.html",
        {"name": name if not error else "", "error": error},
    )
