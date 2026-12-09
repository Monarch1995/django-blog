from django.contrib import admin
from .models import Category,Post
# Register your models here.

# 注册分类模型，最简单的注册方式
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    # 列表页显示的列
    list_display = ['name','slug']

# 注册文章模型：带自定义配置
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    # 列表页显示的列
    list_display = ['title', 'category', 'created_at', 'updated_at']

    # 右侧过滤栏
    list_filter = ['category','created_at']

    # 顶部搜索框：按分类和时间过滤
    search_fields = ['title','summary']

    # 发布时间的层级导航（年->月->日）
    date_hierarchy = 'created_at'

    # 每页显示20条记录
    list_per_page = 20
