from django.shortcuts import render

def base(request):
    return render(request, 'base.html')

def sender_view(request):
    return render(request, 'sender.html')

def receiver_view(request):
    return render(request, 'receiver.html')

def history_view(request):
    return render(request, 'history.html')

def locker_view(request):
    return render(request, 'locker.html')

def locker_verify_view(request):
    return render(request, 'locker_verify.html')

def login_view(request):
    return render(request, 'login.html')