from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Student
from .forms import Studentform
# Create your views here.

def student_list(request):

    students = Student.objects.all()

    if request.method == "POST":
        form = Studentform(request.POST)
        if form.is_valid():
            form.save()
        return redirect("student_list")

    return render(request, 'students.html', {"students" : students})

def update_student(request, id):

    students = get_object_or_404(Student, id=id)

    if request.method == "POST":
        form = Studentform(request.POST, instance=students)
        if form.is_valid():
            form.save()
        return redirect("student_list")
    
    return render(request, 'update.html', {"students": students})

def delete_student(request, id):
    students = get_object_or_404(Student, id=id)
    students.delete()
    return redirect("student_list")