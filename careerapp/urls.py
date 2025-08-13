from django.urls import path
from .import views

urlpatterns=[
    path('',views.home),
    path('reg/',views.register),
    path('log/',views.login),
    path('dash/',views.dashboard),
    path('profile/',views.profile),
    path('joblist/',views.joblist),
    path('jobdetails/',views.jobdetails),
    path('app/',views.apphistory),
    path('footer/',views.footer)
]