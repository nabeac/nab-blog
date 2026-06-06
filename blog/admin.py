from django.contrib import admin
from .models import Article, Category, IPAddress, Setting, ContactMessage
from .models import SiteSetting
from django.utils.html import format_html
from account.models import User


# ----------------------------
# Actions انتشار / پیش‌نویس
# ----------------------------
def make_published(modeladmin, request, queryset):
    rows_updated = queryset.update(status="p")
    message = f"{rows_updated} مقاله منتشر شد." if rows_updated == 1 else f"{rows_updated} مقاله منتشر شدند."
    modeladmin.message_user(request, message)

make_published.short_description = "انتشار مقالات انتخاب شده"


def make_draft(modeladmin, request, queryset):
    rows_updated = queryset.update(status="d")
    message = f"{rows_updated} مقاله پیش‌نویس شد." if rows_updated == 1 else f"{rows_updated} مقاله پیش‌نویس شدند."
    modeladmin.message_user(request, message)

make_draft.short_description = "پیش‌نویس‌کردن مقالات انتخاب شده"


# =====================================================================
# Setting Admin (فقط مدیر – اپ حذف نمی‌شود)
# =====================================================================
class SettingAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug')
    search_fields = ('title', 'slug')
    prepopulated_fields = {'slug': ('title',)}

    # فقط سوپریوزر ببیند، ولی اپ مخفی نشود
    def has_view_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_module_permission(self, request):
        return request.user.is_superuser


admin.site.register(Setting, SettingAdmin)


# =====================================================================
# Category Admin (فقط مدیر)
# =====================================================================
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('position', 'title', 'slug', 'parent', 'status')
    list_filter = ('status',)
    search_fields = ('title', 'slug')
    prepopulated_fields = {'slug': ('title',)}

    def has_view_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_module_permission(self, request):
        return request.user.is_superuser


admin.site.register(Category, CategoryAdmin)


# =====================================================================
# ContactMessage (فقط مدیر)
# =====================================================================
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'created')
    list_filter = ('created',)
    search_fields = ('name', 'email', 'phone')

    def has_view_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_module_permission(self, request):
        return request.user.is_superuser


admin.site.register(ContactMessage, ContactAdmin)


# =====================================================================
# IPAddress Admin (فقط مدیر)
# =====================================================================
class IPAdmin(admin.ModelAdmin):
    list_display = ('ip_address',)

    def has_view_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_module_permission(self, request):
        return request.user.is_superuser


admin.site.register(IPAddress, IPAdmin)


# =====================================================================
# Article Admin (نویسنده مقاله خودش را ببیند)
# =====================================================================
class ArticleAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'thumbnail_tag',
        'slug',
        'author',
        'jpublish',
        'is_special',
        'status',
        'category_to_str',
        'best'
    )

    list_filter = ('publish', 'status', 'author')
    search_fields = ('title', 'discription')
    prepopulated_fields = {'slug': ('title',)}
    ordering = ['-status', '-publish']
    actions = [make_published, make_draft]


    # ۱) نویسنده فقط مقالات خودش را ببیند
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(author=request.user)


    # ۲) نمایش ماژول Article برای نویسنده
    def has_module_permission(self, request):
        return request.user.is_superuser or request.user.is_authenticated and request.user.is_author


    # ۳) اجازه Add برای نویسنده
    def has_add_permission(self, request):
        return request.user.is_superuser or request.user.is_author


    # ۴) readonly برای نویسنده
    def get_readonly_fields(self, request, obj=None):
        if request.user.is_superuser:
            return []
        return ['status', 'author', 'publish']


    # ۵) هنگام ذخیره → فقط خودش و همیشه Draft
    def save_model(self, request, obj, form, change):
        if not request.user.is_superuser:
            obj.author = request.user
            obj.status = "d"
        super().save_model(request, obj, form, change)


    # ۶) حذف فقط مدیر
    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser

    # اجازه ویرایش فقط برای نویسنده همان مقاله
    def has_change_permission(self, request, obj=None):
        # سوپریوزر همه چیز را می‌تواند تغییر دهد
        if request.user.is_superuser:
            return True

        # موقع نمایش لیست:
        if obj is None:
            return request.user.is_author

        # موقع ویرایش یک مقاله خاص:
        return obj.author == request.user

admin.site.register(Article, ArticleAdmin)



@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    list_display = ('site_name', 'logo_preview', 'domain')

    # فقط سوپریوزر دسترسی دارد
    def has_module_permission(self, request):
        return request.user.is_superuser

    def has_add_permission(self, request):
        # فقط یک تنظیم در کل سایت
        if SiteSetting.objects.exists():
            return False
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        return request.user.is_superuser

    def logo_preview(self, obj):
        if obj.logo_light_header:
            return format_html('<img src="{}" width="80">', obj.logo_light_header.url)
        return "-"
    logo_preview.short_description = "لوگو هدر"