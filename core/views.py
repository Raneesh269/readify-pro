from django.shortcuts import render,redirect
from credentials.models import Seller
from credentials.models import User
# Create your views here.

def home(request):
    return render(request,"core/index.html")

def contact(request):
    return render(request,"core/contact_us.html")




    return render(request, "seller_register.html")