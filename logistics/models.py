from django.db import models


class Hub(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} ({self.city})"


class Rider(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, unique=True)
    hub = models.ForeignKey(Hub, on_delete=models.PROTECT, related_name='riders')

    def __str__(self):
        return f"{self.name} - {self.hub.name}"


class Shipment(models.Model):
    class Status(models.TextChoices):
        CREATED = 'Created', 'Created'
        IN_TRANSIT = 'In Transit', 'In Transit'
        DELIVERED = 'Delivered', 'Delivered'

    tracking_code = models.CharField(max_length=32, unique=True)
    sender_name = models.CharField(max_length=100)
    receiver_name = models.CharField(max_length=100)
    origin_hub = models.ForeignKey(
        Hub,
        on_delete=models.PROTECT,
        related_name='sent_shipments',
    )
    dest_hub = models.ForeignKey(
        Hub,
        on_delete=models.PROTECT,
        related_name='received_shipments',
    )
    rider = models.ForeignKey(
        Rider,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='shipments',
    )
    delivery_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    cod_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.CREATED,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at', '-id']

    def __str__(self):
        return f"{self.tracking_code} ({self.status})"


class TrackingEvent(models.Model):
    shipment = models.ForeignKey(
        Shipment,
        on_delete=models.CASCADE,
        related_name='events',
    )
    hub = models.ForeignKey(Hub, on_delete=models.PROTECT, related_name='tracking_events')
    note = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at', 'id']

    def __str__(self):
        return f"{self.shipment.tracking_code}: {self.note}"
