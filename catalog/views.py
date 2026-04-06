from django.shortcuts import render, get_object_or_404, redirect
from .models import Product
from .forms import CommentForm

def product_list(request):
    products = Product.objects.all()
    return render(request, 'catalog/product_list.html', {'products': products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.product = product
            comment.save()
            return redirect('catalog:product_detail', pk=product.pk)
    else:
        form = CommentForm()
        
    return render(request, 'catalog/product_detail.html', {'product': product, 'form': form})
