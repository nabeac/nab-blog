from django.shortcuts import get_object_or_404, render

from .models import Theme
from blog.models import Article
# Create your views here.

def home(request):
    blogs = Article.objects.published().order_by('-publish')[:3]

    theme = get_object_or_404(Theme)
    layout_config = theme.block
    # دریافت لیست بلوک‌ها
    blocks = layout_config.get('blocks')
    # مرتب‌سازی بر اساس order
    blocks_sorted = sorted(blocks, key=lambda x: x.get('order', 1))
    
    context = {
        'blogs': blogs,
        'blocks': blocks_sorted,  # ارسال بلوک‌ها به تمپلیت
    }
    
    return render(request, 'oxin/index.html', context)