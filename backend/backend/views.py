from  rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from .serializers import ApplicationSerializer, JobSerializer, RegisterSerializer
from django.contrib.auth import authenticate

from .models import Application, Job


#REGISTER API

@api_view(['POST'])
def register_user(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'User registered successfully'}, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#LOGIN API

@api_view(['POST'])
def basic_login(request):
    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
        return Response({'message': 'Username and password are required'}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        user = authenticate(request, username=username, password=password)
        if user is None:
            # Backward-compatible path: previously some users may have been created with a raw password.
            legacy_user = User.objects.get(username=username)
            if legacy_user.password != password:
                return Response({'message': 'Invalid credentials'}, status=status.HTTP_400_BAD_REQUEST)

            legacy_user.set_password(password)
            legacy_user.save(update_fields=['password'])
            user = authenticate(request, username=username, password=password)

        if user is None:
            return Response({'message': 'Invalid credentials'}, status=status.HTTP_400_BAD_REQUEST)

        return Response({"user_id": user.id, "username": user.username, 'message': 'Login successful'}, status=status.HTTP_200_OK)
    except User.DoesNotExist:
        return Response({'message': 'Invalid credentials'}, status=status.HTTP_400_BAD_REQUEST)
    
# job data api

@api_view(['GET'])
def job_list(request):
    jobs =Job.objects.all()
    serializer = JobSerializer(jobs, many=True)
    return Response(serializer.data)
  
  
  #job apply api
  
@api_view(['POST'])
def apply_job(request):
    job_id = request.data.get('job')
    applicant_id = request.data.get('applicant')

    # Validate that job and applicant IDs are provided
    if not job_id or not applicant_id:
        return Response({'message': 'Job ID and Applicant ID are required'}, status=status.HTTP_400_BAD_REQUEST)

    # Check if the job exists
    try:
        job = Job.objects.get(id=job_id)
    except Job.DoesNotExist:
        return Response({'message': 'Job not found'}, status=status.HTTP_404_NOT_FOUND)

    # Check if the applicant (user) exists
    try:
        applicant = User.objects.get(id=applicant_id)
    except User.DoesNotExist:
        return Response({'message': 'User not found'}, status=status.HTTP_404_NOT_FOUND)

    # Check if the user has already applied for this job
    if Application.objects.filter(job_id=job_id, applicant_id=applicant_id).exists():
        return Response({'message': 'You have already applied for this job'}, status=status.HTTP_400_BAD_REQUEST)

    # Create and save the application
    serializer = ApplicationSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'Applied successfully'}, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
