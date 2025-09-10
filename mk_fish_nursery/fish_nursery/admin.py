from django.contrib import admin
from .models import Tank, BabyFish, Caretaker, CareSchedule

@admin.register(Tank)
class TankAdmin(admin.ModelAdmin):
    list_display = ('name', 'capacity', 'water_type', 'location')
    search_fields = ('name', 'location')
    list_filter = ('water_type',)

@admin.register(BabyFish)
class BabyFishAdmin(admin.ModelAdmin):
    list_display = ('species', 'tank', 'health_status', 'birth_date')
    search_fields = ('species',)
    list_filter = ('health_status', 'tank')

@admin.register(Caretaker)
class CaretakerAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'experience_years')
    search_fields = ('name', 'phone')

@admin.register(CareSchedule)
class CareScheduleAdmin(admin.ModelAdmin):
    list_display = ('date', 'task', 'tank', 'caretaker')
    list_filter = ('task', 'date', 'tank')
    search_fields = ('notes',)
