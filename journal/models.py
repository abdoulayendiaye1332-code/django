from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):

    THEMES = [
        ('BUG', 'Bug'),
        ('SPRINT', 'Sprint'),
        ('VEILLE', 'Veille'),
    ]

    nom = models.CharField(
        max_length=20,
        choices=THEMES
    )

    def __str__(self):
        return self.nom


class Entry(models.Model):

    auteur = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    categorie = models.ForeignKey(
        Category,
        on_delete=models.CASCADE
    )

    titre = models.CharField(max_length=200)

    contenu = models.TextField()

    image = models.ImageField(
        upload_to='preuves/',
        blank=True,
        null=True
    )

    date_creation = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.titre