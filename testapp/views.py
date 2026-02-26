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