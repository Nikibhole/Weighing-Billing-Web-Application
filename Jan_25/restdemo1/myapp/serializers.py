from rest_framework import serializers

class Studentserializer(serializers.Serializer):
    roll_no = serializers.IntegerField()
    s_name = serializers.CharField(max_length=20)
    city = serializers.CharField(max_length=20)