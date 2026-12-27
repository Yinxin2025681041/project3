# Mina Lin 的个人博客（Django）

Python 程序设计课程项目 3：任何人可读、登录可写、仅作者可改的个人博客。

## 环境
- Python 3.10+
- Django 4.2 LTS

## 快速开始
```bash
pip install -r requirements.txt
python manage.py makemigrations blog
python manage.py migrate
python manage.py createsuperuser     # 或在 setup_and_test.sh 中自动创建
python manage.py runserver
```

演示账号（由 setup_and_test.sh 创建）：
| 用户名 | 密码 | 说明 |
|---|---|---|
| mina | mina1234 | 种子文章作者，可编辑自己的文章 |
| kai  | kai1234 | 普通用户，编辑 mina 的文章会收到 403 |

## 一键初始化 + 验收
```bash
bash setup_and_test.sh
```

## 目录结构
```
blog_project/
├── manage.py
├── requirements.txt
├── setup_and_test.sh
├── blog_project/        # 项目配置
│   ├── settings.py
│   └── urls.py
├── blog/                # 博客应用
│   ├── models.py        # BlogPost 模型
│   ├── forms.py         # 新增/编辑复用的 ModelForm
│   ├── views.py         # index / detail / new / edit（含 owner 校验）
│   ├── admin.py
│   ├── tests.py         # 四组权限验收用例
│   └── templates/blog/
└── templates/           # 403.html、registration/login.html
```

## 核心安全设计
编辑视图在**处理表单之前**先判断 `post.owner == request.user`，
不等即抛 `PermissionDenied`（403），杜绝通过直接构造 URL 越权修改。
