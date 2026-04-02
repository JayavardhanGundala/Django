from rest_framework import serializers
from students.models import students
from employees.models import Employee

class studentSerializers(serializers.ModelSerializer):
    class Meta:
        model=students
        fields="__all__"

class EmployeeSerializers(serializers.ModelSerializer):
    class Meta:
        model=Employee
        fields="__all__"