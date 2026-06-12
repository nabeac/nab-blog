from django.db import models
from account.models import User
from django.urls import reverse
from django.utils.html import format_html
from django.utils import timezone
from extensions.utils import jalali_converter
from ckeditor_uploader.fields import RichTextUploadingField
from django.contrib.contenttypes.fields import GenericRelation
from comment.models import Comment


class CategoryManager(models.Manager):
    def active(self):
        return self.filter(status=True)

# my Managers
class ArticleManager(models.Manager):
    def published(self):
        return self.filter(status="p")

# Create your models here.
class Setting(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان تنظیم")
    slug = models.SlugField(max_length=100, unique=True, verbose_name="آدرس تنظیم")

    class Meta:
        verbose_name = "تنظیم"
        verbose_name_plural = "تنظیمات"

    def __str__(self):
        return self.title
    
class IPAddress(models.Model):
    ip_address = models.GenericIPAddressField(verbose_name="آدرس آی پی")

    def __str__(self):
        return self.ip_address

class Category(models.Model):
    parent = models.ForeignKey('self', default=None, null=True, blank=True, on_delete=models.SET_NULL, verbose_name="زیر دسته بندی" , related_name="children")
    title = models.CharField(max_length=200, verbose_name="عنوان دسته بندی")
    slug = models.SlugField(max_length=100, unique=True, verbose_name="آدرس دسته بندی")
    status = models.BooleanField(default=True ,verbose_name="آیا نمایش داده شود؟")
    position = models.IntegerField(verbose_name="پوزیشن")
    image = models.ImageField(
        upload_to="category/",
        blank=True,
        null=True,
        verbose_name="عکس دسته بندی"
    )
    class Meta:
        verbose_name = "دسته بندی"
        verbose_name_plural = "دسته بندی ها"
        ordering = ["parent__id","position"]

    def __str__(self):
        return self.title
    
    objects = CategoryManager()
    

class Article(models.Model):
    STATUS_CHOICES = (
        ("d", "پیش نویس"), # draft
        ("p", "منتشر شده"), # publish
        ("i", "در حال بررسی"), # investigation
        ("b", "برگشت داده شده"), # back
    )
    author = models.ForeignKey(User, null=True, on_delete=models.SET_NULL, related_name='articles', verbose_name='نویسنده')
    title = models.CharField(max_length=200, verbose_name="عنوان مقاله")
    slug = models.SlugField(max_length=100, unique=True, verbose_name="آدرس مقاله")
    category = models.ManyToManyField(Category, verbose_name="دسته بندی", related_name="articles")
    description = RichTextUploadingField(verbose_name="محتوا")
    thumbnail = models.ImageField(upload_to= "images", verbose_name="تصویر مقاله")
    publish = models.DateTimeField(default=timezone.now, verbose_name="زمان انتشار")
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    is_special = models.BooleanField(default=False ,verbose_name="ویژه")
    status = models.CharField(max_length=1, choices=STATUS_CHOICES, verbose_name="وضعیت")
    comments = GenericRelation(Comment)
    hits = models.ManyToManyField(IPAddress, through='ArticleHit', blank=True, related_name="hits", verbose_name="بازدیدها")

    BEST_CHOICES = (
        ("n", "هیچ کدام"),
        ("b", "بهترین"),
        ("b1", "بهترین یک"),
        ("b2", "بهترین دو"),
        ("b3", "بهترین سه"),
        ("b4", "بهترین چهار"),
    )

    best = models.CharField(
        max_length=2,
        null=True,
        blank=True,
        choices=BEST_CHOICES,
        default="n",
        verbose_name="موقعیت در صفحه اصلی"
    )

    class Meta:
        verbose_name = "مقاله"
        verbose_name_plural = "مقالات"
        ordering = ["-publish"]

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('account:home')
    
    def jpublish(self):
        return jalali_converter(self.publish)
    jpublish.short_description = "زمان انتشار"

    def category_published(self):
        return self.category.filter(status=True)
    
    def category_to_str(self):
        return " , ".join([category.title for category in self.category.active()])
    category_to_str.short_description = "دسته بندی"
    
    def thumbnail_tag(self):
        return format_html(f"<img width=100 height=75 style='border-radius:5px;' src='{self.thumbnail.url}'>")
    
    objects = ArticleManager()

class ArticleHit(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE)
    ip_address = models.ForeignKey(IPAddress, on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True)







class ContactMessage(models.Model):
    name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField()
    message = models.TextField()
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created']

    def __str__(self):
        return f"{self.name} - {self.email}"




# file: blog/models.py یا settings/models.py
from django.db import models

class SiteSetting(models.Model):
    site_name = models.CharField(max_length=150, verbose_name="نام سایت", blank=True, null=True)

    # شبکه‌های اجتماعی
    instagram = models.URLField(blank=True, null=True, verbose_name="آدرس اینستاگرام")
    twitter = models.URLField(blank=True, null=True, verbose_name="آدرس توییتر")
    linkedin = models.URLField(blank=True, null=True, verbose_name="آدرس لینکدین")
    youtube = models.URLField(blank=True, null=True, verbose_name="آدرس یوتیوب")
    email = models.EmailField(blank=True, null=True, verbose_name="آدرس ایمل")

    # لوگوهای هدر (دو نسخه برای حالت دارک و لایت)
    logo_light_header = models.ImageField(
        upload_to="site/",
        default="site/default_light.png",
        verbose_name="لوگوی حالت روشن هدر"
    )
    logo_dark_header = models.ImageField(
        upload_to="site/",
        default="site/default_dark.png",
        verbose_name="لوگوی حالت تاریک هدر"
    )

    # بنرهای تبلیغی
    banner_1 = models.ImageField(
        upload_to="site/",
        default="site/add-01.png",
        verbose_name="بنر تبلیغی ۱"
    )
    banner_1_link = models.URLField(blank=True, null=True, verbose_name=" لینک بنر 1")

    banner_2 = models.ImageField(
        upload_to="site/",
        default="site/banner-01.png",
        verbose_name="بنر تبلیغی ۲"
    )
    banner_2_link = models.URLField(blank=True, null=True, verbose_name=" لینک بنر 2")

    # لوگوهای فوتر (دارک و لایت)
    logo_light_footer = models.ImageField(
        upload_to="site/",
        default="site/default_light_footer.png",
        verbose_name="لوگوی روشن فوتر"
    )
    logo_dark_footer = models.ImageField(
        upload_to="site/",
        default="site/default_dark_footer.png",
        verbose_name="لوگوی تاریک فوتر"
    )

    # متن فوتر
    footer_text = models.TextField(blank=True, null=True, verbose_name="متن فوتر")

    # متن فوتر
    contact_text = RichTextUploadingField(blank=True, null=True, verbose_name="متن فوتر") 

    # دامنه (اختیاری)
    domain = models.CharField(max_length=200, blank=True, null=True, verbose_name="دامنه سایت")

    class Meta:
        verbose_name = "تنظیمات ظاهری سایت"
        verbose_name_plural = "تنظیمات ظاهری سایت"

    def __str__(self):
        return self.site_name or "تنظیمات سایت"
