from django.shortcuts import render
from django.contrib import messages

def calculator(request):
    result = None
    
    if request.method == 'POST':
        try:
            num1 = float(request.POST.get('num1', 0))
            num2 = float(request.POST.get('num2', 0))
            operation = request.POST.get('operation')
            
            if operation == 'add':
                result = num1 + num2
            elif operation == 'subtract':
                result = num1 - num2
            elif operation == 'multiply':
                result = num1 * num2
            elif operation == 'divide':
                if num2 == 0:
                    messages.error(request, 'Cannot divide by zero!')
                else:
                    result = num1 / num2
            
            context = {
                'result': result,
                'num1': num1,
                'num2': num2,
                'operation': operation
            }
            return render(request, 'calculator/index.html', context)
            
        except ValueError:
            messages.error(request, 'Please enter valid numbers!')
    
    return render(request, 'calculator/index.html')
# Create your views here.
