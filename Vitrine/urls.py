from django.urls import path
from. import views

urlpatterns = [
    # 🏠 Accueil
    path('', views.entrer, name='accueil'),
    path('entrer/', views.entrer, name='entrer'),

    # 🧴 Produits
    path('produits/', views.produits, name='produits'),
    path('produit/<int:produit_id>/', views.produit_detail, name='produit_detail'),

    # 🛍 Panier
    path('ajouter_au_panier/<int:produit_id>/', views.ajouter_au_panier, name='ajouter_au_panier'),
    path('retirer_du_panier/<int:produit_id>/', views.retirer_du_panier, name='retirer_du_panier'),
    path('panier/', views.panier, name='panier'),

    # 📄 Autres pages
    path('services/', views.services, name='services'),
    path('a-propos/', views.a_propos, name='a_propos'),
    path('contact/', views.contact, name='contact'),
    path('formulaire/', views.formulaire, name='formulaire'),
    path('temoignages/', views.temoignages, name='temoignages'),
]
