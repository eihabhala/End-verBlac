from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import TradingSignal
from .serializers import TradingSignalSerializer

@api_view(['POST'])
def webhook(request):
        serializer = TradingSignalSerializer(data=request.data)
        if serializer.is_valid():
                serializer.save()
                return Response({"status": "received"}, status=200)
        return Response(serializer.errors, status=400)

@api_view(['GET'])
def get_latest_signal(request):
        signal = TradingSignal.objects.last()
        if signal:
                return Response({
                        "symbol": signal.symbol,
                                            "action": signal.action,
                                            "timestamp": signal.timestamp
                                        })
        return Response({"signal": None})
