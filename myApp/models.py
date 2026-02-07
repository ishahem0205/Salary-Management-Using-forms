from django.db import models

class DepartmentModel(models.Model):
    name = models.CharField(max_length=100, null=True)
    description = models.TextField(null=True)
    
    def __str__(self):
        return f'{self.name}-{self.description}'
    
    
class EmployeeModel(models.Model):
    STATUS=[
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
    ]
    name = models.CharField(max_length=200, null=True)
    designation = models.CharField(max_length=200, null=True)
    department = models.ForeignKey(DepartmentModel, on_delete=models.CASCADE, related_name='employee_dept', null=True)
    image = models.ImageField(upload_to='employee_img', null=True)
    status=models.CharField(null=True, max_length=100, choices=STATUS)
    joining_date=models.DateField(null=True)
    
    def __str__(self):
        return f'{self.name}'
    
class InfoModel(models.Model):
    full_name=models.CharField(max_length=100, null=True)
    email=models.EmailField(max_length=100, null=True)
    address=models.CharField(max_length=100, null=True)

    def __str__(self):
        return self.full_name


class SalaryModel(models.Model):
    STATUS = [
        ('Paid','Paid'),
        ('Unpaid','Unpaid'),
    ]
    employee = models.ForeignKey(
        EmployeeModel, on_delete=models.CASCADE,
        related_name='emp_salary', null=True
    )
    basic_salary = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    month = models.CharField(max_length=20, null=True)
    status = models.CharField(choices=STATUS, max_length=10, null=True)
    bonus = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    total_salary = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    
    def __str__(self):
        return f'{self.employee.name}'