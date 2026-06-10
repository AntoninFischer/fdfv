from django.contrib import admin
from django.urls import path
from filmy import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.seznam_filmu, name='seznam_filmu'),
    path('film/<int:pk>/', views.detail_filmu, name='detail_filmu'),
    path('registrace/', views.registrace, name='registrace'),
    path('prihlaseni/', views.prihlaseni, name='prihlaseni'),
    path('odhlaseni/', views.odhlaseni, name='odhlaseni'),
]