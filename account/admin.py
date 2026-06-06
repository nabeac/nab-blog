from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(BaseUserAdmin):
    # افزودن فیلدهای جدید به تنظیمات پایه
    list_display = BaseUserAdmin.list_display + ("is_author", "profile_image")
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ("اطلاعات نویسنده", {"fields": ("bio", "title", "twitter", "instagram", "linkedin", "profile_image")}),
        ("سطوح دسترسی خاص", {"fields": ("is_author",)}),
    )

    # 1. جلوگیری از تغییر فیلدهای حساس توسط نویسنده
    def get_readonly_fields(self, request, obj=None):
        if request.user.is_superuser:
            return []  # مدیر به همه چیز دسترسی دارد
        # نویسنده اجازه تغییر این موارد را ندارد
        return ['is_superuser', 'is_staff', 'is_active', 'groups', 'user_permissions', 'date_joined', 'last_login']

    # 2. فیلتر کردن لیست کاربران (نویسنده فقط خودش را ببیند)
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(pk=request.user.pk)

    # 3. دسترسی‌های منطقی
    def has_module_permission(self, request):
        return request.user.is_staff # نویسنده باید استاف باشد تا پنل را ببیند

    def has_view_permission(self, request, obj=None):
        return True # اجازه دیدن (خودش را می‌بیند)

    def has_change_permission(self, request, obj=None):
        # اگر خودش است یا سوپریوزر است
        if request.user.is_superuser:
            return True
        return obj is not None and obj == request.user

    def has_add_permission(self, request):
        return request.user.is_superuser # فقط مدیر بسازد

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser # فقط مدیر حذف کند
