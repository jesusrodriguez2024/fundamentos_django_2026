from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.utils import timezone
# Create your views here.

def indice(request):
    return HttpResponse("estas en app rutas")

def ayuda(request):
    return HttpResponse(
        "Rutas disponibles: /rutas/hola/, /rutas/hola//, "
        "/rutas/suma///, /rutas/buscar/?q=..., /rutas/api/estado/"
    )

def hora_actual(request):
    ahora = timezone.localtime()
    return HttpResponse(f"🕒 Hora local: {ahora:%d/%m/%Y %H:%M:%S}")

def hola(request):
    return HttpResponse("Hola nadie")

def hola_nombre(request, nombre):
    return HttpResponse(f"Hola {nombre}")

def suma(request, a, b):
    return HttpResponse(f"La suma de:  {a} + {b} = {a + b}")

def buscar(request):
    q = request.GET.get("q","").strip()

    if not q:
        return HttpResponse("X dejaste vacio la cansulta")
    
    return HttpResponse(f"🔍 Buscando: {q}")

def metodo(request):
    if request.method == "GET":
        return HttpResponse("Estás usando GET ✅")
    if request.method == "POST":
        return HttpResponse("Estás usando POST ✅")
    return HttpResponse(f"Método no manejado: {request.method}", status=405)

def api_estado(request):
    data = {
        "estado": "ok",
        "app": "rutas",
        "ruta": request.path,
        "metodo": request.method,
    }
    return JsonResponse(data)


def edad(request, edad):
    if edad < 0 or edad > 120:
        return HttpResponse("Edad inválida", status=400)
    return HttpResponse(f"Edad válida: {edad}")


def tabla(request, n):
    res = ""
    
    for i in range(11):
        if i != 0:
            res += f"{n} x {i} = {n * i} <br>"

    return HttpResponse(res)

def par_impar(request, n):
    if (n%2) == 0:
        return HttpResponse("Es par")
    else:
        return HttpResponse("Es impar")
