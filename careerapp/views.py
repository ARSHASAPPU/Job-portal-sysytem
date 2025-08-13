from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')
def register(request):
    return render(request,'register.html')
def login(request):
    return render(request,'login.html')
def dashboard(request):
    return render(request,'dashboard.html')
def profile(request):
    return render(request,'profile.html')
def joblist(request):
    return render(request,'joblist.html')
def jobdetails(request):
    return render(request,'jobdetails.html')
def apphistory(request):
    return render(request,'application.html')
def footer(request):
    return render(request,'footer.html')