from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Utilisateur

CHAMPS_BDE = ("BDE-Vote", {"fields": ("matricule", "filiere", "role")})


@admin.register(Utilisateur)
class UtilisateurAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (CHAMPS_BDE,)
    add_fieldsets = UserAdmin.add_fieldsets + (CHAMPS_BDE,)
    list_display = ("username", "email", "role", "matricule", "is_staff")
    list_filter = UserAdmin.list_filter + ("role",)
