from django.db import models
from datetime import datetime
# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length=100)
    about  = models.TextField(blank = True)
    company = models.CharField(max_length=100,blank = True)
    salary = models.IntegerField(default = 0)
    image_field = models.ImageField(upload_to='photos',blank = True)
    is_active = models.BooleanField(default=False)
    joining_date = models.DateTimeField(default = datetime.now,blank = True)
    # main field to display
    def __str__(self):
        return self.name