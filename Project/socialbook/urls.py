
from django import views
from django.contrib import admin

from django.shortcuts import redirect, render
from django.urls import path, include
def homepage(request):
    return render(request,'accounts/home.html')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('',homepage)
]


# http://localhost:8000/accounts