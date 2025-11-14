from django.urls import path
from . import views

urlpatterns = [
    #Módulo de gestión de pacientes
    path('pacientes/', views.pacientes, name='pacientes'),

    #Módulo de contacto con el servicio de salud
    path('contacto_salud/', views.contacto_salud, name='contacto_salud'),

]



