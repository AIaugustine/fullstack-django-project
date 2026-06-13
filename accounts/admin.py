from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User
from .forms import UserForm, UserEditForm

class UserAdmin(UserAdmin):
    add_form = UserForm
    edit_form = UserEditForm
    model = User
    list_display = [
        "email",
        "username",
        "is_staff",
        "is_active",
    ]

admin.site.register(User, UserAdmin)