from django.shortcuts import render, HttpResponse
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .serializer import EmployeeSerializer

# import the model
from .models import Employee 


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
def getUsers(request):
    users = Employee.objects.all()
    # this data needs to be serialized
    serializer = EmployeeSerializer(users,many=True)
    return Response(serializer.data)

@api_view(['GET'])
def getUser(request,pk):
    # find user
    user = Employee.objects.get(id=pk)
    # this data needs to be serialized
    serializer = EmployeeSerializer(user)
    return Response(serializer.data)
    # user = {
    #     'name' : 'John Doe',
    #     'age' : 30,
    #     'email' : '<EMAIL>',
    #     'id' : id,
    # }
    # return Response(user)


@api_view(['POST','PUT'])
def addUser(request):
    if request.method == 'POST':
        serializer = EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            print('success')
        else:
            print(serializer.data)
            print('error in data')
        serializer.save()
        # users = Employee.objects.all()
        # this data needs to be serialized
        # serializer = EmployeeSerializer(users,many=True)
        return Response(serializer.data, status = status.HTTP_201_CREATED)
    # if request.method == 'PUT':
    #     serializer = EmployeeSerializer(data=request.data)
    #     # this data needs to be serialized
    #     if serializer.is_valid():
    #         print('success')
    #         serializer.save()   
    #     else:
    #         print('error in data')
    #         print(serializer.data)
    # return Response(serializer.data, status = status.HTTP_202_UPDATED)

@api_view(['PUT','DELETE'])
def updateUser(request,pk):
    # find user
    try:
        user = Employee.objects.get(id=pk)
    except Employee.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    if request.method == 'PUT':
        # this data needs to be serialized
        if serializer.is_valid():
            serializer = EmployeeSerializer(user,data=request.data)
            print('success')
            serializer.save()   
        else:
            print('error in data')
            print(serializer.data)
        return Response(serializer.data, status = status.HTTP_203_ACCEPTED)
    if request.method == 'DELETE':
        serializer = EmployeeSerializer(user)
        print(serializer.data)
        user_data = serializer.data
        user.delete()
        return Response(user_data, status = status.HTTP_204_NO_CONTENT)



