from django.urls import path, include
from rest_framework import routers
from rest_framework.routers import DefaultRouter
from api import views




router = routers.DefaultRouter() # este elemento enrutador permite manejar multiples rutas.
# esta es la base del conjunto de rutas o la raiz de las rutas
# aca se manejan las rutas o ENDsPOINTS que pueda tener tu API
router.register(r'programmers', views.ProgrammerViewSet)
# la r permite que no se interprete como un salto de linea o como un escape de caracter
# usamos la r para indicar que no tome los caracteres como \n o \t que es un salto de linea o una tabulacion, es un formato tipo RAW de python.
# 'programmers' es un ENDPOINT
urlpatterns = [
    #vista principal expuesta al usuario (HTML)
    path('', views.index_view, name='index'),
    #endpoints consumidos de forma asincrona
    path('', include(router.urls)),
    # la ruta base va a incluir todos los elementos que tenga el router que hemos creado en URLS
    # esta es la lista de URLS que maneja ROUTER en sus elementos URLS
   
]
