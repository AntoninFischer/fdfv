from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Uzivatel, Film, Zanr, Hodnoceni

admin.site.register(Uzivatel, UserAdmin)
admin.site.register(Film)
admin.site.register(Zanr)
admin.site.register(Hodnoceni)