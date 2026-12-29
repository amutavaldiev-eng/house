from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static



router = DefaultRouter()
router.register('',CategoryAPIView,basename='category')
urlpatterns = [
    path('category/',include(router.urls)),
    path('house/',HouseCreatelist.as_view(),name='house'),
    path('house/<int:pk>',HouseDeleetUodate.as_view(),name='house_UPDATE'),
    path('order/', OrderCreateAPIView.as_view(), name='order_create'),
    path('order/<int:pk>/', OrderDeleteAPIView.as_view(), name='order_delete'),
]
    
