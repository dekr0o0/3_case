from django.shortcuts import render

from .forms import UserNameForm


def home(request):
    form = UserNameForm(request.POST if request.method == "POST" else None)
    name = None

    if request.method == "POST" and form.is_valid():
        name = form.save().name
        form = UserNameForm()

    return render(
        request,
        "greetings/home.html",
        {"form": form, "name": name},
    )
