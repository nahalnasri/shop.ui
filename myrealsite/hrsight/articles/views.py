from django.shortcuts import render, get_object_or_404
from .models import Article, Category

#
# def article_list(request):
#     sort = request.GET.get('sort', 'newest')
#
#     if sort == 'popular':
#         articles = Article.objects.order_by('-view_count')
#     elif sort == 'oldest':
#         articles = Article.objects.order_by('publish_date')
#     else:
#         articles = Article.objects.order_by('-publish_date')
#
#     return render(request, 'articles/list.html', {
#         'articles': articles,
#         'sort': sort
#     })
#
#
# def article_detail(request, id):  # تغییر از slug به id
#     article = get_object_or_404(Article, id=id)
#
#     # افزایش تعداد بازدیدها - نسخه ساده
#     article.view_count += 1
#     article.save()
#
#     return render(request, 'articles/detail.html', {
#         'article': article
#     })


# def article_category(request, category_id):  # تغییر به category_id
#     category = get_object_or_404(Category, id=category_id)
#     articles = Article.objects.filter(category=category)
#
#     return render(request, 'articles/category.html', {
#         'articles': articles,
#         'category': category
#     })
#
#
# from django.shortcuts import render, get_object_or_404
# from .models import Category, Article
#
#
# def category_view(request, category_id):
#     """
#     نمایش مقالات یک دسته‌بندی خاص
#     """
#     category = get_object_or_404(Category, id=category_id)
#     articles = Article.objects.filter(category=category)
#
#     return render(request, 'articles/category.html', {
#         'category': category,
#         'articles': articles,
#     })

from django.shortcuts import render
from .models import Article, Category

def article_list(request):
    articles = Article.objects.all().order_by('-publish_date')
    categories = Category.objects.all()
    return render(request, 'articles/article_list.html', {
        'articles': articles,
        'categories': categories
    })

def article_detail(request, pk):
    article = Article.objects.get(pk=pk)
    return render(request, 'articles/article_detail.html', {
        'article': article
    })