from django.urls import path
from . import views

urlpatterns = [
    path("", views.indice, name="tareas_indice"),
    path("saludo/", views.saludo, name='tareas_saludo'),
    ##path("hora/", views.hora_actual, name='rutas_hora'),

]