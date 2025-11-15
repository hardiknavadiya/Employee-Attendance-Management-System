from django.shortcuts import render, HttpResponse
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime

from django.shortcuts import render, HttpResponse
import face_recognition
import cv2
import numpy as np



import requests

flask_url = 'http://192.168.2.42:5000'

@api_view(['GET'])
def sendData(request):
    flask_url = 'http://192.168.2.42:5000'

    # Make a POST request to a Flask route
    data = {
        'id': '1',
        'name': 'Hardik'
    }
    response = requests.post(flask_url + '/your', json=data)
    # Access response data
    if response.status_code == 200:
        # data = response.json()  # Assuming the response is JSON
        # Do something with the data
        print(str(data))
        message = 'Data sent '+ str(data)
        return HttpResponse(message)
    else:
        print("Request failed with status code:", response.status_code)
        return HttpResponse('Request failed', status=status.HTTP_400_BAD_REQUEST)

    # Assuming your Flask app is running on localhost at port 5000


def sendRequest(name, id):
    # Make a POST request to a Flask route
    data = {
        'id': name,
        'name': id
    }
    response = requests.post(flask_url + '/your', json=data)
    # Access response data
    if response.status_code == 200:
        # data = response.json()  # Assuming the response is JSON
        # Do something with the data
        print(str(data))
        message = 'Data sent '+ str(data)
        print(message)
        # return HttpResponse(message)
    else:
        print("Request failed with status code:", response.status_code)
        # return HttpResponse('Request failed', status=status.HTTP_400_BAD_REQUEST)


from .serializer import EmployeeSerializer,AttendanceSerializer

# import the model
from .models import Employee,Attendance
streaming_url = 'http://192.168.2.42:5000/video'

# Create your views here.
@api_view(['GET'])
def index(request):
    routes =  [
        '/api/getUsers:GET',
        '/api/getUser/<id>:GET',
        '/api/addUser/<id>:POST',
        '/api/updateUser/<id>:PUT',
        '/api/deleteUsers/<id>:DELETE',
        '/api/getattendance:GET',
        '/api/attendance/<int:pk>:GET(find all attendences of user using user id)',
        '/api/facerecognition:(for doing face recognition)',

    ]
    return Response(routes)
    # return HttpResponse('Job_board')

@api_view(['GET'])
def getRoutes(request):
    routes =  [
        '/api/getUsers:GET',
        '/api/getUser/<id>:GET',
        '/api/addUser/<id>:POST',
        '/api/updateUser/<id>:PUT',
        '/api/deleteUsers/<id>:DELETE',
        '/api/getattendance',
        '/api/attendance/<int:pk>:GET(find all attendences of user using user id)',
        '/api/facerecognition:(for doing face recognition)',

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
        serializer = EmployeeSerializer(user,data=request.data)
        if serializer.is_valid():
            print('success')
            serializer.save()   
        else:
            print('error in data')
            print(serializer.data)
        return Response(serializer.data, status = status.HTTP_201_CREATED)
    if request.method == 'DELETE':
        serializer = EmployeeSerializer(user)
        print(serializer.data)
        user_data = serializer.data
        user.delete()
        return Response(user_data, status = status.HTTP_204_NO_CONTENT)

@api_view(['GET'])
def getattendance(request):
    if request.method == 'GET':
        print('get request')
        attendances = Attendance.objects.all()
        serializer = AttendanceSerializer(attendances,many=True)
        print(serializer)
        return Response(serializer.data)
 
    
    # users = Employee.objects.all()
    # # this data needs to be serialized
    # serializer = EmployeeSerializer(users,many=True)
    # return Response(serializer.data)


@api_view(['GET','POST','PUT'])
def attendance(request,pk):
    if request.method == 'GET':
        print('get request')
        user = Attendance.objects.filter(emp_id=pk)
        serializer = AttendanceSerializer(user,many=True)
        print(serializer)
        print(user)
        return Response(serializer.data)
 
    if request.method == 'POST':
        user = Employee.objects.get(id=pk)
        print(user)
        try:
            user = Employee.objects.get(id=pk)
        
        except Exception as e:
            print(e)
            return Response(status=status.HTTP_404_NOT_FOUND)
        # temp = Attendance(emp_id=user.id)
        # temp.emp_id = user.id
        # serializer = AttendanceSerializer(temp,data= temp)
        # print(serializer)
        # attendance = Attendance(emp_id=user)
        # serializer = AttendanceSerializer(attendance)
        # if serializer.is_valid():
        #     serializer.save()
        #     return Response(serializer.data, status = status.HTTP_201_CREATED)
        #     # return HttpResponse('hello')
        # else:
        #     print(serializer.data)
        #     print('error in data')
        #     return HttpResponse('errr')
        
    # Create a dictionary containing the data you want to validate
    data = {
        'emp_id': user.id,  # Assuming emp_id is a ForeignKey field referencing Employee
        'attendance_date': datetime.today().date(),
        'attendance_time': datetime.today().time(),
    }

    # Create an instance of the AttendanceSerializer and pass the data to it
    serializer = AttendanceSerializer(data=data)

    # Check if the data is valid
    if serializer.is_valid():
        # If the data is valid, save the serializer to create a new Attendance record
        serializer.save()
        return Response(serializer.data, status = status.HTTP_201_CREATED)
    else:
        # If the data is not valid, handle the validation errors
        errors = serializer.errors
        # Handle or log the validation errors as needed
        return HttpResponse('errr')
            
def face_recognize_cps(request):


    # This is a demo of running face recognition on live video from your webcam. It's a little more complicated than the
    # other example, but it includes some basic performance tweaks to make things run a lot faster:
    #   1. Process each video frame at 1/4 resolution (though still display it at full resolution)
    #   2. Only detect faces in every other frame of video.

    # PLEASE NOTE: This example requires OpenCV (the `cv2` library) to be installed only to read from your webcam.
    # OpenCV is *not* required to use the face_recognition library. It's only required if you want to run this
    # specific demo. If you have trouble installing it, try any of the other demos that don't require it instead.

    # Get a reference to webcam #0 (the default one)
    video_capture = cv2.VideoCapture(0)
    print('capturing')


    # Load a sample picture and learn how to recognize it.
    darshan_image = face_recognition.load_image_file("C:/Users/darsh/Desktop/temp/darshan.jpg")
    darshan_face_encoding = face_recognition.face_encodings(darshan_image)[0]

    # Load a second sample picture and learn how to recognize it.
    hardik_image = face_recognition.load_image_file("C:/Users/darsh/Desktop/temp/hardik.jpg")
    hardik_face_encoding = face_recognition.face_encodings(hardik_image)[0]

    # Load a second sample picture and learn how to recognize it.
    amitabh_image = face_recognition.load_image_file("C:/Users/darsh/Desktop/temp/amitabh.jpg")
    amitabh_face_encoding = face_recognition.face_encodings(amitabh_image)[0]

    # 

    # Create arrays of known face encodings and their names
    known_face_encodings = [
        darshan_face_encoding,
        hardik_face_encoding,
        amitabh_face_encoding
    ]
    user = Employee.objects.all()
    print(user)
    names= []
    fileNames  = []
    for employee in user:
        # print(employee.id)
        names.append(employee.name)
        fileNames.append(employee.image_field)
    print(names)
    # just changes known face names with names.
    known_face_names = [
        "Darshan",
        "Hardik"
        ,"Amitabh"
    ]
    
    # Initialize some variables
    face_locations = []
    face_encodings = []
    face_names = []
    count = {}
    process_this_frame = True
    data = ""

    while True:
        # Grab a single frame of video
        ret, frame = video_capture.read()

        # Only process every other frame of video to save time
        if process_this_frame:
            # Resize frame of video to 1/4 size for faster face recognition processing
            small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)

            # Convert the image from BGR color (which OpenCV uses) to RGB color (which face_recognition uses)
            
            rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)
            
            # Find all the faces and face encodings in the current frame of video
            face_locations = face_recognition.face_locations(rgb_small_frame)
            face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

            face_names = []
            for face_encoding in face_encodings:
                # See if the face is a match for the known face(s)
                matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
                name = "Unknown"

                # # If a match was found in known_face_encodings, just use the first one.
                # if True in matches:
                #     first_match_index = matches.index(True)
                #     name = known_face_names[first_match_index]

                # Or instead, use the known face with the smallest distance to the new face
                face_distances = face_recognition.face_distance(known_face_encodings, face_encoding)
                best_match_index = np.argmin(face_distances)
                if matches[best_match_index]:
                    name = known_face_names[best_match_index]

                face_names.append(name)

        process_this_frame = not process_this_frame
        # count how many time face was recognized in few seconds
        for name in face_names:
            if name not in count:
                count[name] = 0
                # find id of the face 
                try:
                    user = Employee.objects.get(name = name)
                except Employee.DoesNotExist:
                    print('User Not found in database')


                # save attendance in db
                # print('saving',name)
                # data = "saving" + str(name)
                data = {
                    # 'emp_id': user.id,  # Assuming emp_id is a ForeignKey field referencing Employee
                    'emp_id': user.id,  # Assuming emp_id is a ForeignKey field referencing Employee
                    'attendance_date': datetime.today().date(),
                    'attendance_time': datetime.today().time(),
                         }
                serializer = AttendanceSerializer(data=data)
                    # Check if the data is valid
                if serializer.is_valid():
                    # If the data is valid, save the serializer to create a new Attendance record
                    serializer.save()
                    data = 'saved the user into database'+ str(serializer.data)
                    sendRequest(user.name, user.id)
                    print('saved the user into database',serializer.data)
                    # return Response(serializer.data, status = status.HTTP_201_CREATED)
                else:
                    # If the data is not valid, handle the validation errors
                    errors = serializer.errors
                    # Handle or log the validation errors as needed
                    # return HttpResponse('errr')
                    count[name] += 1
                    data = "error in data can't store"
        
        

        # print(count)
        # Display the results

        # Store the user in the database
        

        for (top, right, bottom, left), name in zip(face_locations, face_names):
            # Scale back up face locations since the frame we detected in was scaled to 1/4 size
            top *= 4
            right *= 4
            bottom *= 4
            left *= 4

            # Draw a box around the face
            cv2.rectangle(frame, (left, top), (right, bottom), (0, 0, 255), 2)

            # Draw a label with a name below the face
            cv2.rectangle(frame, (left, bottom - 35), (right, bottom), (0, 0, 255), cv2.FILLED)
            font = cv2.FONT_HERSHEY_DUPLEX
            cv2.putText(frame, name, (left + 6, bottom - 6), font, 1.0, (255, 255, 255), 1)

        # Display the resulting image
        cv2.imshow('Video', frame)

        # Hit 'q' on the keyboard to quit!
        if cv2.waitKey(1) & 0xFF == ord('q'):
            video_capture.release()
            cv2.destroyAllWindows()
            break

    response = StreamingHttpResponse(data, content_type="text/plain")
    return response
    # Release handle to the webcam



from django.http import StreamingHttpResponse
import time

def stream_data(request):
    # Define a generator function to generate chunks of data
    def generate_data():
        for i in range(10):  # Send 10 chunks of data
            yield "Chunk {}: {}\n".format(i+1, time.ctime())  # Example data, you can replace with your own

            # Simulate some delay
            time.sleep(1)

    # Create a streaming HTTP response
    response = StreamingHttpResponse(generate_data(), content_type="text/plain")

    return response
