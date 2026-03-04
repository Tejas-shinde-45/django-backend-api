from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Employee
from .serializers import EmployeeSerializer

@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def employee_api(request, pk=None):
    
    # GET: Retrieve all or specific employee
    if request.method == 'GET':
        if pk is not None:
            try:
                emp = Employee.objects.get(id=pk)
                serializer = EmployeeSerializer(emp)
                return Response(serializer.data)
            except Employee.DoesNotExist:
                return Response({'msg': 'Employee Not Found'}, status=status.HTTP_404_NOT_FOUND)
        
        emp = Employee.objects.all()
        serializer = EmployeeSerializer(emp, many=True)
        return Response(serializer.data)

    # POST: Create new employee
    if request.method == 'POST':
        serializer = EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg': 'Employee Created'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # PUT: Update existing employee
    if request.method == 'PUT':
        emp = Employee.objects.get(id=pk)
        serializer = EmployeeSerializer(emp, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg': 'Employee Updated Successfully'})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # DELETE: Remove employee
    if request.method == 'DELETE':
        emp = Employee.objects.get(id=pk)
        emp.delete()
        return Response({'msg': 'Employee Deleted Successfully'})