from django.shortcuts import render,redirect
from django.views.generic import View,UpdateView
from task_app.forms import TodoForm
from task_app.models import Todo
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.db.models import Q
# Create your views here.

class AddList(View):
    
    def get(self,request):
        
        form = TodoForm()
        
        return render(request,'Add_list.html',{'form':form})

    def post(self,request):
        
        print(request.POST)
        
        form=TodoForm(request.POST) #if we use Model form we only have to give this much
        
        if form.is_valid():
            
            print(form.cleaned_data)
                        #to clean the csrf token
                        
            todo=form.save(commit=False)
                         #saves only if the form is valid
            todo.user=request.user
                        #links them to logged user
                        
            todo.save()
            
        # return render(request,'Add_list.html',{'form':form})
        return redirect('home')
    
class ViewList(View):
    
    def get(self,request):
        
        todo=Todo.objects.filter(user=request.user)
        
        return render(request,'view_list.html',{'todo':todo})
    
    
# class UpdateList(View):
    
    # def get(self,request,**kwargs):
        
    #     id=kwargs.get('pk')
        
    #     todo=Todo.objects.get(user=request.user,id=id)
        
    #     form=TodoForm(instance=todo)
         
    #     return render(request,"update_list.html",{'form':form})

class UpdateView(UpdateView):
    
    model=Todo
    
    form_class=TodoForm
    
    template_name='update_list.html'
    
    success_url=reverse_lazy('home') #to redirect to home page after update
    
    def get_queryset(self):
        
        return Todo.objects.filter(user=self.request.user)
    
    # def get_queryset(self):
        
    #     return Expense.objects.filter(user=self.request.user)
         
    
class DeleteList(View):
    
    def get(self,request,**kwargs):
        
        id=kwargs.get('pk')
        
        todo=get_object_or_404(Todo,id=id,user=request.user)
        
        todo.delete()
        
        return redirect('home')
        
class TaskComplete(View):
    def get(self,request,**kwargs):
        id=kwargs.get('pk')
        task=get_object_or_404(Todo,id=id,user=request.user)       
        task.is_completed=True
        task.save()
        return redirect('home')
    
class SearchView(View):
    
    template_name="task_search.html"
    
    def get(self,request):
        
        query=request.GET.get('q')
        
        tasks=Todo.objects.filter(user=request.user)
        
        if query:
            
            tasks=tasks.filter(Q(task__icontains=query) | Q(priority__icontains=query)) 
             
        return render(request,self.template_name,{'tasks':tasks})  


        
        