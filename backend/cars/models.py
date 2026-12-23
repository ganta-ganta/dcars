from django.db import models
from django.contrib.auth.models import User
class Car(models.Model):
 name=models.CharField(max_length=120); type=models.CharField(max_length=120,blank=True)
 price_per_day=models.PositiveIntegerField(); available=models.BooleanField(default=True)
 created_at=models.DateTimeField(auto_now_add=True)
 def __str__(self): return self.name
class Booking(models.Model):
 STATUS=[("Pending","Pending"),("Confirmed","Confirmed"),("Completed","Completed"),("Cancelled","Cancelled")]
 user=models.ForeignKey(User,on_delete=models.CASCADE,related_name="bookings")
 car=models.ForeignKey(Car,on_delete=models.PROTECT)
 pickup_date=models.DateField(); return_date=models.DateField()
 location=models.CharField(max_length=200,blank=True); phone=models.CharField(max_length=30,blank=True)
 amount=models.PositiveIntegerField(); status=models.CharField(max_length=20,choices=STATUS,default="Pending")
 firebase_id=models.CharField(max_length=100,blank=True)
 created_at=models.DateTimeField(auto_now_add=True)
 def __str__(self): return f"#{self.pk} {self.car} {self.status}"
