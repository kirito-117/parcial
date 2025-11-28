from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def vista(request):
    return render(request, "home.html")

def contaacto1(request):
    return render(request, "contacto.html")