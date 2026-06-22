from django import template
from django.db.models import Count
from..models import Post
from taggit.models import Tag


register = template.Library()

#定义转换为字符串的过滤器
@register.filter(name="to_str")
def to_str(value):
    return str(value)


# 高亮选择搜索结果关键字
@register.filter(name="highlight")
def highlight(text, search):
    if search:
        text = text.replace(search, f'<span class="bg-red-500 text-white">{search}</span>')


    return text




# 定义并注册“包含标签”（所有日志标签）
@register.inclusion_tag('core/tags.html')
def display_tags():
    tags = Tag.objects.all()
    return {"tags": tags}


# 定义并注册“包含标签”（热门文章-评论最多的文章前 5 条）
@register.inclusion_tag('core/popular-posts.html')
def display_most_commented_posts(count=5):
    items = Post.published.annotate(total_comments=Count('comments')).order_by('-total_comments')[:count]
    return {"popular_posts": items}




