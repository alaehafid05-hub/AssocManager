from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Q, Count
from .models import Membre, Fonction, Cotisation
from .forms import MembreForm, FonctionForm, CotisationForm, RechercheForm
from django.contrib.auth import login
# Fonction pour vérifier si l'utilisateur est admin (bureau)
def is_admin(user):
    return user.is_staff

# ============================================================
# ACCUEIL
# ============================================================
@login_required
def accueil(request):
    if not request.user.is_staff:
        return redirect('annuaire') # Un membre simple est redirigé vers l'annuaire

    total_membres = Membre.objects.count()
    membres_actifs = Membre.objects.filter(actif=True).count()
    membres_inactifs = total_membres - membres_actifs
    total_fonctions = Fonction.objects.count()
    cotisations_payees = Cotisation.objects.filter(statut_paiement='Payé').count()
    cotisations_en_attente = Cotisation.objects.filter(statut_paiement='En attente').count()
    membres_recents = Membre.objects.order_by('-date_inscription')[:5]
    repartition_niveaux = Membre.objects.values('niveau_scolarite').annotate(total=Count('id')).order_by('-total')
    repartition_fonctions = Membre.objects.values('fonction__titre_poste').annotate(total=Count('id')).order_by('-total')

    context = {
        'total_membres': total_membres, 'membres_actifs': membres_actifs, 'membres_inactifs': membres_inactifs,
        'total_fonctions': total_fonctions, 'cotisations_payees': cotisations_payees, 'cotisations_en_attente': cotisations_en_attente,
        'membres_recents': membres_recents, 'repartition_niveaux': repartition_niveaux, 'repartition_fonctions': repartition_fonctions,
    }
    return render(request, 'membres/accueil.html', context)

# ============================================================
# MEMBRES (Réservé Admin)
# ============================================================
@login_required
@user_passes_test(is_admin, login_url='login')
def liste_membres(request):
    form = RechercheForm(request.GET)
    membres = Membre.objects.select_related('fonction').all()
    if form.is_valid():
        if form.cleaned_data.get('recherche'):
            r = form.cleaned_data['recherche']
            membres = membres.filter(Q(nom__icontains=r) | Q(prenom__icontains=r))
        if form.cleaned_data.get('fonction'):
            membres = membres.filter(fonction=form.cleaned_data['fonction'])
        if form.cleaned_data.get('niveau'):
            membres = membres.filter(niveau_scolarite=form.cleaned_data['niveau'])
        if form.cleaned_data.get('actif_only'):
            membres = membres.filter(actif=True)
    return render(request, 'membres/liste_membres.html', {'membres': membres, 'form': form, 'total_resultats': membres.count()})

@login_required
@user_passes_test(is_admin, login_url='login')
def detail_membre(request, pk):
    membre = get_object_or_404(Membre, pk=pk)
    cotisations = Cotisation.objects.filter(membre=membre).order_by('-annee')
    return render(request, 'membres/detail_membre.html', {'membre': membre, 'cotisations': cotisations})

@login_required
@user_passes_test(is_admin, login_url='login')
def ajouter_membre(request):
    if request.method == 'POST':
        form = MembreForm(request.POST, request.FILES)
        if form.is_valid():
            membre = form.save()
            messages.success(request, f'Membre "{membre}" ajouté avec succès !')
            return redirect('detail_membre', pk=membre.pk)
    else:
        form = MembreForm()
    return render(request, 'membres/formulaire_membre.html', {'form': form, 'titre': 'Ajouter un membre', 'bouton': 'Enregistrer'})

@login_required
@user_passes_test(is_admin, login_url='login')
def modifier_membre(request, pk):
    membre = get_object_or_404(Membre, pk=pk)
    if request.method == 'POST':
        form = MembreForm(request.POST, request.FILES, instance=membre)
        if form.is_valid():
            form.save()
            messages.success(request, f'Membre "{membre}" modifié !')
            return redirect('detail_membre', pk=membre.pk)
    else:
        form = MembreForm(instance=membre)
    return render(request, 'membres/formulaire_membre.html', {'form': form, 'titre': f'Modifier {membre}', 'bouton': 'Mettre à jour'})

@login_required
@user_passes_test(is_admin, login_url='login')
def archiver_membre(request, pk):
    membre = get_object_or_404(Membre, pk=pk)
    membre.actif = False
    membre.save()
    messages.info(request, f'Membre "{membre}" archivé.')
    return redirect('liste_membres')

@login_required
@user_passes_test(is_admin, login_url='login')
def reactiver_membre(request, pk):
    membre = get_object_or_404(Membre, pk=pk)
    membre.actif = True
    membre.save()
    messages.success(request, f'Membre "{membre}" réactivé.')
    return redirect('detail_membre', pk=membre.pk)

@login_required
@user_passes_test(is_admin, login_url='login')
def supprimer_membre(request, pk):
    membre = get_object_or_404(Membre, pk=pk)
    if request.method == 'POST':
        nom = str(membre)
        membre.delete()
        messages.success(request, f'Membre "{nom}" supprimé.')
        return redirect('liste_membres')
    return render(request, 'membres/confirmer_suppression.html', {'membre': membre})

# ============================================================
# ANNUAIRE & CLASSEMENT (Accessibles à tous les connectés)
# ============================================================
@login_required
def annuaire(request):
    membres = Membre.objects.filter(actif=True).select_related('fonction').order_by('nom', 'prenom')
    recherche = request.GET.get('q', '')
    if recherche:
        membres = membres.filter(Q(nom__icontains=recherche) | Q(prenom__icontains=recherche) | Q(telephone__icontains=recherche) | Q(email__icontains=recherche))
    return render(request, 'membres/annuaire.html', {'membres': membres, 'recherche': recherche, 'total': membres.count()})

@login_required
def classement_niveaux(request):
    niveaux = Membre.CHOIX_NIVEAU
    groupes = {}
    for code, label in niveaux:
        membres = Membre.objects.filter(niveau_scolarite=code, actif=True).select_related('fonction')
        if membres.exists():
            groupes[label] = membres
    return render(request, 'membres/classement_niveaux.html', {'groupes': groupes})

# ============================================================
# FONCTIONS (Réservé Admin)
# ============================================================
@login_required
@user_passes_test(is_admin, login_url='login')
def liste_fonctions(request):
    fonctions = Fonction.objects.annotate(nb_membres=Count('membre')).order_by('titre_poste')
    return render(request, 'membres/liste_fonctions.html', {'fonctions': fonctions})

@login_required
@user_passes_test(is_admin, login_url='login')
def ajouter_fonction(request):
    if request.method == 'POST':
        form = FonctionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Fonction ajoutée !')
            return redirect('liste_fonctions')
    else:
        form = FonctionForm()
    return render(request, 'membres/formulaire_fonction.html', {'form': form, 'titre': 'Ajouter une fonction', 'bouton': 'Enregistrer'})

@login_required
@user_passes_test(is_admin, login_url='login')
def modifier_fonction(request, pk):
    fonction = get_object_or_404(Fonction, pk=pk)
    if request.method == 'POST':
        form = FonctionForm(request.POST, instance=fonction)
        if form.is_valid():
            form.save()
            messages.success(request, 'Fonction modifiée !')
            return redirect('liste_fonctions')
    else:
        form = FonctionForm(instance=fonction)
    return render(request, 'membres/formulaire_fonction.html', {'form': form, 'titre': 'Modifier', 'bouton': 'Mettre à jour'})

@login_required
@user_passes_test(is_admin, login_url='login')
def supprimer_fonction(request, pk):
    fonction = get_object_or_404(Fonction, pk=pk)
    if request.method == 'POST':
        fonction.delete()
        messages.success(request, 'Fonction supprimée.')
        return redirect('liste_fonctions')
    return render(request, 'membres/confirmer_suppression_fonction.html', {'fonction': fonction})

# ============================================================
# COTISATIONS (Réservé Admin)
# ============================================================
@login_required
@user_passes_test(is_admin, login_url='login')
def liste_cotisations(request):
    cotisations = Cotisation.objects.select_related('membre').order_by('-annee', 'membre__nom')
    filtre_statut = request.GET.get('statut', '')
    filtre_annee = request.GET.get('annee', '')
    if filtre_statut:
        cotisations = cotisations.filter(statut_paiement=filtre_statut)
    if filtre_annee:
        cotisations = cotisations.filter(annee=filtre_annee)
    return render(request, 'membres/liste_cotisations.html', {'cotisations': cotisations, 'filtre_statut': filtre_statut, 'filtre_annee': filtre_annee})

@login_required
@user_passes_test(is_admin, login_url='login')
def ajouter_cotisation(request):
    if request.method == 'POST':
        form = CotisationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cotisation ajoutée !')
            return redirect('liste_cotisations')
    else:
        form = CotisationForm()
    return render(request, 'membres/formulaire_cotisation.html', {'form': form, 'titre': 'Ajouter une cotisation', 'bouton': 'Enregistrer'})

@login_required
@user_passes_test(is_admin, login_url='login')
def modifier_cotisation(request, pk):
    cotisation = get_object_or_404(Cotisation, pk=pk)
    if request.method == 'POST':
        form = CotisationForm(request.POST, instance=cotisation)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cotisation modifiée !')
            return redirect('liste_cotisations')
    else:
        form = CotisationForm(instance=cotisation)
    return render(request, 'membres/formulaire_cotisation.html', {'form': form, 'titre': 'Modifier', 'bouton': 'Mettre à jour'})

# ============================================================
# ============================================================
# INSCRIPTION
# ============================================================
def inscription(request):
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Bienvenue {user.username} ! Votre compte a été créé.')
            return redirect('annuaire')
    else:
        form = InscriptionForm()
    return render(request, 'membres/inscription.html', {'form': form})



