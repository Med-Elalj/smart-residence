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
from django.urls import path, register_converter
from .converters import DeviceConverter
from iot.views import control, login_view, receive_data, get_data, home, dashboard, set_on, set_off, get_status, all_status, get_sensor_history, historique


register_converter(DeviceConverter, 'device')
urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', login_view, name='login'),
    path('api/sensors/', receive_data),
    path('api/data/<str:residence_id>', get_data),
    path("api/sensor-history/<str:residence_id>/<int:time>/", get_sensor_history),
    path('', home),
    path('dashboard/', dashboard),
    path("control/", control),
    path('historique/', historique),
    path('api/<device:device>/on/<str:residence_id>/', set_on),
    path('api/<device:device>/off/<str:residence_id>/', set_off),
    path('api/<device:device>/status/<str:residence_id>/', get_status),
    path('api/all/status/<str:residence_id>/', all_status),
]
