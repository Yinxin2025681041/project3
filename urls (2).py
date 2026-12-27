from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),   # 登录/登出视图
    path('', include('blog.urls')),                            # 博客应用
]
