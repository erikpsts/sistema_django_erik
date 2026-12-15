from django import forms
from .models import Evento


class EventoForm(forms.ModelForm):
    class Meta:
        model = Evento
        fields = ['nome', 'local', 'data_evento', 'horario']
        widgets = {
            'nome': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'id': "nome",
                    'required': True,
                }
            ),
            'local': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'id': "local",
                    'required': True,
                }
            ),
            'data_evento': forms.DateInput(
                format="%Y-%m-%d",
                attrs={
                    'type': "date",
                    'class': "form-control",
                    'id': "data_evento",
                    'required': True,
                },
            ),
            'horario': forms.TimeInput(
                format="%H:%M",
                attrs={
                    'type': "time",
                    'class': "form-control",
                    'id': "horario",
                    'required': True,
                },
            ),
        }