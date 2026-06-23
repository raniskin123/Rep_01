from django.db.models import Count
from django.shortcuts import render

from .models import Article


SECTIONS = ['tech', 'city', 'education']


def feed(request):
    q = request.GET.get('q', '').strip()
    section = request.GET.get('section', '').strip()

    articles = Article.objects.all()

    if q:
        articles = articles.filter(title__icontains=q)

    if section:
        articles = articles.filter(section=section)

    articles = articles.annotate(
        comment_count=Count('comments')
    ).order_by('-pub_date')

    context = {
        'articles': articles,
        'sections': SECTIONS,
        'q': q,
        'section': section,
    }
    return render(request, 'newsboard/feed.html', context)
