from django.db import models


class Account(models.Model):
    Name = models.CharField(max_length=50)
    A_number = models.IntegerField()
    IFSC_code = models.CharField(max_length=50)
    A_name = models.CharField(max_length=30)
