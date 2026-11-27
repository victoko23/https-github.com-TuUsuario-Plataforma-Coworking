from django.urls import path, include
from rest_framework import routers
from . import views

# Enrutador API
enrutador = routers.DefaultRouter()
enrutador.register(r'espacios', views.EspacioViewSet)
enrutador.register(r'clientes', views.ClienteViewSet)
enrutador.register(r'reservas', views.ReservaViewSet)

urlpatterns = [
    # Rutas API (Acumulativo)
    path('api/', include(enrutador.urls)),

    # Rutas Web CRUD - Clientes
    path('clientes/', views.ClienteListView.as_view(), name='cliente_list'),
    path('clientes/nuevo/', views.ClienteCreateView.as_view(), name='cliente_create'),
    path('clientes/<int:pk>/', views.ClienteDetailView.as_view(), name='cliente_detail'),
    path('clientes/<int:pk>/editar/', views.ClienteUpdateView.as_view(), name='cliente_update'),
    path('clientes/<int:pk>/eliminar/', views.ClienteDeleteView.as_view(), name='cliente_delete'),

    # Rutas Web CRUD - Espacios
    path('espacios/', views.EspacioListView.as_view(), name='espacio_list'),
    path('espacios/nuevo/', views.EspacioCreateView.as_view(), name='espacio_create'),
    path('espacios/<int:pk>/', views.EspacioDetailView.as_view(), name='espacio_detail'),
    path('espacios/<int:pk>/editar/', views.EspacioUpdateView.as_view(), name='espacio_update'),
    path('espacios/<int:pk>/eliminar/', views.EspacioDeleteView.as_view(), name='espacio_delete'),

    # Rutas Web CRUD - Reservas
    path('reservas/', views.ReservaListView.as_view(), name='reserva_list'),
    path('reservas/nueva/', views.ReservaCreateView.as_view(), name='reserva_create'),
    path('reservas/<int:pk>/', views.ReservaDetailView.as_view(), name='reserva_detail'),
    path('reservas/<int:pk>/editar/', views.ReservaUpdateView.as_view(), name='reserva_update'),
    path('reservas/<int:pk>/eliminar/', views.ReservaDeleteView.as_view(), name='reserva_delete'),
]