from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('colleges/', views.colleges, name='colleges'),
    path('colleges/<str:college>/', views.college_logo, name='college_logo'),
    path('students/', views.students, name='students'),

]
