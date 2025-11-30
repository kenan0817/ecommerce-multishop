from django.shortcuts import render

# Create your views here.
def contact(request):
    return render(request, 'contact.html')

def login_view(request):
    return render(request, 'login.html')

def register_view(request):
    return render(request, 'register.html')

def wishlist(request):
    return render(request, 'wishlist.html')

def basket(request):
    return render(request, 'basket.html')