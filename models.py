from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class BlogPost(models.Model):
    """博客文章：每篇文章都隶属于一个作者（owner）"""

    title = models.CharField(max_length=200, verbose_name='标题')
    text = models.TextField(verbose_name='正文')
    date_added = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='作者',
    )

    class Meta:
        ordering = ['-date_added']          # 按时间倒序，最新文章在前
        verbose_name = '博客文章'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('post_detail', args=[self.id])
