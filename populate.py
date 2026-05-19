"""
Script pour peupler la base de données avec des données de démonstration.
Utilisation : python manage.py shell < populate.py
"""
from membres.models import Fonction, Membre, Cotisation
from datetime import date

# --- Fonctions ---
fonctions_data = [
    ("Président", "Diriger l'association et représenter les membres"),
    ("Vice-Président", "Assister le président et le remplacer en cas d'absence"),
    ("Secrétaire Général", "Gérer la correspondance et les procès-verbaux"),
    ("Trésorier", "Gérer les finances et les cotisations"),
    ("Responsable Communication", "Assurer la communication interne et externe"),
    ("Bénévole", "Participer bénévolement aux activités de l'association"),
    ("Membre Actif", "Participer activement aux activités"),
    ("Responsable Événementiel", "Organiser les événements et ateliers"),
]

fonctions = {}
for titre, resp in fonctions_data:
    f, _ = Fonction.objects.get_or_create(titre_poste=titre, defaults={'responsabilite': resp})
    fonctions[titre] = f

print("✅ Fonctions créées")

# --- Membres ---
membres_data = [
    {"nom": "Alae", "prenom": "Hafid", "telephone": "+212 612345678", "email": "hafid.alae@email.com", "fonction": "Président", "niveau": "Master", "date": date(2020, 9, 1)},
    {"nom": "Benali", "prenom": "Sara", "telephone": "+212 623456789", "email": "sara.benali@email.com", "fonction": "Secrétaire Général", "niveau": "Licence", "date": date(2021, 3, 15)},
    {"nom": "Tazi", "prenom": "Youssef", "telephone": "+212 634567890", "email": "youssef.tazi@email.com", "fonction": "Trésorier", "niveau": "Master", "date": date(2021, 6, 20)},
    {"nom": "El Idrissi", "prenom": "Fatima", "telephone": "+212 645678901", "email": "fatima.idrissi@email.com", "fonction": "Responsable Communication", "niveau": "Doctorat", "date": date(2022, 1, 10)},
    {"nom": "Amrani", "prenom": "Karim", "telephone": "+212 656789012", "email": "karim.amrani@email.com", "fonction": "Bénévole", "niveau": "Lycée", "date": date(2022, 5, 5)},
    {"nom": "Chraibi", "prenom": "Amina", "telephone": "+212 667890123", "email": "amina.chraibi@email.com", "fonction": "Membre Actif", "niveau": "Licence", "date": date(2022, 9, 1)},
    {"nom": "Ouali", "prenom": "Mehdi", "telephone": "+212 678901234", "email": "mehdi.ouali@email.com", "fonction": "Responsable Événementiel", "niveau": "Master", "date": date(2023, 2, 14)},
    {"nom": "Berrada", "prenom": "Nadia", "telephone": "+212 689012345", "email": "nadia.berrada@email.com", "fonction": "Vice-Président", "niveau": "Doctorat", "date": date(2023, 6, 30)},
    {"nom": "Fassi", "prenom": "Omar", "telephone": "+212 690123456", "email": "omar.fassi@email.com", "fonction": "Bénévole", "niveau": "Collège", "date": date(2023, 10, 1)},
    {"nom": "Lahlou", "prenom": "Salma", "telephone": "+212 601234567", "email": "salma.lahlou@email.com", "fonction": "Membre Actif", "niveau": "Lycée", "date": date(2024, 1, 15)},
    {"nom": "Kettani", "prenom": "Rachid", "telephone": "+212 611223344", "email": "rachid.kettani@email.com", "fonction": "Bénévole", "niveau": "Primaire", "date": date(2024, 3, 20)},
    {"nom": "Bennani", "prenom": "Zineb", "telephone": "+212 622334455", "email": "zineb.bennani@email.com", "fonction": "Membre Actif", "niveau": "Licence", "date": date(2024, 5, 10)},
]

membres = {}
for m in membres_data:
    membre, created = Membre.objects.get_or_create(
        nom=m["nom"], prenom=m["prenom"],
        defaults={
            'telephone': m['telephone'],
            'email': m['email'],
            'fonction': fonctions.get(m['fonction']),
            'niveau_scolarite': m['niveau'],
            'date_inscription': m['date'],
            'actif': True,
        }
    )
    membres[m["nom"]] = membre

print("✅ Membres créés")

# --- Cotisations ---
cotisations_data = [
    {"nom": "Alae", "annee": 2024, "montant": 200, "statut": "Payé"},
    {"nom": "Benali", "annee": 2024, "montant": 200, "statut": "Payé"},
    {"nom": "Tazi", "annee": 2024, "montant": 200, "statut": "En attente"},
    {"nom": "El Idrissi", "annee": 2024, "montant": 200, "statut": "Payé"},
    {"nom": "Amrani", "annee": 2024, "montant": 100, "statut": "En retard"},
    {"nom": "Chraibi", "annee": 2024, "montant": 200, "statut": "Payé"},
    {"nom": "Ouali", "annee": 2024, "montant": 200, "statut": "En attente"},
    {"nom": "Berrada", "annee": 2024, "montant": 200, "statut": "Payé"},
    {"nom": "Fassi", "annee": 2024, "montant": 50, "statut": "Exempté"},
    {"nom": "Alae", "annee": 2023, "montant": 150, "statut": "Payé"},
    {"nom": "Benali", "annee": 2023, "montant": 150, "statut": "Payé"},
    {"nom": "Tazi", "annee": 2023, "montant": 150, "statut": "Payé"},
]

for c in cotisations_data:
    Cotisation.objects.get_or_create(
        membre=membres[c["nom"]], annee=c["annee"],
        defaults={
            'montant': c['montant'],
            'statut_paiement': c['statut'],
            'date_paiement': date(2024, 1, 15) if c['statut'] == 'Payé' else None,
        }
    )

print("✅ Cotisations créées")
print("🎉 Base de données peuplée avec succès !")