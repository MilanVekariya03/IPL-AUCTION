from django.contrib import admin
from .models import Players_data, Team_data, News, UserProfile
# Register your models here.
admin.site.register(Players_data)
admin.site.register(Team_data)
admin.site.register(News)

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone_number', 'city', 'created_at']
    list_filter = ['city', 'created_at']
    search_fields = ['user__username', 'user__email', 'phone_number', 'city']
    readonly_fields = ['created_at', 'updated_at']