# blog\context_processors.py

from django.contrib.sites.models import Site
from django.conf import settings

# Todas as chaves declaradas aqui são contextos globais para todos os templates.

def site_globals(request):
    site = Site.objects.get_current()
    return {
        'ownername': settings.OWNERNAME,    # Nome do proprietário(a) do site
        'show_aside': True,                 # Se `False`, `<aside>` é ocultado
        'site_name': site.name,             # Nome do site
        'site_domain': site.domain          # Domínio do site
    }






