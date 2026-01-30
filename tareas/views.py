from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.utils import timezone
# Create your views here.

def indice(request):
    return HttpResponse("estas en app tareas")

def saludo(request):
    return HttpResponse("hola mundo, mi nombre es: Jesús Rodríguez García")

