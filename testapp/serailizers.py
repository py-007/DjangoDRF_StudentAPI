from rest_framework import serializers
from testapp.models import StudentModel

# Creating a Serializer (For Serialization and deserialization)
class StudentModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentModel
        fields = '__all__'
