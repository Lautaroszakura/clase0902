from django.urls import path

from producto import views

app_name="producto"

urlpatterns = [
    path("",views.producto_list, name="lista"),
]