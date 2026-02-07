from django.shortcuts import render, redirect
from .models import *
from .forms import *
# Create your views
def homePage(request):
    return render(request, 'home.html')


#deptt 

def DepartmentPage(request):
    data=DepartmentModel.objects.all()
    context={
        'data':data
    }
    return render(request, "department/department.html",context )

def adddepartmentPage(request):
    if request.method=="POST":
        dept_data=DepartmentForm(request.POST, request.FILES)
        if dept_data.is_valid():
            dept_data.save()
            return redirect('dept')
    else:
        dept_data=DepartmentForm()
    context={
                'dept_data':dept_data
            }
    return render(request, 'department/add-department.html', context)

def editdeptPage(request, id):
    dept_data=DepartmentModel.objects.get(id=id)
    if request.method=="POST":
        dept_form=DepartmentForm(request.POST, instance=dept_data)
        if dept_form.is_valid():
            dept_form.save()
            return redirect('dept')
    dept_forms=DepartmentForm(instance=dept_data)
    context={
        'dept_data':dept_data,
        'dept_form':dept_forms
    }
    return render (request, 'department/edit-dept.html', context)

def deletedeptPage(request, id):
    DepartmentModel.objects.get(id=id).delete()
    return redirect('dept')

# info crud

def infoPage(request):
    data=InfoModel.objects.all()
    context={
        'data':data
    }
    return render(request, 'info/info.html', context)

def AddInfoPage(request):
    if request.method=="POST":
        info_form=InfoForm(request.POST)
        if info_form.is_valid():
            info_form.save()
            return redirect('info')
    else:
        info_form=InfoForm()
        context={
            'info_form':info_form
        }
    return render(request, "info/add-info.html", context)

def editinfoPage(request, id):
    info_data=InfoModel.objects.get(id=id)
    if request.method=="POST":
        info_form=InfoForm(request.POST, instance=info_data)
        if info_form.is_valid():
            info_form.save()
            return redirect('info') 
    else:
        info_form=InfoForm(instance=info_data)
        context={
        'info_data':info_data,
        'info_form':info_form
    }

    return render(request, 'info/edit-info.html', context)

def deleteinfoPage(request, id):
    InfoModel.objects.get(id=id).delete()
    return redirect('info')


# employeeee crudddd

def EmployePage(request):
    data=EmployeeModel.objects.all()
    return render (request, 'employee/employee.html', {'data':data})

def addemployeePage(request):
    Emp=Employeform()
    context={
        'Emp':Emp
    }
    if request.method=="POST":
        Emp=Employeform(request.POST, request.FILES)
        if Emp.is_valid():
            Emp.save()
            return redirect('emp')
    return render(request, 'employee/addemployee.html', context)

def editemployeepage(request, id):
    data=EmployeeModel.objects.get(id=id)
    Emp=Employeform(instance=data)
    context={
        'Emp':Emp
    }
    if request.method=="POST":
        Emp=Employeform(request.POST, request.FILES, instance=data)
        if Emp.is_valid():
            Emp.save()
            return redirect('emp')
    return render(request, 'employee/addemployee.html', context)

def deleteempPage(request, id):
    EmployeeModel.objects.get(id=id).delete()
    return redirect('emp')



def SalaryPage(request):
    data=SalaryModel.objects.all()
    return render(request, "salary/salary.html", {'data':data})

def addsalaryPage(request):
    Salary=SalaryForm()
    context={
        'Salary':Salary
    }
    if request.method=="POST":
        Salary=SalaryForm(request.POST)
        if Salary.is_valid():
            salary_data=Salary.save(commit=False)
            salary_data.status="Paid"
            salary_data.total_salary = salary_data.basic_salary + salary_data.bonus
            salary_data.save()
            return redirect('salary')
        
    return render(request, 'salary/addsalary.html', context)

def editSalaryPage(request, id):
    data=SalaryModel.objects.get(id=id)
    Salary=SalaryForm(instance=data)
    context={
        'Salary':Salary
    }
    if request.method=="POST":
        Salary=SalaryForm(request.POST, instance=data)
        if Salary.is_valid():
            salary_data=Salary.save(commit=False)
            salary_data.status="Paid"
            salary_data.total_salary = salary_data.basic_salary + salary_data.bonus
            salary_data.save()
            return redirect('salary')
        
    return render(request, 'salary/editsalary.html', context)

def deleteSalaryPage(request, id):
    SalaryModel.objects.get(id=id).delete()
    return redirect('salary')

