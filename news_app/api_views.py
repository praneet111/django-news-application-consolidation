"""API views for managing articles through the Django REST Framework."""
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Article
from .serializers import ArticleSerializer
from rest_framework.views import APIView
from rest_framework.response import Response


class SubscribedArticlesView(APIView):
    """
    Return articles from publishers and journalists
    that the logged-in reader is subscribed to.
    """

    permission_classes = [
        IsAuthenticated
    ]

    def get(self, request):
        """
        Handle GET request for subscribed articles.
        """

        publisher_articles = Article.objects.filter(
            approved=True,
            publisher__in=request.user.subscribed_publishers.all()
        )

        journalist_articles = Article.objects.filter(
            approved=True,
            author__in=request.user.subscribed_journalists.all()
        )

        articles = (
            publisher_articles | journalist_articles
        ).distinct()

        serializer = ArticleSerializer(
            articles,
            many=True
        )

        return Response(serializer.data)


class ArticleListView(generics.ListAPIView):
    """
    Return approved articles.
    """

    queryset = Article.objects.filter(
        approved=True
    )

    serializer_class = ArticleSerializer


class ArticleDetailView(
    generics.RetrieveAPIView
):
    """
    Return single article.
    """

    queryset = Article.objects.all()

    serializer_class = ArticleSerializer


class ArticleCreateView(
    generics.CreateAPIView
):
    """
    Create article.
    """

    queryset = Article.objects.all()

    serializer_class = ArticleSerializer

    permission_classes = [
        IsAuthenticated
    ]


class ArticleUpdateView(
    generics.UpdateAPIView
):
    """
    Update article.
    """

    queryset = Article.objects.all()

    serializer_class = ArticleSerializer

    permission_classes = [
        IsAuthenticated
    ]


class ArticleDeleteView(
    generics.DestroyAPIView
):
    """
    Delete article.
    """

    queryset = Article.objects.all()

    serializer_class = ArticleSerializer

    permission_classes = [
        IsAuthenticated
    ]
  