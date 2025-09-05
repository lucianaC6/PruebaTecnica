from django.db import models

class Contrato(models.Model):
    id = models.BigAutoField(primary_key=True)
    nombre_cliente = models.CharField(max_length=255)
    monto = models.DecimalField(max_digits=15, decimal_places=2)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    alcance_contrato = models.CharField(max_length=600)
    estado = models.CharField(max_length=50, null=True, blank=True)

    class Meta:
        db_table = 'contratos'
        ordering = ['id']

    def __str__(self):
        return f"{self.id} - {self.nombre_cliente}"
