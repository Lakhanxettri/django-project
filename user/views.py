from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework import serializers,response
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
# Create your views here.
class loginAPIview(APIView):
    def post(self,request):
        username = request.data.get("username")
        password = request.data.get("password")
        if username is None or password is None:
            raise serializers.ValidationError({"details":"Both the fields is required."})
        user = authenticate(username=username,password=password)
        if user:
            token,_ = Token.objects.get_or_create(user=user)
            return response.Response({"token":token.key ,"username":username},status=201)
        return response.Response({"details":"User does'nt exist"})
            