from django.urls import path
from .views import (
    ArticleList,
    ArticleDetail,
    CategoryList,
    AuthorList,
    ArticlePreview,
    SearchList,
    contact,
)
from django.views.static import serve
from django.conf import settings
from django.conf.urls.static import static
from django.urls import re_path
app_name = 'blog'

urlpatterns = [
    path('', ArticleList.as_view(), name='home'),
    path('page/<int:page>', ArticleList.as_view(), name='home'),
    path('article/<slug:slug>', ArticleDetail.as_view(), name='detail'),
    path('preview/<int:pk>', ArticlePreview.as_view(), name='preview'),
    path('category/<slug:slug>', CategoryList.as_view(), name='category'),
    path('category/<slug:slug>/page/<int:page>', CategoryList.as_view(), name='category'),
    re_path(r'^author/(?P<username>[^/]+)/$', AuthorList.as_view(), name='author'),
    re_path(r'^author/(?P<username>[^/]+)/page/(?P<page>[0-9]+)/$', AuthorList.as_view(), name='author_page'),
    path('search/', SearchList.as_view(), name='search'),
    path('search/page/<int:page>', SearchList.as_view(), name='searchh'),
    
    path("contact/", contact, name="contact"),
    
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)



if not settings.DEBUG:
    urlpatterns += [
        path('media/<path:path>', serve, {
            'document_root': settings.MEDIA_ROOT,
        }),
    ]