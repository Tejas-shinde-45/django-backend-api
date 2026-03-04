from django.urls import path
from . import views
urlpatterns = [
    path('employeapi/',views.employee_api,name='employee_api'),
    path('employeapi/<int:pk>/',views.employee_api,name='employee_api'),

]