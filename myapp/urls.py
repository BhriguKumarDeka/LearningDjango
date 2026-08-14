from django.urls import include, path, re_path
from . import views

urlpatterns = [
  path("__reload__/", include("django_browser_reload.urls")),
  # path('', views.home),
  path('index/', views.index),
  path('contact/', views.contact),
  path('about/', views.about),
  path('post/<name>/', views.post),
  # path('id/<int:id>/', views.id),
  path("blog/<slug:caption>", views.blog),
  # path("data/<int:id>/<slug:name>", views.data),
  path("cube/<int:num>", views.cube),
  path("calculate/<int:a>/<int:b>", views.calculator),
  
  #regular expressions
  re_path(r"^reggex/$", views.reggex),
  re_path(r"^nums/[0-9]+/$", views.nums),
  re_path(r"^lower/[a-z]+/$", views.lower),
  re_path(r"^upper/[A-Z]+/$", views.upper),
  re_path(r"^all/[A-Za-z0-9]+/$", views.all),
  re_path(r"^phone/[0-9]{10}/$", views.phone),
  re_path(r"^phone-num/[7-9]{1}[0-9]{9}/$", views.mobile),
  re_path(r"^student/(CSE|ECE|MCA)[0-9]{3}/$", views.id),
  re_path(r"^paper/\w/$", views.paper),
  
  
  path("home/", views.home),
  path("add/", views.add),
  
  #TASK
  path("admission/", views.admission),
]