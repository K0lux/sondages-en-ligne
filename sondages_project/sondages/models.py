from django.db import models
from django.contrib.auth.models import User
from django.conf import settings

class Sondage(models.Model):
    titre = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    auteur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='sondages'
    )
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre

class Option(models.Model):
    sondage = models.ForeignKey(Sondage, related_name='options', on_delete=models.CASCADE)
    texte = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)

    def __str__(self):
        return self.texte
