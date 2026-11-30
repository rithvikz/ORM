# Ex02 Django ORM Web Application
## Date: 30.11.2026

## AIM
To develop a Django application to manage an online food delivery platform like Zomato/Swiggy using Object Relational Mapping (ORM).


## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Execute Django admin and create details for 10 books

## PROGRAM

'''
admin.py
from django.contrib import admin
from .models import Swiggy

class SwiggyAdmin(admin.ModelAdmin):
    list_display = ('restaurant_id', 'restaurant_name', 'food_name', 'price', 'rating')

admin.site.register(Swiggy, SwiggyAdmin)

models.py

from django.db import models

class Swiggy(models.Model):
    restaurant_id = models.IntegerField()
    restaurant_name = models.CharField(max_length=100)
    food_name = models.CharField(max_length=100)
    price = models.IntegerField()
    rating = models.DecimalField(max_digits=3, decimal_places=1)
    
'''


## OUTPUT

<img width="1432" height="836" alt="fwdexp2" src="https://github.com/user-attachments/assets/f9b37d99-47af-4446-87b2-a19dc11aaafd" />

## RESULT
Thus the program for creating E-commerce website database using ORM hass been executed successfully
