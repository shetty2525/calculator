from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def calculator_view(request):
    result = None
    error = None
    
    if request.method == 'POST':
        try:
            num1 = float(request.POST.get('num1', 0))
            num2 = float(request.POST.get('num2', 0))
            operation = request.POST.get('operation', '')
            
            if operation == 'add':
                result = num1 + num2
            elif operation == 'subtract':
                result = num1 - num2
            elif operation == 'multiply':
                result = num1 * num2
            elif operation == 'divide':
                if num2 == 0:
                    error = "Error: Division by zero is not allowed."
                else:
                    result = num1 / num2
            else:
                error = "Please select a valid operation"
        except ValueError:
            error = "Please enter valid numbers"
    
    return render(request, 'calculator.html', {'result': result, 'error': error}) 

def add_view(request):
    result = None
    error = None
    if request.method == 'GET':
        try:
            num1 = float(request.GET.get('num1', 0))
            num2 = float(request.GET.get('num2', 0))
            result = num1 + num2
        except ValueError:
            error = "Please enter valid numbers"
    return render(request, 'calculator.html', {'result': result, 'error': error}) 

def subtract_view(request):
    result = None
    error = None
    if request.method == 'GET':
        try:
            num1 = float(request.GET.get('num1', 0))
            num2 = float(request.GET.get('num2', 0))
            result = num1 - num2
        except ValueError:
            error = "Please enter valid numbers"
    return render(request, 'calculator.html', {'result': result, 'error': error}) 

def multiply_view(request): 
    result = None
    error = None
    if request.method == 'GET':
        try:
            num1 = float(request.GET.get('num1', 0))
            num2 = float(request.GET.get('num2', 0))
            result = num1 * num2
        except ValueError:
            error = "Please enter valid numbers"
    return render(request, 'calculator.html', {'result': result, 'error': error}) 

def divide_view(request): 
    result = None
    error = None
    if request.method == 'GET':
        try:
            num1 = float(request.GET.get('num1', 0))
            num2 = float(request.GET.get('num2', 1))
            if num2 == 0:
                error = "Error: Division by zero is not allowed."
            else:
                result = num1 / num2
        except ValueError:
            error = "Please enter valid numbers"
    return render(request, 'calculator.html', {'result': result, 'error': error}) 