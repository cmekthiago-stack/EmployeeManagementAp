from django.urls import path

from .views import create_employee, update_employee, employee_list, delete_employee, dashboard_view


urlpatterns = [
    path('', employee_list, name="list"),
    path('dashboard/', dashboard_view, name="dashboard"), # New dashboard URL
    path('create/', create_employee, name="create"),
    path('update/<int:pk>/', update_employee, name="update"),
    path('delete/<int:pk>/', delete_employee, name="delete")
]
