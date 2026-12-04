# blog\urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('contacts/', views.contacts, name='contacts'),
    path('post/<int:id>/', views.post_detail, name='post_detail'),
    path('login/', views.login_view, name='login'),
    path('about_author/', views.about_author, name='about_author'),
    path('about_website/', views.about_website, name='about_website'),
    path('policies/', views.policies, name='policies'),                         # pagina de politicas
    path('register/', views.register, name='register'),                      
    path('search/', views.search, name='search'),                               # Página de pesquisa
    path('profile/', views.profile, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path(
        'profile/password/',
        views.PasswordChangeView.as_view(),
        name='password_change'
    ),
]
