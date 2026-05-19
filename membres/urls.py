from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    
    path('login/', auth_views.LoginView.as_view(template_name='membres/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('inscription/', views.inscription, name='inscription'),  # <-- CEST LA LIGNE IMPORTANTE
    
    path('membres/', views.liste_membres, name='liste_membres'),
    path('membres/ajouter/', views.ajouter_membre, name='ajouter_membre'),
    path('membres/<int:pk>/', views.detail_membre, name='detail_membre'),
    path('membres/<int:pk>/modifier/', views.modifier_membre, name='modifier_membre'),
    path('membres/<int:pk>/archiver/', views.archiver_membre, name='archiver_membre'),
    path('membres/<int:pk>/reactiver/', views.reactiver_membre, name='reactiver_membre'),
    path('membres/<int:pk>/supprimer/', views.supprimer_membre, name='supprimer_membre'),
    
    path('annuaire/', views.annuaire, name='annuaire'),
    path('classement/', views.classement_niveaux, name='classement_niveaux'),
    
    path('fonctions/', views.liste_fonctions, name='liste_fonctions'),
    path('fonctions/ajouter/', views.ajouter_fonction, name='ajouter_fonction'),
    path('fonctions/<int:pk>/modifier/', views.modifier_fonction, name='modifier_fonction'),
    path('fonctions/<int:pk>/supprimer/', views.supprimer_fonction, name='supprimer_fonction'),
    
    path('cotisations/', views.liste_cotisations, name='liste_cotisations'),
    path('cotisations/ajouter/', views.ajouter_cotisation, name='ajouter_cotisation'),
    path('cotisations/<int:pk>/modifier/', views.modifier_cotisation, name='modifier_cotisation'),


]