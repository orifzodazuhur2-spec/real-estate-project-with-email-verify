from django.contrib import admin
from .models import EmailCode, User
from django.contrib.auth.admin import UserAdmin

admin.site.register(EmailCode)

class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'email', 'phone']
    fieldsets = UserAdmin.fieldsets + (
        ('Extra', {'fields': ['phone', 'avatar']}),
    )

admin.site.register(User, CustomUserAdmin)