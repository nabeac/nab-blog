from django import forms
from .models import User
from django.contrib.auth.forms import UserCreationForm

class ProfileForms(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user')

        super(ProfileForms, self).__init__(*args, **kwargs)

        self.fields['first_name'].help_text = "باید از حروف و کاراکتر های (_ .) استفاده شود."
        self.fields['last_name'].help_text = "باید از حروف و کاراکتر های (_ .) استفاده شود."

        if not user.is_superuser:
            self.fields['username'].disabled = True
            self.fields['email'].disabled = True
            self.fields['special_user'].disabled = True
            self.fields['is_author'].disabled = True

    class Meta:
        model = User
        fields = [
        'username', 'email', 'first_name', 'last_name',
        'special_user', 'is_author'
    ]



class AuthorProfileForm(forms.ModelForm):

    class Meta:
        model = User
        fields = [
            'bio',
            'title',
            'twitter',
            'instagram',
            'linkedin',
        ]

        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
            'title': forms.TextInput(attrs={'placeholder': 'عنوان شغلی'}),
            'twitter': forms.URLInput(attrs={'placeholder': 'https://twitter.com/...'}),
            'instagram': forms.URLInput(attrs={'placeholder': 'https://instagram.com/...'}),
            'linkedin': forms.URLInput(attrs={'placeholder': 'https://linkedin.com/in/...'}),
        }

class SignupForm(UserCreationForm):
    email = forms.EmailField(max_length=200)

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

