from django.views.generic import ListView, DetailView
from account.models import User
from account.mixins import AuthorAccessMixin
from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import Article, Category
from django.http import HttpResponse, HttpRequest

# Create your views here.

class ArticleList(ListView):
    queryset =  Article.objects.published()
    paginate_by = 6
    template_name = "newblog/list.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] = Category.objects.filter(status=True)
        context["best"] = Article.objects.filter(best="b").first()
        context["best1"] = Article.objects.filter(best="b1").first()
        context["best2"] = Article.objects.filter(best="b2").first()
        context["best3"] = Article.objects.filter(best="b3").first()
        context["best4"] = Article.objects.filter(best="b4").first()
        return context

class ArticleDetail(DetailView):
    template_name = "newblog/detail.html"
    def get_object(self):
        slug = self.kwargs.get('slug')
        article = get_object_or_404(Article.objects.published(), slug=slug)

        ip_address = self.request.user.ip_address
        if ip_address not in article.hits.all():
            article.hits.add(ip_address)

    
        return article

class ArticlePreview(AuthorAccessMixin, DetailView):
    def get_object(self):
        pk = self.kwargs.get('pk')
        return get_object_or_404(Article, pk=pk)
    
class CategoryList(ListView):
    paginate_by = 6
    template_name = "newblog/category.html"
    def get_queryset(self):
        global category
        slug = self.kwargs.get('slug')
        category = get_object_or_404(Category.objects.active(), slug=slug)
        return category.articles.published()
    def get(self, request, *args, **kwargs):
        print("CATEGORY VIEW RUNNING")
        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["category"] = category
        return context
    

class AuthorList(ListView):
    paginate_by = 6
    template_name = "newblog/author.html"
    def get_queryset(self):
        global author
        username = self.kwargs.get('username')
        author = get_object_or_404(User, username=username)
        return author.articles.published()
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["author"] = author
        return context
    

class SearchList(ListView):
    paginate_by = 6
    template_name = "newblog/search_list.html"
    
    def get_queryset(self):
        search = self.request.GET.get('q')
        return Article.objects.filter(Q(description__icontains=search) | Q(title__icontains=search))
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["search"] = self.request.GET.get('q')
        return context
    


from django.contrib import messages
from .forms import ContactForm

def contact(request):
    form = ContactForm()

    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "پیام شما با موفقیت ارسال شد.")
            return redirect("blog:contact")

        messages.error(request, "لطفاً فرم را صحیح تکمیل کنید.")

    return render(request, "newblog/contact.html", {"form": form})
