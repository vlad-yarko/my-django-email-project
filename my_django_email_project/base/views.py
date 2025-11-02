*# cart/views.py*
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.decorators.http import require_POST
from shop.models import Product
from .cart import get_cart

def cart_detail(request):
    """Перегляд кошика"""
    cart = get_cart(request)
    
    return render(request, 'cart/detail.html', {
        'cart': cart
    })

@require_POST
def cart_add(request, product_id):
    """Додати товар в кошик"""
    cart = get_cart(request)
    product = get_object_or_404(Product, id=product_id)
    
    *# Перевірити наявність на складі*
    if not product.is_in_stock:
        messages.error(request, f'Товар "{product.name}" немає в наявності')
        return redirect('shop:product_detail', slug=product.slug)
    
    quantity = int(request.POST.get('quantity', 1))
    
    *# Перевірити, чи достатньо товару*
    if quantity > product.stock:
        messages.error(
            request, 
            f'Доступно тільки {product.stock} од. товару "{product.name}"'
        )
        return redirect('shop:product_detail', slug=product.slug)
    
    cart.add(product=product, quantity=quantity)
    messages.success(request, f'Товар "{product.name}" додано до кошика')
    
    return redirect('cart:cart_detail')

@require_POST
def cart_remove(request, product_id):
    """Видалити товар з кошика"""
    cart = get_cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    
    messages.success(request, f'Товар "{product.name}" видалено з кошика')
    return redirect('cart:cart_detail')

@require_POST
def cart_update(request, product_id):
    """Оновити кількість товару в кошику"""
    cart = get_cart(request)
    product = get_object_or_404(Product, id=product_id)
    quantity = int(request.POST.get('quantity', 1))
    
    if quantity > 0:
        cart.add(product=product, quantity=quantity, update_quantity=True)
        messages.success(request, 'Кошик оновлено')
    else:
        cart.remove(product)
        messages.success(request, 'Товар видалено з кошика')
    
    return redirect('cart:cart_detail')
