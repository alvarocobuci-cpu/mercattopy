from django.shortcuts import render, get_object_or_404
from .models import Categoria, Produto

def lista_categorias(request):
    categorias = Categoria.objects.filter(ativa=True)
    return render(request, 'catalog/categorias.html', {
        'categorias': categorias
    })


def lista_produtos(request):
    produtos = Produto.objects.select_related('categoria').filter(ativo=True)
    return render(request, 'catalog/produtos.html', {
        'produtos': produtos
    })


def detalhe_produto(request, id):
    produto = get_object_or_404(Produto, id=id, ativo=True)
    return render(request, 'catalog/detalhe_produto.html', {
        'produto': produto
    })