from django import forms
from .models import WaterOrder


class WaterOrderForm(forms.ModelForm):
    class Meta:
        model = WaterOrder
        fields = [
            'first_name',
            'last_name',
            'email',
            'phone',
            'address',
            'delivery_months',
            'bottle_volume',
        ]

        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'delivery_months': forms.Select(attrs={'class': 'form-control'}),
            'bottle_volume': forms.Select(attrs={'class': 'form-control'}),
        }