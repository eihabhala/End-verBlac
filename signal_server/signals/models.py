from django.db import models

# Create your models here.
class TradingSignal(models.Model):
        symbol = models.CharField(max_length=10)
        action = models.CharField(max_length=10)
        timestamp = models.DateTimeField(auto_now_add=True)

        def __str__(self):
                return f"{self.timestamp} - {self.action} {self.symbol}"
