import json
from django.http import JsonResponse
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from .models import SensorData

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
    
def get_data(request):

    data = SensorData.objects.last()

    return JsonResponse({
        "residence_id": data.residence_id,
        "temperature": data.temperature,
        "humidity": data.humidity,
        "gas": data.gas,
        "smoke": data.smoke
    })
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

from django.http import JsonResponse
from .models import DeviceState

def led_on(request, residence_id):
    obj, created = DeviceState.objects.get_or_create(residence_id=residence_id)
    obj.led = "on"
    obj.save()
    return JsonResponse({"residence": residence_id, "led": "on"})

def led_off(request, residence_id):
    obj, created = DeviceState.objects.get_or_create(residence_id=residence_id)
    obj.led = "off"
    obj.save()
    return JsonResponse({"residence": residence_id, "led": "off"})

def led_status(request, residence_id):
    obj, created = DeviceState.objects.get_or_create(residence_id=residence_id)
    return JsonResponse({
        "residence": residence_id,
        "led": obj.led
    })


window_states = {}

def window_open(request, residence_id):

    window_states[residence_id] = "open"

    return JsonResponse({
        "residence": residence_id,
        "window": "open"
    })


def window_close(request, residence_id):

    window_states[residence_id] = "closed"

    return JsonResponse({
        "residence": residence_id,
        "window": "closed"
    })


def window_status(request, residence_id):

    state = window_states.get(residence_id, "closed")

    return JsonResponse({
        "residence": residence_id,
        "window": state
    })


from django.http import JsonResponse

def fan_status(request,residence_id):
    return JsonResponse({
        "residence": residence_id,
        "fan": "off"
    })
fan_states = {}

def fan_on(request, residence_id):
    fan_states[residence_id] = "on"
    return JsonResponse({
        "residence": residence_id,
        "fan": "on"
    })

def fan_off(request, residence_id):
    fan_states[residence_id] = "off"
    return JsonResponse({
        "residence": residence_id,
        "fan": "off"
    })
# Create your views here.
