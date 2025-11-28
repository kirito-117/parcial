from django.urls import path
from.import views

urlpatterns = [
    path("holle/", views.vista, name="pirncipal"),
    path("index/",views.contaacto1, name="secundadrio"),
]