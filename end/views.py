from django.shortcuts import render
from django.http import JsonResponse
from students.models import students
from .serializers import studentSerializers,EmployeeSerializers
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from employees.models import Employee
from django.http import Http404
from rest_framework import mixins,generics


# Create your views here.
@api_view(['GET','POST'])
def studentsview(request):
    if request.method=='GET':
        student_All=students.objects.all()
        serializer=studentSerializers(student_All,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    elif request.method=='POST':
        serializer=studentSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        else:
            print(serializer.errors)
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        
@api_view(['GET','PUT','DELETE'])
def studentDetailsView(request,pk):     
    try:
        student=students.objects.get(pk=pk)
    except students.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    if request.method=='GET':
        serializer=studentSerializers(student)
        return Response(serializer.data,status=status.HTTP_200_OK)
    elif request.method=='PUT':
        serializer=studentSerializers(student,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST )
    elif request.method=='DELETE':
        student.delete()
        return Response(status=status.HTTP_200_OK)



"""class EmployeeView(APIView):
    def get(self,request):
        employees=Employee.objects.all()
        serializer=EmployeeSerializers(employees,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    def post(self,request):
        serializer=EmployeeSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST )

class EmployeeDetails(APIView):
    def get_obj(self,pk):
        try:
            return Employee.objects.get(pk=pk)
        except Employee.DoesNotExist:
            raise Http404
    def get(self,request,pk):
        emp=self.get_obj(pk)
        serializer=EmployeeSerializers(emp)
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    def put(self,request,pk):
        employe=self.get_obj(pk)
        serializer=EmployeeSerializers(employe,request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    def delete(self,request,pk):
        employe=self.get_obj()
        employe.delete()
        return Response(status=status.HTTP_200_OK)"""




 
 
class EmployeeView(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializers
    def get(self,request):
        return self.list(request)
    def post(self,request):
        return self.create(request)

class EmployeeDetails(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializers
    def get(self,request,pk):
        return self.retrieve(request,pk)    
    def put(self,request,pk):
        return self.update(request,pk)
    def delete(self,request,pk):
        return self.destroy(request,pk)