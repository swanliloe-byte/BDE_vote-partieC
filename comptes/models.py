"""VERSION PROVISOIRE : sera remplacée par le modèle Utilisateur de B (partie comptes)."""
from django.contrib.auth.models import AbstractUser
from django.db import models


class Utilisateur(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = "admin", "Administrateur"
        DIRECTEUR = "directeur", "Directeur de campagne"
        ETUDIANT = "etudiant", "Étudiant"

    matricule = models.CharField(max_length=30, blank=True)
    filiere = models.CharField(max_length=100, blank=True)
    role = models.CharField(max_length=10, choices=Role.choices, default=Role.ETUDIANT)
