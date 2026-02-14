from django.shortcuts import render, redirect, get_object_or_404
from .models import ToDo
from todo.forms import ToDoForm

# CREATE
def create_todo_view(request):
    if request.method == 'POST':
        form = ToDoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('/todo_list/')
    else:
        form = ToDoForm()

    return render(
        request,
        template_name="todo/create_task.html",
        context = {
            "form" : form
        }
    )

# READ
def read_todo_view(request):
    if request.method == "GET":
        todo = ToDo.objects.all()
    return render(
        request, 
        template_name='todo/todo_list.html',
        context={
            'todo' : todo
        }
    )

# UPDATE
def update_todo_view(request, id):
    todo_id = get_object_or_404(ToDo, id=id)
    if request.method == "POST":
        form = ToDoForm(request.POST, instance=todo_id)
        if form.is_valid():
            form.save()
            return redirect("/todo_list/")
    else:
        form = ToDoForm(instance=todo_id)
    
    return render(
        request,
        template_name="todo/update_todo.html",
        context = {
            "form" : form,
            "todo_id" : todo_id
        }
    )
# DELETE
def delete_todo_view(request, id):
    todo_id = get_object_or_404(ToDo, id=id)
    todo_id.delete()
    return redirect('/todo_list/')        
