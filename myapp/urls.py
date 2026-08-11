from django.urls import path
from . import views

urlpatterns = [
  path('', views.home),
  path('index/', views.index),
  path('contact/', views.contact),
  path('about/', views.about),
  path('post/<name>/', views.post),
  path('id/<int:id>/', views.id),
  path("blog/<slug:caption>", views.blog),
  path("data/<int:id>/<slug:name>", views.data),
  path("cube/<int:num>", views.cube),
  path("calculate/<int:a>/<int:b>", views.calculator),
]