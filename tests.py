from django.test import TestCase, Client
from django.contrib.auth.models import User
from .models import BlogPost


class BlogPermissionTests(TestCase):
    """对应作业 PPT 第 4 页的四组验收用例"""

    @classmethod
    def setUpTestData(cls):
        cls.mina = User.objects.create_user(username='mina', password='m12345')
        cls.kai = User.objects.create_user(username='kai', password='k12345')
        cls.post = BlogPost.objects.create(title='原标题', text='原正文', owner=cls.mina)

    def test_guest_can_read(self):
        """游客可访问首页与文章详情"""
        c = Client()
        self.assertEqual(c.get('/').status_code, 200)
        self.assertEqual(c.get(f'/posts/{self.post.id}/').status_code, 200)

    def test_guest_cannot_write(self):
        """游客访问新增/编辑 → 跳转登录"""
        c = Client()
        r = c.get('/posts/new/')
        self.assertEqual(r.status_code, 302)
        self.assertIn('/accounts/login/', r['Location'])

    def test_owner_edit_updates_same_record(self):
        """作者编辑：更新同一条记录，文章数不变"""
        c = Client()
        c.login(username='mina', password='m12345')
        r = c.post(f'/posts/{self.post.id}/edit/', {'title': '新标题', 'text': '新正文'})
        self.assertEqual(r.status_code, 302)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, '新标题')
        self.assertEqual(BlogPost.objects.count(), 1)

    def test_other_user_denied(self):
        """非作者编辑 → 403，内容不被修改"""
        c = Client()
        c.login(username='kai', password='k12345')
        r = c.post(f'/posts/{self.post.id}/edit/', {'title': '恶意', 'text': '恶意'})
        self.assertEqual(r.status_code, 403)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, '原标题')

    def test_new_post_binds_owner(self):
        """新增文章自动绑定当前用户为 owner"""
        c = Client()
        c.login(username='kai', password='k12345')
        c.post('/posts/new/', {'title': 'kai 的文章', 'text': 'hi'})
        p = BlogPost.objects.get(title='kai 的文章')
        self.assertEqual(p.owner.username, 'kai')
