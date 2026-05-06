from rest_framework import serializers
from django.contrib.auth.models import User

from .models import Student, Product



class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'


class loginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()
    

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class SignupSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'password','email']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def create(self, validated_data):
        user = User.objects.create_user(username = validated_data['username'],password = validated_data['password'],email = validated_data['email'])
        return user