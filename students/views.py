from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required

@login_required
def student_list(request):
    search_query = request.GET.get('search')

    if search_query:
        students = Student.objects.filter(name__icontains=search_query)
    else:
        students = Student.objects.all()

    return render(request, 'students/student_list.html', {'students': students})

@login_required
def add_student(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('student_list')

    return render(request, 'students/student_form.html', {'form': form})

@login_required
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    form = StudentForm(request.POST or None, instance=student)

    if form.is_valid():
        form.save()
        return redirect('student_list')

    return render(request, 'students/student_form.html', {'form': form})

@login_required
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')

@login_required
def student_list(request):
    search_query = request.GET.get('search')

    if search_query:
        student_list = Student.objects.filter(name__icontains=search_query)
    else:
        student_list = Student.objects.all()

    paginator = Paginator(student_list, 5)  # 5 students per page
    page_number = request.GET.get('page')
    students = paginator.get_page(page_number)

    return render(request, 'students/student_list.html', {'students': students})

@login_required
def add_student(request):
    form = StudentForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('student_list')

    return render(request, 'students/add_student.html', {'form': form})

@login_required
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    form = StudentForm(request.POST or None, instance=student)

    if form.is_valid():
        form.save()
        return redirect('student_list')

    return render(request, 'students/edit_student.html', {'form': form})