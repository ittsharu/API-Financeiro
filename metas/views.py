from rest_framework import viewsets, status
from rest_framework.response import Response

from .models import MetaFinanceira
from .serializers import MetaFinanceiraSerializer


class MetaFinanceiraViewSet(viewsets.ModelViewSet):
    queryset = MetaFinanceira.objects.all()
    serializer_class = MetaFinanceiraSerializer

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)

        return Response({
            'count': queryset.count(),
            'metas': serializer.data
        })

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)

        return Response(
            {
                'mensagem': 'Meta cadastrada com sucesso!',
                'meta': serializer.data
            },
            status=status.HTTP_201_CREATED
        )