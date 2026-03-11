from django.shortcuts import render
from .models import EmployeeProfile
from .serializers import EmployeeProfileSerializer
from rest_framework import viewsets

from rest_framework.permissions import IsAuthenticated

# For Searching,Filtering,Ordering
from rest_framework.filters import SearchFilter,OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

# Create your views here.

class EmployeeProfileViewsets(viewsets.ModelViewSet):
    queryset = EmployeeProfile.objects.all()
    serializer_class = EmployeeProfileSerializer
    permission_classes = [IsAuthenticated]

    filter_backends = [SearchFilter,OrderingFilter,DjangoFilterBackend]

    # Filtering
    filterset_fields =[
        'firstname',
        'lastname',
        'maritalstatus',
        'city',
        'state',
        'country'
    ]

    # Searching
    search_fields = [
        'firstname',
        'lastname',
        'maritalstatus',
        'city',
        'state',
        'country'

    ]

    # ordering 
    ordering_fileds = [

        'created_at',
        'firstname'
        'city',
        'state',
        'country'

    ]