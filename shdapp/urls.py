from django.urls import path
from . import views
urlpatterns = [
    path('main/',views.home,name="main"),
    path('register/',views.register,name="register"),
    path('',views.login,name="login"),
    path('home/',views.home,name="home"),
    path('like/',views.like,name="like"),
]
