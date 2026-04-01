from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def student(response):
    students=[
        {"id":1,
         "name":"jayavardhan",
         "role":"software developer"
        },
        {
            " id1":2,
            "name":"jay",
            "role":"developer"
        }
    ]
    return HttpResponse(students)
