from django.urls import path
from .views import *
urlpatterns = [
    path('', homePage, name="home"),   

    path('department/', DepartmentPage, name="dept"),    
    path('add-department/', adddepartmentPage, name="adddept"), 
    path('edit_dept/<int:id>/', editdeptPage, name="edit_dept"), 
    path('delete_dept/<int:id>/', deletedeptPage, name="delete_dept"), 


    path('info/', infoPage, name="info"),    
    path('add-info/', AddInfoPage, name="addinfo"),    
    path('edit-info/<int:id>/', editinfoPage, name="edit_info"),    
    path('delete-info/<int:id>/', deleteinfoPage, name="delete_info"),    


    path('employee/', EmployePage, name='emp'),
    path('addemployee/', addemployeePage, name='addemp'),
    path('editemp/<int:id>/', editemployeepage, name='editemp'),
    path('deleteemp/<int:id>/', deleteempPage, name='deleteemp'),

    path('salary/', SalaryPage, name='salary'),
    path('addsalary/', addsalaryPage, name='addsalary'),
    path('edit_salary/<int:id>/', editSalaryPage, name='edit_salary'),
    path('delete_salary/<int:id>/', deleteSalaryPage, name='delete_salary'),
    
]