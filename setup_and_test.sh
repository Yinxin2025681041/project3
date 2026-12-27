#!/usr/bin/env bash
# 一键初始化 + 四组权限验收（对应 PPT 第 4 页验收表）
set -e
cd "$(dirname "$0")"

echo "==> 1. 迁移建库"
python manage.py makemigrations blog
python manage.py migrate

echo "==> 2. 创建演示数据（mina / kai + 两篇种子文章）"
python manage.py shell <<'EOF'
from django.contrib.auth.models import User
from blog.models import BlogPost

for u, p in [("mina","mina1234"), ("kai","kai1234")]:
    if not User.objects.filter(username=u).exists():
        User.objects.create_user(username=u, password=p, email=f"{u}@example.com")

mina = User.objects.get(username="mina")
if BlogPost.objects.count() == 0:
    BlogPost.objects.create(title="Why my iris chart needed labels",
        text=("今天用 matplotlib 画鸢尾花散点图，忘了加坐标轴标签和图例，"
              "老师一眼就看出了问题。\n\n教训：图是给别人看的，不是给自己看的。"),
        owner=mina)
    BlogPost.objects.create(title="第一个 Django 项目踩坑记录",
        text="记录 makemigrations / migrate 的顺序，以及忘记注册 app 导致的报错。",
        owner=mina)
print("当前文章数：", BlogPost.objects.count())
EOF

echo "==> 3. 运行权限验收测试"
python manage.py test blog.tests -v 2

echo "==> 4. 启动：python manage.py runserver"
