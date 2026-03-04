from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
import os


class HelloView(APIView):
    def get(self, request):
        APP_NAME = os.getenv('APP_NAME', 'Unknown')
        return Response({"message": "Hello, from " + APP_NAME + "!"})