from rest_framework import viewsets

from .models import ContaBancaria
from .serializers import ContaBancariaSerializer


class ContaBancariaViewSet(viewsets.ModelViewSet):
    queryset = ContaBancaria.objects.all()
    serializer_class = ContaBancariaSerializer
