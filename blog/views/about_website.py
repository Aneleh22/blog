from django.conf import settings
from django.shortcuts import redirect, render

def about_website(request):
    context = {
        "page_title": "Sobre o site",
        'hide_aside' : True,
        'hide_footer_top' : True,
    }

    return render(request, "about_website.html", context)