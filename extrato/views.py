from rest_framework import viewsets

from .models import Extrato
from .serializers import ExtratoSerializer


class ExtratoViewSet(viewsets.ModelViewSet):
    queryset = Extrato.objects.all()
    serializer_class = ExtratoSerializer
