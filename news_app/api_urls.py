"""API URL routes for the news application."""

from django.urls import path

from .api_views import (
    ArticleCreateView,
    ArticleDeleteView,
    ArticleDetailView,
    ArticleListView,
    ArticleUpdateView,
    SubscribedArticlesView,
)

urlpatterns = [
    path("articles/", ArticleListView.as_view(), name="api_articles"),
    path(
        "articles/subscribed/",
        SubscribedArticlesView.as_view(),
        name="api_subscribed_articles",
    ),
    path("articles/<int:pk>/", ArticleDetailView.as_view(), name="api_detail"),
    path(
        "articles/create/",
        ArticleCreateView.as_view(),
        name="api_create_article",
    ),
    path(
        "articles/<int:pk>/update/",
        ArticleUpdateView.as_view(),
        name="api_update_article",
    ),
    path(
        "articles/<int:pk>/delete/",
        ArticleDeleteView.as_view(),
        name="api_delete_article",
    ),
]
