from django import forms
from .models import CopaDelMundo

class CopaDelMundoForm(forms.ModelForm):
    class Meta:
        model = CopaDelMundo
        fields = ['nombre', 'descripcion', 'imagen', 'pais_sede', 'campeon', 'num_equipos', 'anio',  'maximo_goleador', 'figuras_destacadas']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Francia 1998'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'imagen': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'pais_sede': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'País sede'}),
            'campeon': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'País campeón'}),
            'num_equipos': forms.NumberInput(attrs={'class': 'form-control'}),
            'anio': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ej: 1998'}),
            'maximo_goleador': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Máximo goleador'}),
            'figuras_destacadas': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }