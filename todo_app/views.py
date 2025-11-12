from django.shortcuts import render,redirect
from django.views.generic import View
from todo_app.forms import UserregisterForm
from todo_app.models import User
from django.contrib.auth import authenticate,login,logout
from task_app.models import Todo


# Create your views here.

class RegisterView(View):
    
    def get(self,request):
        
        form= UserregisterForm()
        
        return render(request,'signup.html',{'form':form})
    
    def post(self,request):
        
        print(request.POST)
        
        username=request.POST.get('username')
        
        first_name=request.POST.get('first_name')
        
        last_name=request.POST.get('last_name')
        
        password=request.POST.get('password')
        
        email=request.POST.get('email')
        
        User.objects.create_user(username=username,first_name=first_name,last_name=last_name,password=password,email=email)
        
        form = UserregisterForm()
        
        return render(request,'signup.html',{'form':form})
    
class LoginView(View): #we dont need to add forms.py here because we are just evaluating if they are equal or not
    
    def get(self,request):
        
        return render(request,'signin.html')
    
    def post(self,request):
        
        print(request.POST)
        
        username=request.POST.get('username')
        password=request.POST.get('password')
        
        user=authenticate(request,username=username,password=password)
        
        if user:
            
            login(request,user)
            
            return redirect('home')
        
        return redirect(request,'signin.html')
    
class LogoutView(View):
    
    def get(self,request):
        
        logout(request)
        
        return redirect('home')
    
class BaseView(View):
    
    def get(self,request):
        
        if request.user.is_authenticated:
        
            todo = Todo.objects.filter(user=request.user)
            
            total_task=todo.count()
            
            return render(request,'home.html',{'todo':todo,'total_task':total_task})
        
        return render(request,'home.html')