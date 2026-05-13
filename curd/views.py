from django.shortcuts import render, redirect
from .models import Student


# HOME PAGE
def home(request):

    if request.method == "POST":

        studentname = request.POST.get('studentname')
        lastname = request.POST.get('lastname')
        email = request.POST.get('email')

        Student.objects.create(
            studentname=studentname,
            lastname=lastname,
            email=email
        )

        return redirect('table')

    return render(request, 'home.html')


# TABLE PAGE
def table(request):

    data = Student.objects.all()

    return render(request, 'table.html', {'data': data})


# DELETE
def delete(request, id):

    data = Student.objects.get(id=id)

    data.delete()

    return redirect('table')


# EDIT
def edit(request, id):

    data = Student.objects.get(id=id)

    if request.method == "POST":

        data.studentname = request.POST.get('studentname')
        data.lastname = request.POST.get('lastname')
        data.email = request.POST.get('email')

        data.save()

        return redirect('table')

    return render(request, 'edit.html', {'data': data})