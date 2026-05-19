from django.db import models
from datetime import date
from django.contrib.auth.models import User


class Fonction(models.Model):
    titre_poste = models.CharField(max_length=100, verbose_name="Titre du poste")
    responsabilite = models.TextField(verbose_name="Responsabilité", blank=True)

    class Meta:
        verbose_name = "Fonction"
        verbose_name_plural = "Fonctions"
        ordering = ['titre_poste']

    def __str__(self):
        return self.titre_poste


class Membre(models.Model):
    CHOIX_NIVEAU = [
        ('Primaire', 'Primaire'),
        ('Collège', 'Collège'),
        ('Lycée', 'Lycée'),
        ('Licence', 'Licence'),
        ('Master', 'Master'),
        ('Doctorat', 'Doctorat'),
        ('Autre', 'Autre'),
    ]

    nom = models.CharField(max_length=100, verbose_name="Nom")
    prenom = models.CharField(max_length=100, verbose_name="Prénom")
    telephone = models.CharField(max_length=20, verbose_name="Téléphone", blank=True)
    email = models.EmailField(verbose_name="Email", blank=True)
    fonction = models.ForeignKey(
        Fonction, on_delete=models.SET_NULL, null=True, blank=True,
        verbose_name="Fonction"
    )
    date_inscription = models.DateField(verbose_name="Date d'inscription", default=date.today)
    niveau_scolarite = models.CharField(
        max_length=50, choices=CHOIX_NIVEAU, verbose_name="Niveau de scolarité", default='Autre'
    )
    actif = models.BooleanField(default=True, verbose_name="Membre actif")

    class Meta:
        verbose_name = "Membre"
        verbose_name_plural = "Membres"
        ordering = ['nom', 'prenom']

    def __str__(self):
        return f"{self.prenom} {self.nom}"

    @property
    def anciennete(self):
        today = date.today()
        diff = today - self.date_inscription
        return diff.days // 365

    @property
    def anciennete_detaillee(self):
        today = date.today()
        years = today.year - self.date_inscription.year
        months = today.month - self.date_inscription.month
        if months < 0:
            years -= 1
            months += 12
        return f"{years} an(s) et {months} mois"


class Cotisation(models.Model):
    CHOIX_STATUT = [
        ('Payé', 'Payé'),
        ('En attente', 'En attente'),
        ('En retard', 'En retard'),
    ]

    membre = models.ForeignKey(
        Membre, on_delete=models.CASCADE, related_name='cotisations',
        verbose_name="Membre"
    )
    annee = models.IntegerField(verbose_name="Année")
    montant = models.DecimalField(
        max_digits=10, decimal_places=2, verbose_name="Montant (DH)"
    )
    statut_paiement = models.CharField(
        max_length=20, choices=CHOIX_STATUT, verbose_name="Statut du paiement",
        default='En attente'
    )
    date_paiement = models.DateField(verbose_name="Date de paiement", null=True, blank=True)

    class Meta:
        verbose_name = "Cotisation"
        verbose_name_plural = "Cotisations"
        unique_together = ['membre', 'annee']
        ordering = ['-annee']

    def __str__(self):
        return f"{self.membre} - {self.annee} - {self.statut_paiement}"
    

