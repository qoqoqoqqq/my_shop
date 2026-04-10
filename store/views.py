from django.shortcuts import render, get_object_or_404
from .models import Product, Category, News

def home(request):
    """Главная страница"""
    products = Product.objects.all()[:4]
    categories = Category.objects.all()
    news = News.objects.all()[:3]
    return render(request, 'store/home.html', {
        'products': products,
        'categories': categories,
        'news': news
    })

def catalog(request, category_slug=None):
    """Каталог товаров с фильтрацией по категориям и сортировкой"""
    category = None
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = Product.objects.filter(category=category)
    else:
        products = Product.objects.all()
    
    # Сортировка
    sort_by = request.GET.get('sort', '-created_at')
    
    allowed_sorts = {
        'name': 'name',
        '-name': '-name',
        'price': 'price',
        '-price': '-price',
        'new': '-created_at',
        'old': 'created_at',
    }
    
    if sort_by not in allowed_sorts:
        sort_by = '-created_at'
    else:
        sort_by = allowed_sorts[sort_by]
    
    products = products.order_by(sort_by)
    
    # Получаем все категории для фильтра
    categories = Category.objects.all()
    
    # Подсчитываем количество товаров в каждой категории
    categories_with_counts = []
    for cat in categories:
        count = Product.objects.filter(category=cat).count()
        categories_with_counts.append({
            'id': cat.id,
            'name': cat.name,
            'slug': cat.slug,
            'count': count
        })
    
    return render(request, 'store/catalog.html', {
        'products': products,
        'categories': categories_with_counts,
        'current_category': category,
        'current_sort': request.GET.get('sort', 'new')
    })

def product_detail(request, product_id):
    """Детальная страница товара"""
    product = get_object_or_404(Product, id=product_id)
    # Рекомендуемые товары из той же категории
    related_products = Product.objects.filter(category=product.category).exclude(id=product.id)[:4]
    
    return render(request, 'store/product_detail.html', {
        'product': product,
        'related_products': related_products,
        'categories': Category.objects.all()
    })

def about(request):
    """Страница О компании"""
    return render(request, 'store/about.html', {
        'categories': Category.objects.all()
    })

def news_list(request):
    """Список всех новостей"""
    all_news = News.objects.all()
    return render(request, 'store/news_list.html', {
        'news': all_news,
        'categories': Category.objects.all()
    })

def news_detail(request, news_id):
    """Детальная страница новости"""
    news_item = get_object_or_404(News, id=news_id)
    return render(request, 'store/news_detail.html', {
        'news': news_item,
        'categories': Category.objects.all()
    })