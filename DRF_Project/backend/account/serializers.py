from rest_framework import serializers
from .models import User

class RegisterSerializers(serializers.ModelSerializer):
    class Meta:
        model =User
        fields=["username","password","email","role"]
        extra_kwargs={
            "password":{"write_only":True}
        }

    def create(self, data):
        user=User(
            username=data["username"],
            email=data["email"],
            password=data["password"],
            role=data.get("role","user"),
            is_staff=True if data.get("role")=="ADMIN" else False
        )

        user.set_password(data["password"])
        user.save()
        return user


