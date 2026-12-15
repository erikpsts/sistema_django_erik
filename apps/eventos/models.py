from django.db import models


class Evento(models.Model):
    codigo_evento = models.AutoField(primary_key=True)
    nome = models.CharField(max_length=120, null=False, blank=False)
    local = models.CharField(max_length=150, null=False, blank=False)
    data_evento = models.DateField(null=False, blank=False)
    horario = models.TimeField(null=False, blank=False)

    def __str__(self):
        return self.nome