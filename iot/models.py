from django.db import models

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
    led = models.CharField(max_length=10, default="off")
    fan = models.CharField(max_length=10, default="off")
    window = models.CharField(max_length=10, default="closed")

    def __str__(self):
        return f"{self.residence_id} - LED:{self.led}"
# Create your models here.
