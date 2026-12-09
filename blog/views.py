from django.shortcuts import render, get_object_or_404, redirect

from blog.models import Post, Category
from django.db.models import Q
from django.contrib.auth import login
from django.contrib import messages
from .forms import RegisterForm

# Create your views here.

def index(request):
    """博客首页：展示文章列表，支持分类筛选 + 关键词搜索"""
    posts = Post.objects.all().order_by('-created_at')

    # 1. 获取查询参数
    category_slug = request.GET.get('category', '')
    keyword = request.GET.get('q', '')

    # 2. 按分类筛选
    if category_slug:
        # category__slug：通过外键访问分类表的 slug 字段（双下划线）
        posts = posts.filter(category__slug=category_slug)

    # 3. 按关键词搜索（标题或摘要）
    if keyword:
        # Q(title__icontains=...) | Q(summary__icontains=...)：OR 组合
        # icontains：大小写不敏感的包含查询
        posts = posts.filter(
            Q(title__icontains=keyword) | Q(summary__icontains=keyword)
        )

    # 4. 获取所有分类（用于渲染筛选导航）
    categories = Category.objects.all()

    context = {
        'posts': posts,
        'categories': categories,
        'category_slug': category_slug,   # 传给模板，用于高亮当前选中
        'keyword': keyword,               # 回显搜索关键词
        'title': 'RUNOOB 博客 - 首页',
    }
    return render(request, 'blog/index.html', context)

def post_detail(request, pk):
    """文章详情页"""
    # get_object_or_404：查询单条记录
    # 找到就返回对象，找不到自动返回404页面（不写try/except）
    post = get_object_or_404(Post, pk=pk)

    context = {
        'post': post,
        'title':f'{post.title} - RUNOOB 博客'
    }
    return render(request,'blog/post_detail.html',context)

def register(request):
    """用户注册视图"""
    # 如果用户已登录，直接跳转首页
    if request.user.is_authenticated:
        return redirect('index')

    if request.method == 'POST':
        # 用户提交了注册表单
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()      # 保存用户到数据库
            login(request, user)    # 注册后自动登录
            messages.success(request, f'注册成功，欢迎你，{user.username}')
            return redirect('index')
    else:
        # GET请求：显示空白注册表单
        form = RegisterForm()
    return render(request,'blog/register.html',{
        'form': form,
        'title':'注册 - RUNOOB 博客'
        })


