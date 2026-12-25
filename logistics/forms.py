from django import forms

from .models import Shipment


class ShipmentForm(forms.ModelForm):
    class Meta:
        model = Shipment
        fields = [
            'tracking_code',
            'sender_name',
            'receiver_name',
            'origin_hub',
            'dest_hub',
            'rider',
            'delivery_fee',
            'cod_amount',
            'status',
        ]
