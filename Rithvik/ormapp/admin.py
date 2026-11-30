from django.contrib import admin
from .models import Swiggy

class SwiggyAdmin(admin.ModelAdmin):
    list_display = ('restaurant_id', 'restaurant_name', 'food_name', 'price', 'rating')

admin.site.register(Swiggy, SwiggyAdmin)