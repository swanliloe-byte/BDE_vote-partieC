# BDE-Vote · Partie C (campagnes + interface commune)

Application Django qui gère les **listes candidates** et leurs **programmes**
pour l'élection du Bureau des Étudiants.

Cette version contient aussi deux apps **provisoires** (`comptes`, `elections`),
juste assez complètes pour tester la partie C toute seule. Elles seront
remplacées par celles de B.

## Installation (Linux)

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations comptes elections campagnes
python manage.py migrate
python manage.py creer_donnees_demo
python manage.py runserver
```

Ouvrir http://127.0.0.1:8000

## Comptes de test

Créés par `creer_donnees_demo`. Mot de passe de tous les comptes : `Demo-BDE-2027`
(démonstration uniquement, à ne jamais utiliser en production).

| Compte        | Rôle                  | À essayer                                          |
|---------------|-----------------------|----------------------------------------------------|
| `admin_demo`  | Administrateur        | Valider « Liste Avenir », créer une liste          |
| `directeur1`  | Directeur de campagne | Modifier la fiche et le programme de « Horizon »   |
| `directeur2`  | Directeur de campagne | Corriger le programme de « Avenir »                |
| `etudiant1`   | Étudiant              | Consulter les listes validées                      |

`admin_demo` est aussi super-utilisateur : http://127.0.0.1:8000/admin/ permet de
créer élections, comptes et listes à la main.

## Ce que fait la partie C

**Administrateur** : créer une liste pour un directeur, valider ou refuser une
liste, valider un programme ou demander une correction (commentaire obligatoire).

**Directeur de campagne** : compléter la fiche de la liste (nom, slogan, logo,
membres avec photo), rédiger le programme (résumé, axes, PDF), soumettre la
liste et le programme à validation, voir les commentaires de l'administrateur.

**Étudiant** : consulter les listes validées et leurs programmes validés.

## Règles respectées

- Un programme n'est visible qu'après validation.
- Dès que le vote est ouvert (et après), la fiche et le programme ne sont plus
  modifiables : contrôle dans la vue **et** dans le formulaire.
- Une liste ou un programme déjà validé qu'on modifie doit être validé à nouveau.
- Chaque rôle n'accède qu'à ses pages (403 sinon, redirection vers la connexion
  si on n'est pas connecté).
- Logos et photos : 2 Mo maximum. Programme : PDF uniquement, 5 Mo maximum.
- Interface Bootstrap 5, utilisable sur smartphone.

## Tests

```bash
python manage.py test campagnes
```

## Fusion avec le dépôt du groupe

Ne copier dans le dépôt commun que ce qui appartient à la partie C :

1. Le dossier `campagnes/` **sans** `migrations/` : les migrations se créent
   avec `makemigrations` après la séance commune sur les modèles.
2. Le dossier `templates/` (`base.html`, `accueil.html`, `403.html`,
   `campagnes/`). Ne pas copier `templates/registration/login.html` si B a sa
   propre page de connexion.
3. **Ne pas copier** `config/`, `comptes/` ni `elections/` : ce sont des
   versions provisoires.
4. Dans le `settings.py` du groupe, ajouter :
   ```python
   from django.contrib.messages import constants as message_constants
   MEDIA_URL = "/media/"
   MEDIA_ROOT = BASE_DIR / "media"
   MESSAGE_TAGS = {message_constants.ERROR: "danger"}
   ```
5. Dans le `urls.py` du groupe, ajouter :
   ```python
   from campagnes.views import accueil
   path("", accueil, name="accueil"),
   path("campagnes/", include("campagnes.urls")),
   ```
   plus `urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)`.
6. À aligner avec les autres :
   - les valeurs de `Utilisateur.role` (`admin`, `directeur`, `etudiant`) ;
   - les valeurs de `Election.statut` (`vote_ouvert`, `clos`, `publie` ferment
     les modifications, voir `STATUTS_ELECTION_VERROUILLES` dans `campagnes/models.py`) ;
   - les routes `login` et `logout` utilisées par la barre de navigation ;
   - `campagnes/permissions.py` : remplacer `role_requis` par le décorateur de B.
