from users.models import CustomUser
from django import forms
from django.contrib.auth.forms import UserCreationForm


GENDER = (
    ("Male", "Male"),
    ("Female", "Female")
)

class CustomRegisterForm(UserCreationForm):
    photo = forms.ImageField(required=True)
    phone_number = forms.CharField(required=True, max_length=15, initial ="+996")
    email = forms.EmailField(required=True, max_length=100)
    gender = forms.ChoiceField(choices=GENDER, required=True)
    city = forms.CharField(required=True, max_length=100)

    class Meta:
        model = CustomUser
        fields = (
            "username",
            "email",
            "password1",
            "password2",
            "photo",
            "phone_number",
            "gender",
            "city"
                )
    def save(self, commit=True):
        user = super(CustomRegisterForm, self).save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user
    
