from django.db import models
from django.contrib.auth.models import User
from django.db import models

class Master(models.Model):
    name = models.CharField(max_length=100)
    specialty = models.CharField(max_length=100, blank=True)
    photo = models.ImageField(upload_to='maasters/', blank=True)

    def __str__(self):
        return self.name
    
class Service(models.Model):
    title = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    master = models.ForeignKey(Master, on_delete=models.CASCADE)

    def __str__(self):
        return self.name
    
class Appointment(models.Model):
    usser = models.ForeignKey(User, on_delete=models.CASCADE)
    master = models.ForeignKey(Master, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()

    def __str__(self):
        return f"{self.user} - {self.date} {self.time}"

