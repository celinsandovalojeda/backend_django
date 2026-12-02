from rest_framework import serializers
from .models import programmer
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView

class ProgrammerSerializer(serializers.ModelSerializer):
    class Meta:
        model = programmer
        # fields = ('fullname', 'languaje', 'is_active') aca podemos traer cualquier atributo del modelo o campo
        fields = '__all__'
        # con la opcion de '_all_' nos traemos todo para ver y tener acceso a todo el registro de cada programador

class CustomTokenObtainPirSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['username'] = user.username
        token['email'] = user.email
        token['is_staff'] = user.is_staff

        return token 

class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPirSerializer
    