from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from .models import Student
from .forms import StudentForm


@login_required
def student_list(request):
    query = request.GET.get('q', '')
    students = Student.objects.all().order_by('-created_at')
    if query:
        students = students.filter(
            Q(name__icontains=query) | Q(email__icontains=query) |
            Q(course__icontains=query) | Q(phone__icontains=query)
        )
    paginator = Paginator(students, 5)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'students/student_list.html',
                  {'page_obj': page_obj, 'query': query})


@login_required
def student_add(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Student added successfully!')
        return redirect('student_list')
    return render(request, 'students/student_form.html',
                  {'form': form, 'title': 'Add Student'})


@login_required
def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        messages.success(request, 'Student updated successfully!')
        return redirect('student_list')
    return render(request, 'students/student_form.html',
                  {'form': form, 'title': 'Edit Student'})


@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully!')
        return redirect('student_list')
    return render(request, 'students/student_confirm_delete.html',
                  {'student': student})