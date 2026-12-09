
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class RegisterForm(UserCreationForm):
    email = forms.EmailField(
        label='邮箱',
        required=True,
        help_text='请输入有效的邮箱地址'
    )

    class Meta:
        model = User
        fields = ['username','email','password1','password2']
        labels = {
            'username': '用户名',
        }
