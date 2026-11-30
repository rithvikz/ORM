from django.db import models

class Swiggy(models.Model):
    restaurant_id = models.IntegerField()
    restaurant_name = models.CharField(max_length=100)
    food_name = models.CharField(max_length=100)
    price = models.IntegerField()
    rating = models.DecimalField(max_digits=3, decimal_places=1)