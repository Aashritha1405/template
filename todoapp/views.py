from django.shortcuts import render,redirect
from .models import Todo
from django.http import HttpResponse


def Create(request):
    if request.method=="POST":
        title=request.POST.get("title")
        status=request.POST.get("status")
        todo=Todo(title=title, status=status)
        todo.save()
        return redirect("home")
    return render(request,"create.html")

def Home(request):
    todos=Todo.objects.all()
    print(Todo.objects.values())
    context={"data":todos}
    return render(request,"home.html",context)

def Form(request):

    return render(request,"todoForm.html")

def Update(request,id):
    # print(id)
    todo=Todo.objects.get(id=id)
    if request.method=="POST":
        todo.title=request.POST.get("todo")
        todo.status=request.POST.get("todo1")
        todo.save()
        return redirect("home")
    context={"todo":todo}   
    return render(request,"update.html",context)
    
def Delete(request,id):
    todo=Todo.objects.get(id=id)
    todo.delete()
    return redirect("home")