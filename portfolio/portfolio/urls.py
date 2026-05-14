from django.urls import path
from . import views

app_name = 'portfolio'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('skills/', views.skills, name='skills'),
    path('works/', views.works, name='works'),
    path('projects/', views.projects, name='projects'),
    path('contact/', views.contact, name='contact'),
]
