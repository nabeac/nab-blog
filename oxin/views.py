from django.shortcuts import render
from django.http import HttpResponse

from .models import Theme
from blog.models import Article
# Create your views here.

def home(request):
    blogs = Article.objects.published().order_by('-publish')[:4]

    theme = Theme.objects.first()
    if theme is not None:
        layout_config = theme.block
        # دریافت لیست بلوک‌ها
        blocks = layout_config.get('blocks')
        # مرتب‌سازی بر اساس order
        blocks_sorted = sorted(blocks, key=lambda x: x.get('order', 1))
    else: 
        return HttpResponse("Your configuration is wrong! you don't set config.")
    
    context = {
        'blogs': blogs,
        'blocks': blocks_sorted,  # ارسال بلوک‌ها به تمپلیت
    }
    
    return render(request, 'oxin/home.html', context)