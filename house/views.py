from django.shortcuts import render
from rest_framework.response import Response
from django.contrib.auth.models import User
from rest_framework.viewsets import ModelViewSet
from rest_framework import status,generics
from rest_framework.permissions import IsAuthenticated,IsAdminUser,AllowAny
from .serializer import *
from django_filters.rest_framework import DjangoFilterBackend
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page


class CategoryAPIView(ModelViewSet):
    serializer_class = CategorySerializer
    queryset = Category.objects.all()
    @method_decorator(cache_page(60 * 15))  
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    



class HouseCreatelist(generics.ListCreateAPIView):
    queryset = House.objects.all()
    serializer_class = HouseSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['category', 'price', 'rooms']
    def perform_create(self, serializer):
        serializer.save(seller=self.request.user)
    

class HouseDeleetUodate(generics.RetrieveUpdateDestroyAPIView):
    queryset = House.objects.all()
    serializer_class = HouseSerializer
    permission_classes = [AllowAny]
    





class OrderCreateAPIView(generics.CreateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class OrderDeleteAPIView(generics.DestroyAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)