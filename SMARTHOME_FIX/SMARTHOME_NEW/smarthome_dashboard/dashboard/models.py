from django.db import models


class Device(models.Model):

    DEVICE_TYPES = [
    ('Lamp', 'Lamp'),
    ('AC', 'AC'),
    ('CCTV', 'CCTV'),
    ('Door', 'Door'),
    ('Vacuum', 'Vacuum Cleaner'),
]

    name = models.CharField(max_length=100)

    device_type = models.CharField(
        max_length=20,
        choices=DEVICE_TYPES
    )

    status = models.BooleanField(default=False)

    power_usage = models.IntegerField(default=0)

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name


class ActivityLog(models.Model):

    message = models.CharField(max_length=255)

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.message