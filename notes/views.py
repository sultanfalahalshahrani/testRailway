from django.db import connection
from django.shortcuts import redirect, render

from .models import Note


def home(request):
    if request.method == "POST":
        text = request.POST.get("text", "").strip()
        if text:
            Note.objects.create(text=text[:200])
        return redirect("home")
    context = {
        "notes": Note.objects.all()[:20],
        "db_engine": connection.vendor,  # sqlite في جهازك، postgresql في Railway
    }
    return render(request, "notes/home.html", context)
