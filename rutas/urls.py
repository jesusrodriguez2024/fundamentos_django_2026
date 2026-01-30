from django.urls import path
from . import views

urlpatterns = [
    path("", views.indice, name="rutas_indice"),
    path("ayuda/", views.ayuda, name='rutas_ayuda'),
    path("hora/", views.hora_actual, name='rutas_hora'),

]

urlpatterns += [
    path("hola/", views.hola, name='rutas_hola'),
    path("hola/<str:nombre>/", views.hola_nombre, name='rutas_hola_nombre'),
    path("suma/<int:a>/<int:b>/", views.suma, name='rutas_suma'),
    path("buscar/", views.buscar, name='rutas_buscar'),
    path("metodo/", views.metodo, name='rutas_metodo'),
    path("edad/<int:edad>/", views.edad, name='rutas_edad'),
    path("tabla/<int:n>/", views.tabla, name='rutas_tabla'),
    path("par-impar/<int:n>/", views.par_impar, name='rutas_par_impar'),
]

urlpatterns += [
    path("api/estado/", views.api_estado, name="rutas_api_estado"),
]

