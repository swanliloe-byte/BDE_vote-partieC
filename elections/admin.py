from django.contrib import admin

from .models import Election


@admin.register(Election)
class ElectionAdmin(admin.ModelAdmin):
    list_display = ("titre", "annee_universitaire", "statut")
    list_filter = ("statut",)
