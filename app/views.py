from django.shortcuts import render

from .models import Account
from .serializers import Acc_serializer
from rest_framework import generics


class All_data(generics.ListCreateAPIView):
    queryset = Account.objects.all()
    serializer_class = Acc_serializer


class Single_data(generics.RetrieveUpdateDestroyAPIView):
    queryset = Account.objects.all()
    serializer_class = Acc_serializer