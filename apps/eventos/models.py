from django.db import models

# Create your models here.
class Evento(models.Model):
    codigo_evento = models.AutoField(primary_key=True)
    nome = models.CharField(null=False, blank=False)
    local = models.CharField(null=False, blank=False)
    data_evento = models.DataField(null=False, blank=False)

    def __str__(self):
        return self.nome