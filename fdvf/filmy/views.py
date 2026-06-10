from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .models import Film, Zanr, Hodnoceni, Uzivatel
from .forms import RegistraceForm, HodnoceniForm

def seznam_filmu(request):
    filmy = Film.objects.all()
    return render(request, 'filmy/seznam_filmu.html', {'filmy': filmy})

def detail_filmu(request, pk):
    film = get_object_or_404(Film, pk=pk)
    hodnoceni = Hodnoceni.objects.filter(film=film)
    form = HodnoceniForm()
    if request.method == 'POST' and request.user.is_authenticated:
        form = HodnoceniForm(request.POST)
        if form.is_valid():
            h = form.save(commit=False)
            h.film = film
            h.uzivatel = request.user
            h.save()
            return redirect('detail_filmu', pk=pk)
    return render(request, 'filmy/detail_filmu.html', {'film': film, 'hodnoceni': hodnoceni, 'form': form})

def registrace(request):
    if request.method == 'POST':
        form = RegistraceForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('seznam_filmu')
    else:
        form = RegistraceForm()
    return render(request, 'filmy/registrace.html', {'form': form})

def prihlaseni(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('seznam_filmu')
    return render(request, 'filmy/prihlaseni.html')

def odhlaseni(request):
    logout(request)
    return redirect('seznam_filmu')