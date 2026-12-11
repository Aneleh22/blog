from django.conf import settings
from django.shortcuts import redirect, render

def about_author(request):
    context = {
        "page_title": "Sobre a Autora",
        'hide_aside' : True,
        'hide_footer_top' : True,
    }

    return render(request, "about_author.html", context)