from django.contrib import admin
from .models import CopaDelMundo

# Register your models here.

@admin.register(CopaDelMundo)
class CopaDelMundoAdmin(admin.ModelAdmin):
    # Columnas visibles en la lista del admin
    list_display = ['nombre', 'pais_sede', 'campeon', 'anio', 'num_equipos', 'maximo_goleador']
    
    # Filtros del panel derecho
    list_filter = ['anio', 'campeon']
    
    # Barra de búsqueda
    search_fields = ['nombre', 'campeon', 'pais_sede', 'maximo_goleador']
    
    # Cómo se agrupan los campos en el formulario del admin
    fieldsets = (
        ('Información General', {
            'fields': ('nombre', 'descripcion', 'imagen', 'anio')
        }),
        ('Sede y Resultados', {
            'fields': ('pais_sede', 'campeon', 'num_equipos')
        }),
        ('Figuras del Torneo', {
            'fields': ('maximo_goleador', 'figuras_destacadas')
        }),
    )
