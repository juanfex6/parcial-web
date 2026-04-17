

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import CopaDelMundo
from .forms import CopaDelMundoForm

# Create your views here.
def index(request):
    return render(request, 'modulo/index.html')


# ── AUTH ──────────────────────────────────────────────
def login_view(request):
    if request.user.is_authenticated:
        return redirect('copa_list')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('copa_list')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')
    return render(request, 'modulo/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


# ── CRUD ──────────────────────────────────────────────
@login_required(login_url='login')
def copa_list(request):
    copas = CopaDelMundo.objects.all()
    # Filtro por año o campeón
    anio = request.GET.get('anio', '')
    campeon = request.GET.get('campeon', '')
    if anio:
        copas = copas.filter(anio=anio)
    if campeon:
        copas = copas.filter(campeon__icontains=campeon)
    return render(request, 'modulo/lista.html', {'copas': copas, 'anio': anio, 'campeon': campeon})


@login_required(login_url='login')
def copa_detail(request, pk):
    copa = get_object_or_404(CopaDelMundo, pk=pk)
    return render(request, 'modulo/detalle.html', {'copa': copa})


@login_required(login_url='login')
def copa_create(request):
    form = CopaDelMundoForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request, '¡Copa del Mundo registrada exitosamente!')
        return redirect('copa_list')
    return render(request, 'modulo/formulario.html', {'form': form, 'titulo': 'Registrar Copa del Mundo'})


@login_required(login_url='login')
def copa_edit(request, pk):
    copa = get_object_or_404(CopaDelMundo, pk=pk)
    form = CopaDelMundoForm(request.POST or None, request.FILES or None, instance=copa)
    if form.is_valid():
        form.save()
        messages.success(request, '¡Copa del Mundo actualizada exitosamente!')
        return redirect('copa_list')
    return render(request, 'modulo/formulario.html', {'form': form, 'titulo': 'Editar Copa del Mundo'})


@login_required(login_url='login')
def copa_delete(request, pk):
    copa = get_object_or_404(CopaDelMundo, pk=pk)
    if request.method == 'POST':
        copa.delete()
        messages.success(request, '¡Copa del Mundo eliminada exitosamente!')
        return redirect('copa_list')
    return render(request, 'modulo/confir_elim.html', {'copa': copa})