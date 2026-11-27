from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.messages.views import SuccessMessageMixin
from rest_framework import viewsets
from .models import Espacio, Cliente, Reserva
from .serializers import EspacioSerializer, ClienteSerializer, ReservaSerializer
from .forms import ClienteForm, EspacioForm, ReservaForm

# --- VISTA PÚBLICA ---
def bienvenida(request):
    return render(request, 'Bienvenido.html')

# --- API REST (Acumulativo) ---
class EspacioViewSet(viewsets.ModelViewSet):
    queryset = Espacio.objects.all()
    serializer_class = EspacioSerializer

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer

class ReservaViewSet(viewsets.ModelViewSet):
    queryset = Reserva.objects.all()
    serializer_class = ReservaSerializer

# ==========================================
# CRUD CLIENTES (CBV)
# ==========================================
class ClienteListView(ListView):
    model = Cliente
    template_name = 'coworking/cliente_list.html'
    context_object_name = 'clientes'

class ClienteDetailView(DetailView):
    model = Cliente
    template_name = 'coworking/cliente_detail.html'

class ClienteCreateView(SuccessMessageMixin, CreateView):
    model = Cliente
    form_class = ClienteForm
    template_name = 'coworking/cliente_form.html'
    success_url = reverse_lazy('cliente_list')
    success_message = "¡Cliente %(nombre)s creado exitosamente!"

class ClienteUpdateView(SuccessMessageMixin, UpdateView):
    model = Cliente
    form_class = ClienteForm
    template_name = 'coworking/cliente_form.html'
    success_url = reverse_lazy('cliente_list')
    success_message = "¡Cliente %(nombre)s actualizado correctamente!"

class ClienteDeleteView(DeleteView):
    model = Cliente
    template_name = 'coworking/cliente_confirm_delete.html'
    success_url = reverse_lazy('cliente_list')

# ==========================================
# CRUD ESPACIOS (CBV)
# ==========================================
class EspacioListView(ListView):
    model = Espacio
    template_name = 'coworking/espacio_list.html'
    context_object_name = 'espacios'

class EspacioDetailView(DetailView):
    model = Espacio
    template_name = 'coworking/espacio_detail.html'

class EspacioCreateView(SuccessMessageMixin, CreateView):
    model = Espacio
    form_class = EspacioForm
    template_name = 'coworking/espacio_form.html'
    success_url = reverse_lazy('espacio_list')
    success_message = "¡Espacio %(nombre)s creado exitosamente!"

class EspacioUpdateView(SuccessMessageMixin, UpdateView):
    model = Espacio
    form_class = EspacioForm
    template_name = 'coworking/espacio_form.html'
    success_url = reverse_lazy('espacio_list')
    success_message = "¡Espacio %(nombre)s actualizado correctamente!"

class EspacioDeleteView(DeleteView):
    model = Espacio
    template_name = 'coworking/espacio_confirm_delete.html'
    success_url = reverse_lazy('espacio_list')

# ==========================================
# CRUD RESERVAS (CBV)
# ==========================================
class ReservaListView(ListView):
    model = Reserva
    template_name = 'coworking/reserva_list.html'
    context_object_name = 'reservas'

class ReservaDetailView(DetailView):
    model = Reserva
    template_name = 'coworking/reserva_detail.html'

class ReservaCreateView(SuccessMessageMixin, CreateView):
    model = Reserva
    form_class = ReservaForm
    template_name = 'coworking/reserva_form.html'
    success_url = reverse_lazy('reserva_list')
    success_message = "¡Reserva creada exitosamente!"

class ReservaUpdateView(SuccessMessageMixin, UpdateView):
    model = Reserva
    form_class = ReservaForm
    template_name = 'coworking/reserva_form.html'
    success_url = reverse_lazy('reserva_list')
    success_message = "¡Reserva actualizada correctamente!"

class ReservaDeleteView(DeleteView):
    model = Reserva
    template_name = 'coworking/reserva_confirm_delete.html'
    success_url = reverse_lazy('reserva_list')