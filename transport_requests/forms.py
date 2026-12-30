from django import forms
from django.utils import timezone

from .models import QuoteRequest


class QuoteRequestForm(forms.ModelForm):

    class Meta:
        model = QuoteRequest

        fields = [
            'customer_name',
            'email',
            'phone',
            'pickup_address',
            'delivery_address',
            'cargo_description',
            'weight',
            'pickup_date',
        ]

        widgets = {
            'customer_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter full name',
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email address',
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number',
            }),

            'pickup_address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter pickup address',
            }),

            'delivery_address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter delivery address',
            }),

            'cargo_description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Describe your cargo',
            }),

            'weight': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter weight in kg',
                'min': '0.01',
                'step': '0.01',
            }),

            'pickup_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
            }),
        }

    def clean_phone(self):
        phone = self.cleaned_data['phone'].strip()
        normalized = phone.replace('+', '', 1).replace('-', '').replace(' ', '')

        if not normalized.isdigit() or not 7 <= len(normalized) <= 15:
            raise forms.ValidationError('Enter a valid phone number.')

        return phone

    def clean_weight(self):
        weight = self.cleaned_data['weight']

        if weight <= 0:
            raise forms.ValidationError(
                'Weight must be greater than zero.'
            )

        return weight

    def clean_pickup_date(self):
        pickup_date = self.cleaned_data['pickup_date']

        if pickup_date < timezone.localdate():
            raise forms.ValidationError(
                'Pickup date cannot be in the past.'
            )

        return pickup_date