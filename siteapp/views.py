from django.shortcuts import render, redirect

# ================================
#   PÁGINAS PÚBLICAS DO SITE
# ================================

def home(request):
    return render(request, 'core/home.html')

def sobre(request):
    return render(request, 'core/sobre.html')

def contato(request):
    return render(request, 'core/contato.html')

def faq(request):
    return render(request, 'core/faq.html')

def termos(request):
    return render(request, 'core/termos.html')


# ================================
#   PAINEL INTERNO (ÁREA LOGADA)
# ================================

def painel_home(request):
    return render(request, 'core/painel_home.html')

def painel_limpa_nome(request):
    return render(request, 'core/painel_limpa_nome.html')

def painel_manual(request):
    return render(request, 'core/painel_manual.html')

def painel_cadastros(request):
    return render(request, 'core/painel_cadastros.html')

def painel_documentos(request):
    return render(request, 'core/painel_documentos.html')

def painel_contrato(request):
    return render(request, 'core/painel_contrato.html')

def painel_juridico(request):
    return render(request, 'core/painel_juridico.html')

def painel_financeiro(request):
    return render(request, 'core/painel_financeiro.html')

def painel_perfil(request):
    return render(request, 'core/painel_perfil.html')

def painel_logout(request):
    # Placeholder — integração futura com logout real
    return redirect('home')
