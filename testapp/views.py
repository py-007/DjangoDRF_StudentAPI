from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response
from testapp.serailizers import StudentModelSerializer
from .models import StudentModel

# Create your views here.
@api_view(['GET','POST'])
def students_view(request):
    if request.method == 'GET':
        students = StudentModel.objects.all()
        serializer = StudentModelSerializer(students,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    elif request.method == 'POST':
        serializer = StudentModelSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET','PUT','PATCH','DELETE'])
def student_details(request,id):
    
    # First we will find the Data
    try:
        student = StudentModel.objects.get(id=id)
    except StudentModel.DoesNotExist:
        return Response({"message":"Student Does not exit"},status=status.HTTP_404_NOT_FOUND)
    
    # Perform Get
    if request.method == 'GET':
        serializer = StudentModelSerializer(student)
        return Response(serializer.data,status=status.HTTP_200_OK)

    # Perform PUT
    if request.method == 'PUT':
        serializer = StudentModelSerializer(student,data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_205_RESET_CONTENT)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

    # Perform PATCH
    if request.method == 'PATCH':
        serializer = StudentModelSerializer(student,data = request.data,partial = True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_205_RESET_CONTENT)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    # Perform Delete
    if request.method == "DELETE":
        student.delete()
        return Response({'message':'Deleted Successfully'},status=status.HTTP_200_OK)






    
