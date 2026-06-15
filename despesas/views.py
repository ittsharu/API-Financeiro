from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Despesa
from .serializers import DespesaSerializer


class DespesaViewSet(viewsets.ModelViewSet):
    """
    CRUD completo de Despesas.

    GET    /api/despesas/        -> Lista todas as despesas
    POST   /api/despesas/        -> Cadastra nova despesa
    GET    /api/despesas/{id}/   -> Busca despesa por ID
    PUT    /api/despesas/{id}/   -> Edita despesa completa
    PATCH  /api/despesas/{id}/   -> Edita despesa parcial
    DELETE /api/despesas/{id}/   -> Exclui despesa
    """
    queryset = Despesa.objects.all()
    serializer_class = DespesaSerializer

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response({
            'count': queryset.count(),
            'despesas': serializer.data
        })

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(
            {'mensagem': 'Despesa cadastrada com sucesso!', 'despesa': serializer.data},
            status=status.HTTP_201_CREATED
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(
            {'mensagem': 'Despesa atualizada com sucesso!', 'despesa': serializer.data}
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        descricao = instance.descricao
        self.perform_destroy(instance)
        return Response(
            {'mensagem': f'Despesa "{descricao}" excluída com sucesso!'},
            status=status.HTTP_200_OK
        )
