from django.conf import settings
from django.shortcuts import redirect, render

def policies(request):
    context = {
        "page_title": "Sobre a politica de privacidade",
    }

    return render(request, "policies.html", context)