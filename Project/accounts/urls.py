
from django import views
from django.urls import path
from .views import register, signup, login, login_user
from django.http import HttpResponse
from .views import *

def homePage(request):
    return HttpResponse('<h1>I am home page</h1>')



urlpatterns = [
   path('', homePage ),
   path('signup/', signup), #signup html page
   path('admin/',admin),
   path('login/',login), #login hmtl page
   path('register/', register ),
   path('loguser/', login_user ),
   path('dashboard/', dashboard)

]

# http://localhost:8000/accounts/dashboard

