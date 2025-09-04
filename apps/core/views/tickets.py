from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from ..models import Ticket, Interacao, Anexo, Notificacao
from ..serializers import (
    TicketSerializer, TicketCreateSerializer,
    InteracaoSerializer, AnexoSerializer, NotificacaoSerializer
)
from django.db.models import Q
from django.utils import timezone
from django.contrib.auth.models import User


class TicketViewSet(viewsets.ModelViewSet):
    queryset = Ticket.objects.all()
    serializer_class = TicketSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filtros
        status = self.request.query_params.get('status', None)
        prioridade = self.request.query_params.get('prioridade', None)
        categoria = self.request.query_params.get('categoria', None)
        search = self.request.query_params.get('search', None)
        
        if status:
            queryset = queryset.filter(status=status)
        if prioridade:
            queryset = queryset.filter(prioridade=prioridade)
        if categoria:
            queryset = queryset.filter(categoria_id=categoria)
        if search:
            queryset = queryset.filter(
                Q(titulo__icontains=search) |
                Q(descricao__icontains=search)
            )
        
        # Ordenação
        ordering = self.request.query_params.get('ordering', '-criado_em')
        if ordering:
            queryset = queryset.order_by(ordering)
        
        return queryset

    def get_serializer_class(self):
        if self.action == 'create':
            return TicketCreateSerializer
        return TicketSerializer

    def perform_create(self, serializer):
        ticket = serializer.save(criado_por=self.request.user)
        
        # Criar notificação para os administradores
        admin_users = User.objects.filter(tipo='admin', ativo=True)
        for admin in admin_users:
            Notificacao.objects.create(
                usuario=admin,
                ticket=ticket,
                mensagem=f'Novo ticket criado: {ticket.titulo}'
            )

    @action(detail=False, methods=['get'])
    def meus_chamados(self, request):
        # Filtros
        status = request.query_params.get('status', None)
        prioridade = request.query_params.get('prioridade', None)
        categoria = request.query_params.get('categoria', None)
        search = request.query_params.get('search', None)
        
        # Base query para tickets do usuário
        queryset = Ticket.objects.filter(
            Q(criado_por=request.user) | Q(atribuido_para=request.user)
        )
        
        # Aplicar filtros
        if status:
            queryset = queryset.filter(status=status)
        if prioridade:
            queryset = queryset.filter(prioridade=prioridade)
        if categoria:
            queryset = queryset.filter(categoria_id=categoria)
        if search:
            queryset = queryset.filter(
                Q(titulo__icontains=search) |
                Q(descricao__icontains=search)
            )
        
        # Ordenação
        ordering = request.query_params.get('ordering', '-criado_em')
        if ordering:
            queryset = queryset.order_by(ordering)
        
        # Paginação
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def atribuir(self, request, pk=None):
        ticket = self.get_object()
        atendente_id = request.data.get('atendente_id')
        
        if not atendente_id:
            return Response(
                {'error': 'ID do atendente é obrigatório'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            atendente = User.objects.get(id=atendente_id, tipo='analista')
        except User.DoesNotExist:
            return Response(
                {'error': 'Atendente não encontrado'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        ticket.atribuido_para = atendente
        ticket.save()
        
        # Criar notificação para o atendente
        Notificacao.objects.create(
            usuario=atendente,
            ticket=ticket,
            mensagem=f'Ticket atribuído para você: {ticket.titulo}'
        )
        
        return Response(self.get_serializer(ticket).data)

    @action(detail=True, methods=['post'])
    def resolver(self, request, pk=None):
        ticket = self.get_object()
        ticket.status = 'resolvido'
        ticket.resolvido_em = timezone.now()
        ticket.save()
        
        # Criar notificação para o cliente
        Notificacao.objects.create(
            usuario=ticket.criado_por,
            ticket=ticket,
            mensagem=f'Seu ticket foi resolvido: {ticket.titulo}'
        )
        
        return Response(self.get_serializer(ticket).data)

    @action(detail=True, methods=['post'])
    def cancelar(self, request, pk=None):
        ticket = self.get_object()
        ticket.status = 'cancelado'
        ticket.save()
        
        # Criar notificação para o atendente (se houver)
        if ticket.atribuido_para:
            Notificacao.objects.create(
                usuario=ticket.atribuido_para,
                ticket=ticket,
                mensagem=f'Ticket cancelado: {ticket.titulo}'
            )
        
        return Response(self.get_serializer(ticket).data)


class InteracaoViewSet(viewsets.ModelViewSet):
    queryset = Interacao.objects.all()
    serializer_class = InteracaoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        ticket_id = self.request.query_params.get('ticket_id')
        if ticket_id:
            return Interacao.objects.filter(ticket_id=ticket_id)
        return Interacao.objects.none()

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)

        # Criar notificação
        ticket = serializer.validated_data['ticket']
        if ticket.atribuido_para:
            Notificacao.objects.create(
                usuario=ticket.atribuido_para,
                ticket=ticket,
                mensagem=f'Nova interação no ticket: {ticket.titulo}'
            )


class AnexoViewSet(viewsets.ModelViewSet):
    queryset = Anexo.objects.all()
    serializer_class = AnexoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        ticket_id = self.request.query_params.get('ticket_id')
        if ticket_id:
            return Anexo.objects.filter(ticket_id=ticket_id)
        return Anexo.objects.none()


class NotificacaoViewSet(viewsets.ModelViewSet):
    queryset = Notificacao.objects.all()
    serializer_class = NotificacaoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Notificacao.objects.filter(usuario=self.request.user)

    @action(detail=True, methods=['post'])
    def marcar_como_lida(self, request, pk=None):
        notificacao = self.get_object()
        notificacao.lida = True
        notificacao.save()
        return Response(NotificacaoSerializer(notificacao).data) 