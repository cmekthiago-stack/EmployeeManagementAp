from django.shortcuts import render
from django.contrib import messages
from .forms import EmployeeForm
from django.shortcuts import redirect
from .models import Employee
from django.db.models import Count
from django.contrib.auth.decorators import login_required


# Create view.
@login_required
def create_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'New employee has been added successfully!')
            return redirect('list')
    else:
        form = EmployeeForm()
    return render(request, 'create.html', {'form': form})


# list view
def employee_list(request):
    status_filter = request.GET.get('status')
    if status_filter:
        employees = Employee.objects.filter(status=status_filter)
        title = f"{status_filter.capitalize()} Employees"
    else:
        employees = Employee.objects.all()
        title = "All Employees"
    return render(request, 'list.html', {'employees': employees, 'title': title})


# update view
@login_required
def update_employee(request, pk):
    employee = Employee.objects.get(id=pk)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)

        if form.is_valid():
            form.save()
            messages.success(request, 'Employee record has been updated.')
            return redirect('list')

    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'update.html', {'form': form})


# delete view
@login_required
def delete_employee(request, pk):
    employee = Employee.objects.get(id=pk)
    if request.method == "POST":
        employee.delete()
        messages.warning(request, 'Employee record has been deleted.')
        return redirect('list')

# Dashboard view
@login_required
def dashboard_view(request):
    total_employees = Employee.objects.count()
    approved_employees = Employee.objects.filter(status='approved').count()
    pending_employees = Employee.objects.filter(status='pending').count()
    nullified_employees = Employee.objects.filter(status='nullified').count()

    context = {
        'total_employees': total_employees,
        'approved_employees': approved_employees,
        'pending_employees': pending_employees,
        'nullified_employees': nullified_employees,
    }
    return render(request, 'dashboard.html', context)
