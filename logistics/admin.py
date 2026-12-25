from django.contrib import admin

from .models import Hub, Rider, Shipment, TrackingEvent


@admin.register(Hub)
class HubAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'city')
    list_filter = ('city',)
    search_fields = ('name', 'city')


@admin.register(Rider)
class RiderAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'phone', 'hub')
    list_filter = ('hub',)
    search_fields = ('name', 'phone', 'hub__name')


@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = (
        'tracking_code',
        'sender_name',
        'receiver_name',
        'origin_hub',
        'dest_hub',
        'rider',
        'delivery_fee',
        'cod_amount',
        'status',
        'created_at',
    )
    list_filter = ('status', 'origin_hub', 'dest_hub', 'created_at')
    search_fields = ('tracking_code', 'sender_name', 'receiver_name')


@admin.register(TrackingEvent)
class TrackingEventAdmin(admin.ModelAdmin):
    list_display = ('id', 'shipment', 'hub', 'note', 'created_at')
    list_filter = ('hub', 'created_at')
    search_fields = ('shipment__tracking_code', 'note', 'hub__name')
