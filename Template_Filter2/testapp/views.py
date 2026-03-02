from django.shortcuts import render
from testapp.models import Employee
# Create your views here.

def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'testapp/emplist.html', {'employees': employees})
