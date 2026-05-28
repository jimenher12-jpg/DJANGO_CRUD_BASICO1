from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Hoja
from .forms import HojaForm   
# Create your views here.

def inicio(request):
    return render(request, 'paginas/inicio.html')

def nosotros(request):
    return render(request, 'paginas/nosotros.html')

def hojas(request):
    #return render(request, 'hojas/index.html')
    hojas=Hoja.objects.all()
    return render(request, 'hojas/index.html',{'hojas':hojas})

def crearh(request):
    #return render(request, 'hojas/crearh.html')
    formulario=HojaForm()

def editarh(request):
    return render(request, 'hojas/editarh.html')
    