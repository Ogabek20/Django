from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from .models import Event


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'date', 'location', 'category', 'description', 'image']
        labels = {
            'title': 'Tadbir nomi',
            'date': 'Sana',
            'location': 'Joylashuv',
            'category': 'Kategoriya',
            'description': 'Tavsif',
            'image': 'Rasm',
        }
        help_texts = {
            'image': 'Ixtiyoriy. JPG yoki PNG formatdagi rasm yuklang.',
        }
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'description': forms.Textarea(
                attrs={'rows': 4, 'placeholder': 'Tadbir haqida qisqacha...'}
            ),
        }


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label='Foydalanuvchi nomi',
        widget=forms.TextInput(attrs={'autofocus': True}),
    )
    password = forms.CharField(
        label='Parol',
        strip=False,
        widget=forms.PasswordInput,
    )


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=False, label='Email')

    class Meta:
        model = User
        fields = ('username', 'email')
        labels = {'username': 'Foydalanuvchi nomi'}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].help_text = (
            'Ko‘pi bilan 150 ta belgi. Faqat harflar, raqamlar va @/./+/-/_ ishlatiladi.'
        )
        self.fields['password1'].label = 'Parol'
        self.fields['password1'].help_text = 'Parol kamida 8 ta belgidan iborat bo‘lsin.'
        self.fields['password2'].label = 'Parolni tasdiqlang'
        self.fields['password2'].help_text = 'Tekshirish uchun parolni qayta kiriting.'
