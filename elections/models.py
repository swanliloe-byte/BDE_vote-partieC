"""VERSION PROVISOIRE : sera remplacée par le modèle Election de B (partie elections)."""
from django.db import models


class Election(models.Model):
    class Statut(models.TextChoices):
        BROUILLON = "brouillon", "Brouillon"
        CAMPAGNE = "campagne", "Campagne"
        VOTE_OUVERT = "vote_ouvert", "Vote ouvert"
        CLOS = "clos", "Clos"
        PUBLIE = "publie", "Résultats publiés"

    titre = models.CharField(max_length=150)
    annee_universitaire = models.CharField(max_length=20, blank=True)
    statut = models.CharField(max_length=20, choices=Statut.choices, default=Statut.BROUILLON)

    def __str__(self):
        return self.titre
