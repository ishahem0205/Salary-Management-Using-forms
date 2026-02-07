from django import forms
from .models import *

class DepartmentForm(forms.ModelForm):
    class Meta:
        model=DepartmentModel
        fields='__all__'

        widgets={
            'name': forms.TextInput(attrs={'placeholder':'Enter your Dept name'}),
           
        }

class Employeform(forms.ModelForm):
    class Meta:
        model= EmployeeModel
        fields="__all__"
        widgets={
            'name': forms.TextInput(attrs={'placeholder':'Enter your name'}),
            'joining_date': forms.DateInput(attrs={'type':'date'})
        }

class InfoForm(forms.ModelForm):
    class Meta:
        model=InfoModel
        fields="__all__"

class SalaryForm(forms.ModelForm):
    class Meta:
        model=SalaryModel
        # fields='__all__'
        fields=['employee','month', 'basic_salary', 'bonus']
        exclude=['status', 'total_salary']
        