from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin
from .models import Pet, PetType, Task, CareTip, Feedback, ServiceBooking


# ===========================
# CUSTOM USER ADMIN
# ===========================
class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'email', 'date_joined', 'is_active', 'last_login']
    list_filter = ['is_staff', 'is_active', 'date_joined']
    ordering = ['-date_joined']  # Newest users first


# ===========================
# PET TYPE ADMIN
# ===========================
@admin.register(PetType)
class PetTypeAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']


# ===========================
# PET ADMIN
# ===========================
@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ['name', 'pet_type', 'owner', 'age']
    list_filter = ['pet_type', 'owner']
    search_fields = ['name', 'owner__username']


# ===========================
# TASK ADMIN
# ===========================
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['name', 'pet', 'time', 'completed']
    list_filter = ['completed', 'pet']
    search_fields = ['name', 'pet__name']


# ===========================
# CARE TIP ADMIN
# ===========================
@admin.register(CareTip)
class CareTipAdmin(admin.ModelAdmin):
    list_display = ['title', 'pet_type']
    list_filter = ['pet_type']
    search_fields = ['title', 'content']


# ===========================
# FEEDBACK ADMIN
# ===========================
@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ['user', 'pet', 'content_preview']
    list_filter = ['user', 'pet']
    search_fields = ['user__username', 'pet__name', 'content']

    def content_preview(self, obj):
        return obj.content[:50] + '...' if len(obj.content) > 50 else obj.content

    content_preview.short_description = 'Content'


# ===========================
# SERVICE BOOKING ADMIN
# ===========================
@admin.register(ServiceBooking)
class ServiceBookingAdmin(admin.ModelAdmin):
    list_display = ['service', 'user', 'pet', 'date', 'time', 'created_at']
    list_filter = ['service', 'date', 'user']
    search_fields = ['user__username', 'pet__name', 'service']
    readonly_fields = ['created_at']
    ordering = ['-created_at']

    fieldsets = (
        ('Booking Information', {
            'fields': ('service', 'user', 'pet')
        }),
        ('Schedule', {
            'fields': ('date', 'time')
        }),
        ('Additional Information', {
            'fields': ('notes', 'created_at')
        }),
    )


# ===========================
# REGISTER USER ADMIN
# ===========================
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)