from django.shortcuts import render, redirect
from django.contrib import messages  # pour les messages temporaires
from django.views.decorators.http import require_POST


# 🔁 Liste statique de tes produits
def get_produits():
    return [
        {'id': 1, 'nom': 'Sac chic', 'description': 'Sac de qualité, parfait pour le boulot', 'prix': 135000, 'image': 'images/produit1.jpg'},
        {'id': 2, 'nom': 'Barrette pour cheveux', 'description': 'Touche haïtienne pour vos cheveux', 'prix': 2000, 'image': 'images/produit2.jpg'},
        {'id': 3, 'nom': 'Gloss cut', 'description': 'Sublime vos lèvres', 'prix': 1500, 'image': 'images/produit3.jpg'},
        {'id': 4, 'nom': 'Boucle d oreille, Chaine de cou et Bague ', 'description': 'Bijoux en or', 'prix': 112000, 'image': 'images/produit4.jpg'},
        {'id': 5, 'nom': 'Lunette chic', 'description': 'styler et tendance', 'prix': 5000, 'image': 'images/produit5.jpg'},
        {'id': 6, 'nom': 'Masque à lèvre', 'description': 'Hydrate vos lèvres, et apporte une touche naturelle', 'prix': 500, 'image': 'images/produit6.jpg'},
        {'id': 7, 'nom': 'Sac Zara', 'description': 'Sac de marque', 'prix': 112000, 'image': 'images/produit7.jpg'},
        {'id': 8, 'nom': 'Complet Homme', 'description': 'La qualité premium de la marque', 'prix': 11000, 'image': 'images/produit8.jpg'},
        {'id': 9, 'nom': 'Sac Fourre-tout', 'description': 'Grand sac fourre-tout pratique et tendance, idéal pour transporter toutes vos affaires au quotidien. Solide, spacieux et élégant, il vous accompagne aussi bien en ville qu’en déplacement.', 'prix': 8000, 'image': 'images/produit9.jpg'},
        {'id': 10, 'nom': 'Foulard Chic', 'description': 'Foulard doux et léger, parfait pour sublimer vos tenues en toute saison. À porter autour du cou, sur la tête ou en accessoire de sac, il ajoute une touche de style et d"élégance à votre look.', 'prix': 6000, 'image': 'images/produit10.jpg'},
        {'id': 11, 'nom': 'Bracelets', 'description': 'Ajoutez une touche d"élégence à votre style avec nos bracelets tendances.', 'prix': 10000, 'image': 'images/produit11.jpg'},
        {'id': 12, 'nom': 'Pantouffle', 'description': 'Confortables et légères, idéales pour se détendre à la maison.', 'prix': 4000, 'image': 'images/produit12.jpg'},
        {'id': 13, 'nom': 'Kit make up', 'description': 'Tout en un.', 'prix': 10000, 'image': 'images/produit13.jpg'},
        {'id': 14, 'nom': 'Sac tendance', 'description': 'Sac élégant et fonctionnel, parfait pour compléter votre tenue tout en gardant vos essentiels à portée de main. Disponible en plusieurs modèles et couleurs pour s’adapter à tous les styles.', 'prix': 5000, 'image': 'images/produit14.jpg'},
        {'id': 15, 'nom': 'Boucle d oreille, Chaine de cou et Bague', 'description': 'Bijoux en or', 'prix': 6000, 'image': 'images/produit15.jpg'},
        {'id': 16, 'nom': 'Sac', 'description': 'styler et tendance', 'prix': 9500, 'image': 'images/produit16.jpg'},
        {'id': 17, 'nom': 'Sac chic', 'description': 'styler et tendance', 'prix': 9500, 'image': 'images/produit17.jpg'},
        {'id': 18, 'nom': 'Sac chic', 'description': 'styler et tendance', 'prix': 9500, 'image': 'images/produit18.jpg'},
        {'id': 19, 'nom': 'Sac chic', 'description': 'styler et tendance', 'prix': 9500, 'image': 'images/produit19.jpg'},
        {'id': 20, 'nom': 'Sac chic', 'description': 'styler et tendance', 'prix': 9500, 'image': 'images/produit20.jpg'},
        {'id': 21, 'nom': 'Sac chic', 'description': 'styler et tendance', 'prix': 9500, 'image': 'images/produit21.jpg'},
        {'id': 22, 'nom': 'Sac chic', 'description': 'styler et tendance', 'prix': 9500, 'image': 'images/produit22.jpg'},
        {'id': 23, 'nom': 'Sac chic', 'description': 'styler et tendance', 'prix': 9500, 'image': 'images/produit23.jpg'},
        {'id': 24, 'nom': 'Sac chic', 'description': 'styler et tendance', 'prix': 9500, 'image': 'images/produit24.jpg'},
        {'id': 27, 'nom': 'Sac Zara', 'description': 'Sac de marque', 'prix': 112000, 'image': 'images/produit27.jpg'},
        {'id': 28, 'nom': 'Sac chic', 'description': 'Sac de qualité, parfait pour le boulot', 'prix': 9500, 'image': 'images/produit28.jpg'},
        {'id': 29, 'nom': 'Sac chic', 'description': 'styler et tendance', 'prix': 9500, 'image': 'images/produit29.jpg'},
        #... ajoute les 27 autres produits ici...
        {'id': 30, 'nom': 'Sac Zara', 'description': 'Sac de marque', 'prix': 112000, 'image': 'images/produit30.jpg'},
    ]

# 🏠 Accueil
def entrer(request):
    panier_ids = request.session.get('panier', [])
    return render(request, 'Vitrine/index.html', {'panier_count': len(panier_ids)})

# 🛍 Affichage des produits
def produits(request):
    panier_ids = request.session.get('panier', [])
    return render(request, 'Vitrine/produits.html', {
        'produits': get_produits(),
        'panier_count': len(panier_ids)
})

# 📄 Détail d’un produit
def produit_detail(request, produit_id):
    produit = next((p for p in get_produits() if p['id'] == produit_id), None)
    return render(request, 'Vitrine/produit_detail.html', {
        'produit': produit,
        'panier_count': len(request.session.get('panier', []))
})


#➕ ajouter_au_panier*

@require_POST
def ajouter_au_panier(request, produit_id):
    panier = request.session.get('panier')

    # 🔒 Sécurise le type pour éviter erreur.items() sur une liste
    if not isinstance(panier, dict):
        panier = {}

    produit_id_str = str(produit_id)

    if produit_id_str in panier:
        panier[produit_id_str] += 1
    else:
        panier[produit_id_str] = 1

    request.session['panier'] = panier
    messages.success(request, "✅ Produit ajouté au panier!")
    return redirect('panier')


#➖ retirer_du_panier*

@require_POST
def retirer_du_panier(request, produit_id):
    panier = request.session.get('panier', {})
    produit_id_str = str(produit_id)

    if produit_id_str in panier:
        del panier[produit_id_str]

    request.session['panier'] = panier
    messages.info(request, "❌ Produit retiré du panier.")
    return redirect('panier')



# 🧺 Afficher le panier
def panier(request):
    produits_disponibles = get_produits()
    panier = request.session.get('panier', {})

    # 🔒 Sécuriser la structure si ancienne session en liste
    if isinstance(panier, list):
        panier = {}

    articles = []

    for pid_str, quantite in panier.items():
        produit = next((p for p in produits_disponibles if p['id'] == int(pid_str)), None)
        if produit:
            produit = produit.copy()
            produit['quantite'] = quantite
            articles.append(produit)

    total = sum(p['prix'] * p['quantite'] for p in articles)

    return render(request, 'Vitrine/panier.html', {
        'articles': articles,
        'total': total,
        'panier_count': sum(panier.values())
})



def nettoyer_panier(request):
    request.session['panier'] = {}
    return redirect('panier')



# 📄 Autres pages
def services(request):
    return render(request, 'Vitrine/services.html')

def a_propos(request):
    return render(request, 'Vitrine/a_propos.html')

def contact(request):
    return render(request, 'Vitrine/contact.html')

def formulaire(request):
    return render(request, 'Vitrine/formulaire.html')

def temoignages(request):
    return render(request, 'Vitrine/temoignage.html')


