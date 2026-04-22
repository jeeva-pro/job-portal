from rest_framework import serializers
from django.contrib.auth.models import User

from .models import Job, Application

class RegisterSerializer(serializers.ModelSerializer):
    
    
    email = serializers.EmailField(required=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password')
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User.objects.create_user(password=password, **validated_data)
        return user
      
class JobSerializer(serializers.ModelSerializer):
    created_by=serializers.StringRelatedField()
    class Meta:
        model = Job
        fields = '__all__'
        
class ApplicationSerializer(serializers.ModelSerializer):
   
    class Meta:
        model = Application
        fields = ('job', 'applicant')        
