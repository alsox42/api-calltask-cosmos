from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import (
    User, SLA, Categoria, Ticket, Interacao,
    Anexo, Notificacao, Avaliacao, Artigo
)

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'email', 'nome', 'tipo', 'ativo']
        read_only_fields = ['id', 'ativo']


class SLASerializer(serializers.ModelSerializer):
    class Meta:
        model = SLA
        fields = '__all__'


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = '__all__'


class TicketCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ticket
        fields = ['titulo', 'descricao', 'prioridade', 'categoria']


class TicketSerializer(serializers.ModelSerializer):
    criado_por = UserSerializer(read_only=True)
    atribuido_para = UserSerializer(read_only=True)
    categoria = CategoriaSerializer(read_only=True)

    class Meta:
        model = Ticket
        fields = '__all__'
        read_only_fields = ['criado_por', 'criado_em', 'atualizado_em', 'resolvido_em']


class InteracaoSerializer(serializers.ModelSerializer):
    usuario = UserSerializer(read_only=True)

    class Meta:
        model = Interacao
        fields = '__all__'
        read_only_fields = ['usuario', 'criado_em']


class AnexoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Anexo
        fields = '__all__'
        read_only_fields = ['criado_em']


class NotificacaoSerializer(serializers.ModelSerializer):
    usuario = UserSerializer(read_only=True)
    ticket = TicketSerializer(read_only=True)

    class Meta:
        model = Notificacao
        fields = '__all__'
        read_only_fields = ['criada_em']


class AvaliacaoSerializer(serializers.ModelSerializer):
    usuario = UserSerializer(read_only=True)
    ticket = TicketSerializer(read_only=True)

    class Meta:
        model = Avaliacao
        fields = '__all__'
        read_only_fields = ['usuario', 'criado_em']


class ArtigoSerializer(serializers.ModelSerializer):
    criado_por = UserSerializer(read_only=True)
    categoria = CategoriaSerializer(read_only=True)

    class Meta:
        model = Artigo
        fields = '__all__'
        read_only_fields = ['criado_por', 'criado_em', 'atualizado_em'] 