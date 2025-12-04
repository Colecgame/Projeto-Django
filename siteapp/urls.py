from django.urls import path
from . import views

urlpatterns = [
    # rotas públicas já existentes (se tiver)
    path('', views.home, name='home'),  # se você tiver home pública aqui
    path('sobre/', views.sobre, name='sobre'),
    path('contato/', views.contato, name='contato'),
    path('faq/', views.faq, name='faq'),
    path('termos/', views.termos, name='termos'),

    # painel
    path('painel/', views.painel_home, name='painel_home'),
    path('painel/limpa-nome/', views.painel_limpa_nome, name='painel_limpa_nome'),
    path('painel/manual/', views.painel_manual, name='painel_manual'),
    path('painel/cadastros/', views.painel_cadastros, name='painel_cadastros'),
    path('painel/documentos/', views.painel_documentos, name='painel_documentos'),
    path('painel/contrato/', views.painel_contrato, name='painel_contrato'),
    path('painel/juridico/', views.painel_juridico, name='painel_juridico'),
    path('painel/financeiro/', views.painel_financeiro, name='painel_financeiro'),
    path('painel/perfil/', views.painel_perfil, name='painel_perfil'),
    path('painel/logout/', views.painel_logout, name='painel_logout'),
]
