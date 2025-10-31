
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from django.urls import reverse_lazy
from.models import Student 

# Create your views here.
class StudentListView(ListView):
    model=Student
    template_name='student_list.html'
    context_object_name='students'


class StudentDetailView(DetailView):
    model=Student
    template_name='student_detail.html'
    context_object_name='student'

class StudentCreateView(CreateView):
    model=Student
    template_name='student_form.html'
    fields=['name','age','email']
    success_url=reverse_lazy('student_list')

class StudentUpdateView(UpdateView):
    model=Student
    template_name='student_form.html'
    fields=['name','age','email']
    success_url=reverse_lazy('student_list')

class StudentDeleteView(DeleteView):
    model=Student
    template_name='student_confirm_delete.html'
    success_url=reverse_lazy('student_list')

