from django.db import models

class CopaDelMundo(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    imagen = models.ImageField(upload_to='copas/', blank=True, null=True)
    pais_sede = models.CharField(max_length=100)
    campeon = models.CharField(max_length=100)
    num_equipos = models.IntegerField(default=32)
    anio = models.IntegerField()
    maximo_goleador = models.CharField(max_length=100, blank=True, null=True)
    figuras_destacadas = models.TextField(blank=True, null=True)

    
    def __str__(self):
        return self.nombre

    class Meta:
        ordering = ['-anio']
        verbose_name = "Copa del Mundo"
        verbose_name_plural = "Copas del Mundo"
