from django.shortcuts import render
from django.http import HttpResponse,HttpRequest
# Create your views here.

def info(request):
    return HttpResponse('We will get job')

def wishes(request):
    obj = render(request,'second.html')
    return obj

def calculator(request):
    if request.method == 'GET':
        return render(request,'secondApp/calculator.html')
    if request.method == 'POST':
        v1 = int(request.POST.get('t1'))
        v2 = int(request.POST.get('t2'))
        if 'Add' in request.POST:
            res=v1+v2
            action='Addition'
        elif 'Sub' in request.POST:
            res=v1-v2
            action='Subtraction'
        elif 'Multi' in request.POST:
            res=v1*v2
            action='Multiplication'
        else:
            res=v2/v1
            action='Division'

        return render(request, 'secondApp/calculator.html',{'result':res, 'action':action})
    
def mathtable(request):
    if request.method == 'GET':
        return render(request,'secondApp/mtable.html')
    if request.method == 'POST':
        num = int(request.POST['t1'])
        output=[]
        for i in range(1,11):
            output.append(str(num)+' * '+str(i)+' = '+str(i*num))
        return render(request,'secondApp/mtable.html',{'output':output})