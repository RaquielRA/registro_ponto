from django.db import models
from django.utils import timezone

class RegistroPonto(models.Model):
    TIPOS_PONTO = [
        ('E', 'Entrada'),
        ('S', 'Saída'),
    ]
    
    funcionario = models.CharField(max_length=100)
    data_hora = models.DateTimeField(default=timezone.now) # Captura a hora atual
    tipo = models.CharField(max_length=1, choices=TIPOS_PONTO, default='E')

    def __str__(self):
        return f"{self.funcionario} - {self.tipo} - {self.data_hora.strftime('%d/%m %H:%M')}"
