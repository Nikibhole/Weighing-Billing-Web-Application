from django.shortcuts import render
from rest_framework_simplejwt.tokens import Token

from .models import User
from .serializers import RegisterSerializers
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import generics,permissions
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainSerializer, AuthUser


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializers
    permission_classes = [permissions.AllowAny]


class MyTokenSerializer(TokenObtainSerializer):
    @classmethod
    def get_token(cls, user):
        token=super().get_token(user)
        token['role']=user.role
        return token

    def validate(self,attr):
        data=super().validate(attr)
        data['user']={"username":self.user.username,"role":self.user.role}
        return data

class MyTokenView(TokenObtainPairView):
    serializer_class= MyTokenSerializer

class MyView(APIView):
    def get(self,request):
        u=request.user
        return Response({"username":u.username,"email":u.email,"role":u.role})
