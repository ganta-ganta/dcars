from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from .models import Car,Booking
from .firebase import sync_booking
def home(request):
 return render(request,"cars/home.html",{"cars":Car.objects.filter(available=True)})
def register(request):
 form=UserCreationForm(request.POST or None)
 if request.method=="POST" and form.is_valid():
  user=form.save();login(request,user);return redirect("dashboard")
 return render(request,"cars/register.html",{"form":form})
@login_required
def dashboard(request):
 bookings=request.user.bookings.select_related("car").order_by("-created_at")
 return render(request,"cars/dashboard.html",{"bookings":bookings})
@login_required
def book(request,car_id):
 car=get_object_or_404(Car,pk=car_id,available=True)
 if request.method=="POST":
  from datetime import date
  start=date.fromisoformat(request.POST["pickup_date"]);end=date.fromisoformat(request.POST["return_date"])
  days=max(1,(end-start).days)
  b=Booking.objects.create(user=request.user,car=car,pickup_date=start,return_date=end,
   location=request.POST.get("location",""),phone=request.POST.get("phone",""),amount=car.price_per_day*days)
  b.firebase_id=sync_booking(b) or "";b.save(update_fields=["firebase_id"])
  messages.success(request,"Booking request sent");return redirect("dashboard")
 return render(request,"cars/book.html",{"car":car})
@login_required
def cancel(request,pk):
 b=get_object_or_404(Booking,pk=pk,user=request.user,status="Pending")
 b.status="Cancelled";b.save();sync_booking(b);return redirect("dashboard")
