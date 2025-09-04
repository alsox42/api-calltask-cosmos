from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from ..models import Avaliacao, Artigo
from ..serializers import AvaliacaoSerializer, ArtigoSerializer


class AvaliacaoViewSet(viewsets.ModelViewSet):
    queryset = Avaliacao.objects.all()
    serializer_class = AvaliacaoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        ticket_id = self.request.query_params.get('ticket_id')
        if ticket_id:
            return Avaliacao.objects.filter(ticket_id=ticket_id)
        return Avaliacao.objects.none()

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)


class ArtigoViewSet(viewsets.ModelViewSet):
    queryset = Artigo.objects.all()
    serializer_class = ArtigoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        categoria_id = self.request.query_params.get('categoria_id')
        if categoria_id:
            return Artigo.objects.filter(categoria_id=categoria_id, ativo=True)
        return Artigo.objects.filter(ativo=True)

    def perform_create(self, serializer):
        serializer.save(criado_por=self.request.user)

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.IsAuthenticated()]
        return [permissions.IsAdminUser()] 