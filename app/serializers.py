from rest_framework import serializers
from app.models import *

class Acc_serializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = '__all__'
    