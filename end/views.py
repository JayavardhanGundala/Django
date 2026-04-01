from django.shortcuts import render
from django.http import JsonResponse
from students.models import students
from .serializers import studentSerializers
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view


# Create your views here.
@api_view(['GET'])
def studentsview(request):
    if request.method=='GET':
        student_All=students.objects.all()
        serializer=studentSerializers(student_All,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)

