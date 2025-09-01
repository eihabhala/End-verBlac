
from rest_framework import serializers
from .models import TradingSignal

class TradingSignalSerializer(serializers.ModelSerializer):
        class Meta:
                model = TradingSignal
                fields = '__all__'
