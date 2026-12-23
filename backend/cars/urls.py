from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
urlpatterns=[
 path("",views.home,name="home"),
 path("register/",views.register,name="register"),
 path("login/",auth_views.LoginView.as_view(template_name="cars/login.html"),name="login"),
 path("logout/",auth_views.LogoutView.as_view(),name="logout"),
 path("dashboard/",views.dashboard,name="dashboard"),
 path("book/<int:car_id>/",views.book,name="book"),
 path("cancel/<int:pk>/",views.cancel,name="cancel"),
]
