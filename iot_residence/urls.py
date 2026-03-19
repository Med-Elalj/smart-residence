"""
URL configuration for iot_residence project.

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
from iot import views
from django.contrib import admin
from django.urls import path
from iot.views import control, led_status, login_view
from iot.views import receive_data, get_data, home
from iot.views import dashboard
from iot.views import led_on, led_off
from iot.views import window_open, window_close, window_status

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', login_view, name='login'),
     path('api/sensors/', receive_data),
     path('api/data/', get_data),
      path('', home),
      path('dashboard/', dashboard),
      path('api/led/on/<str:residence_id>/', led_on),
      path('api/led/off/<str:residence_id>/', led_off),
      path('api/led/status/<str:residence_id>/', led_status),
      path('api/window/open/<str:residence_id>/', window_open),
    path('api/window/close/<str:residence_id>/', window_close),
     path('api/window/status/<str:residence_id>/', window_status),
     path('api/fan/status/<str:residence_id>/', views.fan_status),
     path('api/fan/on/<str:residence_id>/', views.fan_on),
path('api/fan/off/<str:residence_id>/', views.fan_off),
path("control/", control),
]
