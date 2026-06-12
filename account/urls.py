
from django.contrib.auth import views
from django.urls import path, include
from .views import (ArticleList,
                    ArticleCreate,
                    ArticleUpdate,
                    ArticleDelete,
                    Profile,
                    home
                    )

app_name = "account"
# urlpatterns = [
#     path("logout/", views.LogoutView.as_view(), name="logout"),
#     path(
#         "password_change/", PasswordChange.as_view(), name="password_change"
#     ),
#     path(
#         "password_change/done/",
#         views.PasswordChangeDoneView.as_view(),
#         name="password_change_done",
#     ),
#     path("password_reset/", views.PasswordResetView.as_view(), name="password_reset"),
#     path(
#         "password_reset/done/",
#         views.PasswordResetDoneView.as_view(),
#         name="password_reset_done",
#     ),
#     path(
#         "reset/<uidb64>/<token>/",
#         views.PasswordResetConfirmView.as_view(),
#         name="password_reset_confirm",
#     ),
#     path(
#         "reset/done/",
#         views.PasswordResetCompleteView.as_view(),
#         name="password_reset_complete",
#     ),
# ]

# urlpatterns = [
#     # path("", include('blog.urls'), name='home')
#     # path("", ArticleList.as_view(), name="home"),
#     # path("article/create", ArticleCreate.as_view(), name="article-create"),
#     # path("article/update/<int:pk>", ArticleUpdate.as_view(), name="article-update"),
#     # path("profile", Profile.as_view(), name="profile"),
#     # path("article/delete/<int:pk>", ArticleDelete.as_view(), name="article-delete"),

# ]