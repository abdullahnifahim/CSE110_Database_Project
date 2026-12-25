from django.urls import path

from . import views

urlpatterns = [
    path('', views.shipment_list, name='shipment_list'),
    path('track/<str:tracking_code>/', views.tracking_timeline, name='tracking_timeline'),
]
