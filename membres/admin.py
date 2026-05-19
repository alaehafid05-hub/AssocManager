from django.contrib import admin
from .models import Fonction, Membre, Cotisation
import csv
from django.http import HttpResponse


@admin.register(Fonction)
class FonctionAdmin(admin.ModelAdmin):
    list_display = ['titre_poste', 'responsabilite']
    search_fields = ['titre_poste']


@admin.register(Membre)
class MembreAdmin(admin.ModelAdmin):
    list_display = ['nom', 'prenom', 'telephone', 'email', 'fonction', 'niveau_scolarite', 'date_inscription', 'actif']
    list_filter = ['fonction', 'niveau_scolarite', 'actif', 'date_inscription']
    search_fields = ['nom', 'prenom', 'telephone', 'email']
    list_editable = ['actif']
    actions = ['exporter_csv', 'marquer_inactif']

    # PHOTO RETIRÉE DES FIELDS
    fieldsets = (
        ('Informations personnelles', {
            'fields': ('nom', 'prenom', 'telephone', 'email')
        }),
        ('Association', {
            'fields': ('fonction', 'date_inscription', 'niveau_scolarite', 'actif')
        }),
    )

    def exporter_csv(self, request, queryset):
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="membres_export.csv"'
        writer = csv.writer(response)
        writer.writerow(['Nom', 'Prénom', 'Téléphone', 'Email', 'Fonction', 'Niveau', 'Date inscription', 'Actif'])
        for m in queryset:
            writer.writerow([m.nom, m.prenom, m.telephone, m.email, m.fonction.titre_poste if m.fonction else '', m.niveau_scolarite, m.date_inscription, m.actif])
        return response
    exporter_csv.short_description = "Exporter en CSV"

    def marquer_inactif(self, request, queryset):
        queryset.update(actif=False)
    marquer_inactif.short_description = "Marquer comme inactif"


@admin.register(Cotisation)
class CotisationAdmin(admin.ModelAdmin):
    list_display = ['membre', 'annee', 'montant', 'statut_paiement', 'date_paiement']
    list_filter = ['statut_paiement', 'annee']
    search_fields = ['membre__nom', 'membre__prenom']
    list_editable = ['statut_paiement']