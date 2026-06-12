"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include, re_path
from account.views import login_view, signup
from django.conf.urls.i18n import i18n_patterns
from django.conf.urls import handler404
from account.views import logout_view
from django.views.static import serve
from django.conf.urls.static import static
from django.shortcuts import render
from . import settings

def custom_404(request, exception):
    return render(request, '404.html', status=404)

handler404 = custom_404
urlpatterns = [
    path('', include("blog.urls")),
    # path('', include("django.contrib.auth.urls")),
    path("login/", login_view, name="login"),
    path('register/', signup, name='register'),
    # re_path(r'^activate/(?P<uidb64>[0-9A-Za-z_\-]+)/(?P<token>[0-9A-Za-z]{1,13}-[0-9A-Za-z]{1,33})/$', activate, name='activate'),
    re_path(r'^ratings/', include('star_ratings.urls', namespace='ratings')),
    path('account/', include("account.urls")),
    path('comment/', include('comment.urls')),
    path('logout', logout_view, name='logout'),
    path("ckeditor/", include("ckeditor_uploader.urls"))
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)



if not settings.DEBUG:
    urlpatterns += [
        path('media/<path:path>', serve, {
            'document_root': settings.MEDIA_ROOT,
        }),]

urlpatterns += i18n_patterns(
    path('admin/', admin.site.urls),
)