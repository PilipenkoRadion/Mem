from django.contrib import admin

# Register your models here.
from django.contrib.auth.admin import UserAdmin
from .models import CustomerUser

class CustomerUserAdmin(UserAdmin):
    model = CustomerUser
    list_display = ["username", "email", "first_name", "last_name", "age", "phone_number"]
    fieldsets = UserAdmin.fieldsets + (
    (None, {"fields": ("age", "phone_number", "description")}),
)
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {"fields": ("age", "phone_number", "description")}),
    )
admin.site.register(CustomerUser, CustomerUserAdmin)