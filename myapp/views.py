from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
  return HttpResponse("Hello Django")

def index(request):
  return HttpResponse('Index Page')

def contact(request):
  return HttpResponse('Contact Page')

def about(request):
  return HttpResponse('About Page')

def post(request, name):
  return HttpResponse(f"I am {name}")

def id(request, id):
  return HttpResponse(f"my id : {id}")

def blog(request, caption):
  return HttpResponse(f"This is the caption of the blog: {caption}")

def data(request, id, name):
  return HttpResponse(f"Employee id: {id} <br> Employee name: {name}")

def cube(request, num):
  return HttpResponse(f"Cube of {num}: {num * num * num}")

def calculator(request, a, b):
  return HttpResponse(f"Addition= {a+b} <br> Subtraction= {a-b} <br> Multiplication= {a*b} <br> Divison= {a/b}")