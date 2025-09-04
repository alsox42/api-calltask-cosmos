from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views.auth import UserViewSet
from .views.tickets import (
    TicketViewSet, InteracaoViewSet,
    AnexoViewSet, NotificacaoViewSet
)
from .views.categorias import CategoriaViewSet, SLAViewSet
from .views.avaliacoes import AvaliacaoViewSet, ArtigoViewSet

router = DefaultRouter()

# Autenticação e Usuários
router.register(r'users', UserViewSet, basename='user')

# Tickets e Interações
router.register(r'tickets', TicketViewSet, basename='ticket')
router.register(r'interacoes', InteracaoViewSet, basename='interacao')
router.register(r'anexos', AnexoViewSet, basename='anexo')
router.register(r'notificacoes', NotificacaoViewSet, basename='notificacao')

# Categorias e SLAs
router.register(r'slas', SLAViewSet, basename='sla')
router.register(r'categorias', CategoriaViewSet, basename='categoria')

# Avaliações e Artigos
router.register(r'avaliacoes', AvaliacaoViewSet, basename='avaliacao')
router.register(r'artigos', ArtigoViewSet, basename='artigo')

urlpatterns = [
    path('', include(router.urls)),
] 