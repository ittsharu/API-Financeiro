from rest_framework import viewsets

from .models import MetaFinanceira
from .serializers import MetaSerializer


# Create your views here.
class MetaViewSet(viewsets.ModelViewSet):
    queryset = MetaFinanceira.objects.all()
    serializer_class = MetaSerializer
