from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Locker
from django.utils import timezone

def create_locker(request):
    if request.method == "POST":
        name = request.POST.get('name')
        content = request.POST.get('content')
        password = request.POST.get('password')
        
        # Create the object
        locker = Locker(name=name, content=content)
        # Hash the password using your model method
        locker.set_locker_password(password)
        locker.save()
        
        messages.success(request, f"Locker '{name}' created successfully!")
        return redirect('view_locker', slug=locker.slug)
    
    return render(request, 'lockerApp/create.html')

def view_locker(request, slug):
    locker = get_object_or_404(Locker, slug=slug)
    
    # Check if the locker has expired
    if locker.is_expired:
        return render(request, 'lockerApp/expired.html', {'locker': locker})
    
    context = {'locker': locker, 'locked': True}

    if request.method == "POST":
        entered_password = request.POST.get('password')
        
        # Use your model method to check the hashed password
        if locker.check_locker_password(entered_password):
            context['locked'] = False
            context['content'] = locker.content
        else:
            messages.error(request, "Incorrect password. Access denied.")
            
    return render(request, 'lockerApp/view.html', context)
