from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.contrib import messages

from .models import BlogPost
from .forms import BlogPostForm


# ------------------------------------------------------------------
# 公开页面：任何人（含未登录游客）都可以访问
# ------------------------------------------------------------------
def index(request):
    """首页：自我介绍 + 全部文章列表（按时间倒序）"""
    posts = BlogPost.objects.select_related('owner').all()
    context = {
        'posts': posts,
        'total': posts.count(),
        'author_name': 'Mina Lin',
        'author_intro': '人工智能学院 · Python 程序设计课程个人博客。'
                        '这里记录我学习 Python、Django 与数据可视化过程中的笔记、'
                        '踩坑与心得。',
    }
    return render(request, 'blog/index.html', context)


def post_detail(request, post_id):
    """文章详情：公开可读，无需登录"""
    post = get_object_or_404(BlogPost, id=post_id)
    return render(request, 'blog/post_detail.html', {'post': post})


# ------------------------------------------------------------------
# 受保护页面：必须登录
# ------------------------------------------------------------------
@login_required
def post_new(request):
    """
    新增文章：
    - GET  呈现空表单
    - POST 校验通过则创建一条新记录，并把 owner 设为当前登录用户
    """
    if request.method == 'POST':
        form = BlogPostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)   # 先不入库
            post.owner = request.user        # 关键：绑定当前用户
            post.save()
            messages.success(request, '文章发布成功！')
            return redirect(post)
        messages.error(request, '表单校验失败，请检查输入。')
    else:
        form = BlogPostForm()

    return render(request, 'blog/post_edit.html',
                  {'form': form, 'is_edit': False})


@login_required
def post_edit(request, post_id):
    """
    编辑文章：
    - 处理表单之前先校验 post.owner == request.user，否则拒绝（403）
    - GET  加载已有 title / text 到表单
    - POST 更新同一条记录，绝不新建
    """
    post = get_object_or_404(BlogPost, id=post_id)

    # ---- 权限校验：必须放在处理表单之前 ----
    if post.owner != request.user:
        raise PermissionDenied('你不是这篇文章的作者，无权修改。')

    if request.method == 'POST':
        form = BlogPostForm(request.POST, instance=post)   # instance= 保证是更新
        if form.is_valid():
            post = form.save()                             # 更新同一条记录
            messages.success(request, '文章已更新。')
            return redirect(post)
        messages.error(request, '表单校验失败，请检查输入。')
    else:
        form = BlogPostForm(instance=post)

    return render(request, 'blog/post_edit.html',
                  {'form': form, 'is_edit': True, 'post': post})
