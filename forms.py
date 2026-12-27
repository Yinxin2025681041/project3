from django import forms
from .models import BlogPost


class BlogPostForm(forms.ModelForm):
    """
    新增与编辑复用的同一个 ModelForm。
    新增视图自行指定 owner，编辑视图只更新 title / text。
    """

    class Meta:
        model = BlogPost
        fields = ['title', 'text']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '请输入文章标题',
            }),
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 12,
                'placeholder': '支持纯文本，换行会被自动保留',
            }),
        }
        labels = {'title': '标题', 'text': '正文'}

    def clean_title(self):
        title = self.cleaned_data['title'].strip()
        if not title:
            raise forms.ValidationError('标题不能为空')
        return title
