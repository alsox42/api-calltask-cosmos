from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import (
    User, Ticket, Interacao, Anexo, Notificacao,
    SLA, Categoria, Avaliacao, Artigo
)

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('email', 'nome', 'tipo', 'ativo', 'is_staff')
    list_filter = ('tipo', 'ativo', 'is_staff')
    search_fields = ('email', 'nome')
    ordering = ('email',)
    filter_horizontal = ('groups', 'user_permissions',)

    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal info', {'fields': ('nome', 'tipo')}),
        ('Permissions', {'fields': ('ativo', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'criado_em', 'atualizado_em')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'password1', 'password2', 'nome', 'tipo', 'ativo', 'is_staff'),
        }),
    )

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ('id', 'titulo', 'criado_por', 'atribuido_para', 'status', 'prioridade', 'categoria', 'criado_em')
    list_filter = ('status', 'prioridade', 'categoria')
    search_fields = ('titulo', 'descricao', 'criado_por__email', 'atribuido_para__email')
    date_hierarchy = 'criado_em'
    readonly_fields = ('criado_em', 'atualizado_em')

@admin.register(Interacao)
class InteracaoAdmin(admin.ModelAdmin):
    list_display = ('id', 'ticket', 'usuario', 'mensagem', 'criado_em')
    search_fields = ('mensagem', 'ticket__titulo', 'usuario__email')
    date_hierarchy = 'criado_em'
    readonly_fields = ('criado_em',)

@admin.register(Anexo)
class AnexoAdmin(admin.ModelAdmin):
    list_display = ('id', 'ticket', 'nome_arquivo', 'criado_em')
    search_fields = ('nome_arquivo', 'ticket__titulo')
    date_hierarchy = 'criado_em'
    readonly_fields = ('criado_em',)

@admin.register(Notificacao)
class NotificacaoAdmin(admin.ModelAdmin):
    list_display = ('id', 'usuario', 'ticket', 'mensagem', 'lida', 'criada_em')
    list_filter = ('lida',)
    search_fields = ('mensagem', 'usuario__email', 'ticket__titulo')
    date_hierarchy = 'criada_em'
    readonly_fields = ('criada_em',)

@admin.register(SLA)
class SLAAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'tempo_resposta', 'tempo_solucao')
    search_fields = ('nome', 'descricao')

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'descricao', 'sla')
    search_fields = ('nome', 'descricao')

@admin.register(Avaliacao)
class AvaliacaoAdmin(admin.ModelAdmin):
    list_display = ('id', 'ticket', 'usuario', 'nota', 'comentario', 'criado_em')
    list_filter = ('nota',)
    search_fields = ('comentario', 'ticket__titulo', 'usuario__email')
    date_hierarchy = 'criado_em'
    readonly_fields = ('criado_em',)

@admin.register(Artigo)
class ArtigoAdmin(admin.ModelAdmin):
    list_display = ('id', 'titulo', 'categoria', 'criado_por', 'ativo', 'criado_em')
    list_filter = ('categoria', 'ativo')
    search_fields = ('titulo', 'conteudo', 'criado_por__email')
    date_hierarchy = 'criado_em'
    readonly_fields = ('criado_em', 'atualizado_em')
