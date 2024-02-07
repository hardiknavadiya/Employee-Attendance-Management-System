from django.shortcuts import render, HttpResponse
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response

# Create your views here.
def index(request):
    return HttpResponse('Job_board')

@api_view(['GET'])
def getRoutes(request):
    routes =  [
        '/api/getUsers',
        '/api/getUser/<id>',
        '/api/addUser/<id>',
        '/api/updateUser/<id>',
        '/api/deleteUsers/<id>',
    ]
    return Response(routes)

@api_view(['GET'])
def getUser(request,id):
    # find user
    user = {
        'name' : 'John Doe',
        'age' : 30,
        'email' : '<EMAIL>',
        'id' : id,
    }
    return Response(user)
