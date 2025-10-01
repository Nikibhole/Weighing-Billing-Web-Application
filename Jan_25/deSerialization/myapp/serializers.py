from rest_framework import serializers
from .models import Emp

class EmpSerializer(serializers.Serializer):
    e_name = serializers.CharField(max_length=30)
    email = serializers.EmailField()
    mobile = serializers.IntegerField()
    city = serializers.CharField(max_length=30)

    def create(self, validated_data):
        return Emp.objects.create(**validated_data)

