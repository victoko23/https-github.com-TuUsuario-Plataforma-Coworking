from django import forms
from .models import Cliente, Espacio, Reserva

class BaseTailwindForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({'class': 'w-4 h-4 text-primary bg-slate-100 border-slate-300 rounded focus:ring-primary'})
            elif isinstance(field.widget, forms.Select):
                field.widget.attrs.update({'class': 'w-full px-4 py-2.5 rounded-lg border border-slate-300 focus:ring-2 focus:ring-primary outline-none bg-white'})
            else:
                field.widget.attrs.update({'class': 'w-full px-4 py-2.5 rounded-lg border border-slate-300 focus:ring-2 focus:ring-primary outline-none'})

class ClienteForm(BaseTailwindForm):
    class Meta:
        model = Cliente
        fields = ['nombre', 'rut', 'email', 'telefono']
        widgets = {
            'nombre': forms.TextInput(attrs={'placeholder': 'Ej: Juan Pérez'}),
            'rut': forms.TextInput(attrs={'placeholder': 'Ej: 12345678-9'}),
            'email': forms.EmailInput(attrs={'placeholder': 'correo@ejemplo.com'}),
            'telefono': forms.TextInput(attrs={'placeholder': '+56912345678'}),
        }

class EspacioForm(BaseTailwindForm):
    class Meta:
        model = Espacio
        fields = ['nombre', 'tipo', 'capacidad', 'precio_por_hora', 'disponible', 'habilitado']
        widgets = {
            'nombre': forms.TextInput(attrs={'placeholder': 'Nombre del espacio'}),
            'precio_por_hora': forms.NumberInput(attrs={'step': '0.01', 'placeholder': 'Ej: 15000'}),
        }

class ReservaForm(BaseTailwindForm):
    class Meta:
        model = Reserva
        fields = ['cliente', 'espacio', 'fecha_reserva', 'estado']
        widgets = {
            'fecha_reserva': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }