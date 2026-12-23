from django.contrib import admin
from .models import Car,Booking
@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
 list_display=("name","type","price_per_day","available");list_editable=("available","price_per_day")
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
 list_display=("id","user","car","pickup_date","return_date","amount","status")
 list_filter=("status",);list_editable=("status",);search_fields=("user__email","phone")
