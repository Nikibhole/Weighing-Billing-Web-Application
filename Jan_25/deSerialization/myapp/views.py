from django.http import HttpResponse
from django.shortcuts import render
import io
from rest_framework.parsers import JSONParser
from rest_framework.renderers import JSONRenderer
from .serializers import EmpSerializer
from django.views.decorators.csrf import csrf_exempt
from .models import Emp


@csrf_exempt
def add(request):
    if request.method == "POST":
        json_data = request.body
        stream = io.BytesIO(json_data)
        pythondata = JSONParser().parse(stream)
        serializer = EmpSerializer(data=pythondata)
        if serializer.is_valid():
            serializer.save()
            res = {'message': 'Data created'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type="application/json")
        else:

            json_data = JSONRenderer().render(serializer.errors)
            return HttpResponse(json_data, content_type="application/json")
