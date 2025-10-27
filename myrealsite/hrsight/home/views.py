# # home/views.py
# from django.shortcuts import render
# from product.models import Article
# #
# from articles.models import Article, Category
#
#
# def home_view(request):
#     featured_articles = Article.objects.filter(is_featured=True)[:3]
#     popular_articles = Article.objects.order_by('-view_count')[:3]
#     categories = Category.objects.all().values_list('id', 'title')
#     return render(request, 'home/index.html', {
#         'categories': categories,
#         'featured_articles': featured_articles,
#         'popular_articles': popular_articles,
#     })

#
# def search_view(request):
#     query = request.GET.get('q', '')
#     results = []
#
#     if query:
#         results = Article.objects.filter(title__icontains=query)[:10]
#
#     return render(request, 'search_results.html', {
#         'query': query,
#         'results': results
#     })

from django.shortcuts import render
from django.shortcuts import render
from articles.models import Article
def home_view(request):
    return render(request, 'home/index.html')




def home(request):
    latest_articles = Article.objects.all().order_by('-publish_date')[:3]
    return render(request, 'home/index.html', {
        'latest_articles': latest_articles
    })