from django.db import models
class Article(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    section = models.CharField(max_length=50, choices=[('tech','Tech'),('city','City'),('education','Education')])
    pub_date = models.DateTimeField(auto_now_add=True)
class Comment(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='comments')
    text = models.TextField()
    created = models.DateTimeField(auto_now_add=True)