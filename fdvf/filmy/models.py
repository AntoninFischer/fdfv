from django.db import models
from django.contrib.auth.models import AbstractUser

class Uzivatel(AbstractUser):
    ROLE_CHOICES = [
        ('uzivatel', 'Uživatel'),
        ('admin', 'Admin'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='uzivatel')

    class Meta:
        db_table = 'filmy_uzivatel'

class Zanr(models.Model):
    nazev = models.CharField(max_length=100)

    def __str__(self):
        return self.nazev

class Film(models.Model):
    nazev = models.CharField(max_length=200)
    rok_vydani = models.IntegerField()
    delka_min = models.IntegerField()
    popis = models.TextField()
    zanr = models.ForeignKey(Zanr, on_delete=models.CASCADE)

    def __str__(self):
        return self.nazev

class Hodnoceni(models.Model):
    hodnota = models.IntegerField()
    film = models.ForeignKey(Film, on_delete=models.CASCADE)
    uzivatel = models.ForeignKey(Uzivatel, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.film} - {self.hodnota}"