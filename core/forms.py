from django import forms

from .models import ContactEnquiry

class ContactEnquiryForm(forms.ModelForm):

    class Meta:

        model = ContactEnquiry

        fields = [
            'name',
            'email',
            'phone',
            'subject',
            'message',
        ]

        widgets = {

            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your full name',
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your email',
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number',
            }),

            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter subject',
            }),

            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Enter your message',
            }),
        }

    def clean_phone(self):

        phone = self.cleaned_data['phone'].strip()

        normalized = (
            phone.replace('+', '', 1)
            .replace('-', '')
            .replace(' ', '')
        )

        if not normalized.isdigit() or not 7 <= len(normalized) <= 15:

            raise forms.ValidationError(
                'Please enter a valid phone number.'
            )

        return phone