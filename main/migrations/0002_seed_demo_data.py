from django.db import migrations


SECTIONS = ['tech', 'city', 'education']


def seed_demo_data(apps, schema_editor):
    Article = apps.get_model('main', 'Article')
    Comment = apps.get_model('main', 'Comment')

    if Article.objects.exists():
        return

    articles = [
        Article(
            title=f'Новость {i + 1}',
            content='Текст новости...',
            section=SECTIONS[i % len(SECTIONS)],
        )
        for i in range(30)
    ]
    articles = Article.objects.bulk_create(articles)

    comments = [
        Comment(article=article, text=f'Комментарий {j + 1}')
        for article in articles
        for j in range(3)
    ]
    Comment.objects.bulk_create(comments)


def remove_demo_data(apps, schema_editor):
    Article = apps.get_model('main', 'Article')
    Article.objects.filter(title__startswith='Новость ').delete()


class Migration(migrations.Migration):

    dependencies = [
        ('main', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_demo_data, remove_demo_data),
    ]
