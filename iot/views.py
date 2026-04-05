import json
from django.http import JsonResponse
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from .models import SensorData
from django.utils import timezone
from datetime import timedelta
@csrf_exempt
def receive_data(request):

    if request.method == "POST":

        data = json.loads(request.body)

        SensorData.objects.create(
            residence_id=data["residence_id"],
            temperature=data["temperature"],
            humidity=data["humidity"],
            gas=data["gas"],
            smoke=data["smoke"]
        )

        return JsonResponse({"message": "data saved"})
    
def get_data(request, residence_id):

    data = SensorData.objects.last()

    return JsonResponse({
        "residence_id": data.residence_id,
        "temperature": data.temperature,
        "humidity": data.humidity,
        "gas": data.gas,
        "smoke": data.smoke
    })

def get_sensor_history(request, residence_id,time):

    one_hour_ago = timezone.now() - timedelta(seconds=time)

    data = SensorData.objects.filter(residence_id=residence_id,created_at__gte=one_hour_ago).values("created_at", "temperature", "humidity", "gas")

    return JsonResponse(list(data), safe=False)

def home(request):
    return render(request, "home.html")
def login_view(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("/dashboard/")

    return render(request, "login.html")
def dashboard(request):
    return render(request,"dashboard.html")
def control(request):
    return render(request,"control.html")
def historique(request):
    return render(request,"historique.html")

from .models import DeviceState
from django.forms.models import model_to_dict
from .mqtt_client import client
def set_on(request, device, residence_id):
    obj, created = DeviceState.objects.get_or_create(residence_id=residence_id)
    setattr(obj, device, True)
    obj.save()
    try:
        client.publish(f"/home/{residence_id}/commands",obj.json())
        print(f"/home/{residence_id}/commands",obj.json())
    except Exception as e:
        print("WAAAA ERROR:", e)
    return JsonResponse({"residence": residence_id, device: getattr(obj, device)})

def set_off(request, device, residence_id):
    obj, created = DeviceState.objects.get_or_create(residence_id=residence_id)
    setattr(obj, device, False)
    obj.save()
    try:
        client.publish(f"/home/{residence_id}/commands",obj.json())
        print(f"/home/{residence_id}/commands",obj.json())
    except Exception as e:
        print("WAAAA ERROR:", e)
    return JsonResponse({"residence": residence_id, device: getattr(obj, device)})

def get_status(request, device, residence_id):
    obj, created = DeviceState.objects.get_or_create(residence_id=residence_id)
    return JsonResponse({
        "residence": residence_id,
        device: getattr(obj, device)
    })

# Create your views here.

def all_status(request, residence_id):
    obj, created = DeviceState.objects.get_or_create(residence_id=residence_id)
    return JsonResponse({
        "id": residence_id,
        "led": obj.led,
        "fan": obj.fan,
        "window": obj.window
    })