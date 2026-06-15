from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Receita
from .serializers import ReceitaSerializer


class ReceitaViewSet(viewsets.ModelViewSet):
    """
    CRUD completo de Receitas.

    GET    /api/receitas/        -> Lista todas as receitas
    POST   /api/receitas/        -> Cadastra nova receita
    GET    /api/receitas/{id}/   -> Busca receita por ID
    PUT    /api/receitas/{id}/   -> Edita receita completa
    PATCH  /api/receitas/{id}/   -> Edita receita parcial
    DELETE /api/receitas/{id}/   -> Exclui receita
    """
    queryset = Receita.objects.all()
    serializer_class = ReceitaSerializer

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response({
            'count': queryset.count(),
            'receitas': serializer.data
        })

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(
            {'mensagem': 'Receita cadastrada com sucesso!', 'receita': serializer.data},
            status=status.HTTP_201_CREATED
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(
            {'mensagem': 'Receita atualizada com sucesso!', 'receita': serializer.data}
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        descricao = instance.descricao
        self.perform_destroy(instance)
        return Response(
            {'mensagem': f'Receita "{descricao}" excluída com sucesso!'},
            status=status.HTTP_200_OK
        )
