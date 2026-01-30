from django.urls import path
from . import views
# [. ] significa de aqui mismo
# [path] funcion
# [HttpResponse] clase
# creando la ruta
urlpatterns = [
    #   ruta, la vista, nombre para referenciar {opcional}
    # path("", views.indice, name="indice2"),
    path("", views.indice, name="inicio"),
    path("acerca/", views.acerca, name="acerca"),
    path("temario/", views.temario, name="temario"),
    path("saludo/<str:nombre>", views.saludo, name="saludo"),

    #path("saludito", views.saludo, name="saludo2"),
    #path("sonidito", views.sonido, name="sonido2"),
]

