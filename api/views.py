from django.shortcuts import render
from rest_framework import viewsets
from .serializer import ProgrammerSerializer
from .models import programmer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny

# Create your views here.
class ProtectedResourceView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        content = {
            'status': 'success',
            'message': 'Acceso autorizado a recurso protegido',
            'user': request.user.username
        }
        return Response(content)

# Vista de Plantilla (Sustituye la interfaz nativa de DRF)
def index_view(request):
    return render(request, 'api/programmers.html')
#Vista de API REST (Endpoint consumido en segundo plano)
class ProgrammerViewSet(viewsets.ModelViewSet):
    queryset = programmer.objects.all()
    serializer_class = ProgrammerSerializer
    permission_classes = [AllowAny]
    