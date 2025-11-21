from django import forms
from .models import VisaEnquiry

class EnquiryForm(forms.ModelForm):
    """
    This form handles visa enquiry submissions from the website.
    It is linked directly to the Enquiry model.
    """
    
    class Meta:
        model = VisaEnquiry
        fields = [
            'full_name',
            'email',
            'phone',
            'service',
            'destination_country',
            'message',
            'supporting_document',
        ]

        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your full name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your email'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your phone number'
            }),
            'service': forms.Select(attrs={
                'class': 'form-select',
            }),
            'destination_country': forms.Select(attrs={
                'class': 'form-select',
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write your message or enquiry details...',
                'rows': 4
            }),
            'supporting_document': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
        }

    # Optional: Custom validation example
    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if len(phone) < 10:
            raise forms.ValidationError("Please enter a valid 10-digit phone number.")
        return phone
