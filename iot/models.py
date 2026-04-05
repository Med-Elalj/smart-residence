from django.db import models
from django.forms.models import model_to_dict
import json

class SensorData(models.Model):

    residence_id = models.CharField(max_length=50)

    temperature = models.FloatField()
    humidity = models.FloatField()
    gas = models.IntegerField()
    smoke = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.residence_id} - Temp:{self.temperature}"
class DeviceState(models.Model):
    residence_id = models.CharField(max_length=50, unique=True)
    led = models.BooleanField(default=False)
    fan = models.BooleanField(default=False)
    window = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.residence_id} - LED:{self.led}, FAN:{self.fan}, WINDOW:{self.window}."
    

    def json(self):
        """
        Returns the model instance as a JSON string.
        """
        return json.dumps(model_to_dict(self))
# Create your models here.
