"""
URL configuration for pixelockProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from coreApp import views
from transfersApp.views import SenderView, ReceiverView, HistoryView
from lockerApp import views


urlpatterns = [
    
  #  path('', views.base, name='base'),
    path('send/', views.sender_view, name='sender_page'),
    path('receive/', views.receiver_view, name='receiver_page'),
    path('history/', views.history_view, name='history_page'),
    path('locker/', views.locker_view, name='locker_page'),
    path('login/', views.login_view, name='login_page'),
    path('locker_verify/',views.locker_verify_view, name='locker_verify_page'),


  #  path('', SenderView.as_view(), name='home'),
    path('send/', SenderView.as_view(), name='sender'),
    path('receive/', ReceiverView.as_view(), name='receiver'),
    path('history/', HistoryView.as_view(), name='history'),
    path('accounts/', include('django.contrib.auth.urls')),

    path('admin/', admin.site.urls),
    path('', views.create_locker, name='create_locker'),
    path('<locker/', views.view_locker, name='view_locker'),
]



