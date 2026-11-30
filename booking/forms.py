
from django import forms
from .models import Reservation


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ("equipment", "start", "end", "purpose")

        labels = {
            "equipment": "Оборудование",
            "start": "Дата и время начала",
            "end": "Дата и время окончания",
            "purpose": "Цель бронирования",
        }

        widgets = {
            "equipment": forms.Select(
                attrs={"class": "form-select"}
            ),
            "start": forms.DateTimeInput(
                attrs={
                    "type": "datetime-local",
                    "class": "form-control"
                },
                format="%Y-%m-%dT%H:%M"
            ),
            "end": forms.DateTimeInput(
                attrs={
                    "type": "datetime-local",
                    "class": "form-control"
                },
                format="%Y-%m-%dT%H:%M"
            ),
            "purpose": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Укажите цель бронирования"
                }
            ),
        }
