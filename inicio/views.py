from django.shortcuts import render
from django.http import HttpResponse
from django.utils import timezone
# Create your views here.

# def indice(request):
#     return HttpResponse("Hola 🦁🦁 Estás en la app 'inicio'.")

# def sonido(request):
#     return HttpResponse(" grrrrrrrr 🦁🦁")

# def saludo(request):
#     return HttpResponse("Soy el rey de la selva")

def indice(request):
    contexto = {
        "ahora": timezone.localtime(),
        "temas": ["extends/base", "blocks", "variables {{ }}", "tags {% %}", "for/if"],
        "modo": "practica",
    }
    # enviar al template
    # render(peticion, donde es la ubicacion de la plantilla html, )
    return render(request, "inicio/inicio.html", contexto)

def acerca(request):
    return render(request, "inicio/acerca.html")

def temario(request):
    return render(request, "inicio/temario.html")

def saludo(request, nombre):
    mensajes = [
        "1. Introducción",
        "2. Objetivo",
        "3. Descripción del problema",
        "4. Conclusión",
        "Autor: Jesús Rodríguez"
    ]

    contexto = {
        "nombre": nombre,
        "mensajes": mensajes
    }
    # pasar al template
    return render(request, "inicio/saludo.html", contexto)