"""Views for the news application."""

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import (
    ArticleForm,
    NewsletterForm,
    PublisherForm,
    RegistrationForm,
)
from .models import Article, Newsletter, Publisher


def register(request):
    """Register a new user."""

    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegistrationForm()

    return render(request, "news_app/register.html", {"form": form})


def home(request):
    """Display approved articles on the homepage."""

    articles = Article.objects.filter(approved=True)

    return render(request, "news_app/home.html", {"articles": articles})


@login_required
def dashboard(request):
    """Redirect logged-in users to their role dashboard."""

    if request.user.role == "reader":
        return redirect("reader_dashboard")

    if request.user.role == "journalist":
        return redirect("journalist_dashboard")

    if request.user.role == "editor":
        return redirect("editor_dashboard")

    return redirect("home")


@login_required
def reader_dashboard(request):
    """Display approved articles for readers."""

    articles = Article.objects.filter(approved=True)

    return render(
        request,
        "news_app/reader_dashboard.html",
        {"articles": articles},
    )


@login_required
def journalist_dashboard(request):
    """Display articles created by the logged-in journalist."""

    articles = Article.objects.filter(author=request.user)

    return render(
        request,
        "news_app/journalist_dashboard.html",
        {"articles": articles},
    )


@login_required
def editor_dashboard(request):
    """Display all articles for editor review and management."""

    articles = Article.objects.all()

    return render(
        request,
        "news_app/editor_dashboard.html",
        {"articles": articles},
    )


@login_required
def article_detail(request, article_id):
    """Display a single article if the user has permission to view it."""

    article = get_object_or_404(Article, id=article_id)

    is_public = article.approved
    is_editor = request.user.role == "editor"
    is_owner = article.author == request.user

    if not is_public and not is_editor and not is_owner:
        return redirect("home")

    return render(request, "news_app/article_detail.html", {"article": article})


@login_required
def create_article(request):
    """Allow journalists to create articles."""

    if request.user.role != "journalist":
        return redirect("home")

    if request.method == "POST":
        form = ArticleForm(request.POST, user=request.user)

        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()
            return redirect("journalist_dashboard")
    else:
        form = ArticleForm(user=request.user)

    return render(request, "news_app/article_form.html", {"form": form})


@login_required
def approve_article(request, article_id):
    """Allow editors to approve articles."""

    if request.user.role != "editor":
        return redirect("home")

    article = get_object_or_404(Article, id=article_id)
    article.approved = True
    article.save()

    return redirect("editor_dashboard")


@login_required
def delete_article(request, article_id):
    """Allow editors and article owners to delete articles."""

    article = get_object_or_404(Article, id=article_id)

    if request.user.role == "editor":
        article.delete()
        return redirect("editor_dashboard")

    if request.user.role == "journalist" and article.author == request.user:
        article.delete()
        return redirect("journalist_dashboard")

    return redirect("home")


@login_required
def edit_article(request, article_id):
    """Allow editors and article owners to edit articles."""

    article = get_object_or_404(Article, id=article_id)

    is_editor = request.user.role == "editor"
    is_owner = request.user.role == "journalist" and article.author == request.user

    if not is_editor and not is_owner:
        return redirect("home")

    if request.method == "POST":
        form = ArticleForm(
            request.POST,
            instance=article,
            user=request.user,
        )

        if form.is_valid():
            form.save()

            if is_editor:
                return redirect("editor_dashboard")

            return redirect("journalist_dashboard")
    else:
        form = ArticleForm(
            instance=article,
            user=request.user,
        )

    return render(request, "news_app/article_form.html", {"form": form})


@login_required
def newsletter_list(request):
    """Display all newsletters."""

    newsletters = Newsletter.objects.prefetch_related("articles").all()

    return render(
        request,
        "news_app/newsletter_list.html",
        {"newsletters": newsletters},
    )


@login_required
def create_newsletter(request):
    """Allow journalists and editors to create newsletters."""

    if request.user.role not in ["journalist", "editor"]:
        return redirect("home")

    if request.method == "POST":
        form = NewsletterForm(request.POST)

        if form.is_valid():
            newsletter = form.save(commit=False)
            newsletter.save()
            form.save_m2m()
            return redirect("newsletter_list")
    else:
        form = NewsletterForm()

    return render(request, "news_app/newsletter_form.html", {"form": form})


@login_required
def edit_newsletter(request, newsletter_id):
    """Allow editors to edit newsletters."""

    if request.user.role != "editor":
        return redirect("home")

    newsletter = get_object_or_404(Newsletter, id=newsletter_id)

    if request.method == "POST":
        form = NewsletterForm(request.POST, instance=newsletter)

        if form.is_valid():
            newsletter = form.save(commit=False)
            newsletter.save()
            form.save_m2m()
            return redirect("newsletter_list")
    else:
        form = NewsletterForm(instance=newsletter)

    return render(request, "news_app/newsletter_form.html", {"form": form})


@login_required
def delete_newsletter(request, newsletter_id):
    """Allow editors to delete newsletters."""

    if request.user.role != "editor":
        return redirect("home")

    newsletter = get_object_or_404(Newsletter, id=newsletter_id)
    newsletter.delete()

    return redirect("newsletter_list")


@login_required
def publisher_list(request):
    """Display publishers for editor management."""

    if request.user.role != "editor":
        return redirect("home")

    publishers = Publisher.objects.prefetch_related("editors", "journalists")

    return render(
        request,
        "news_app/publisher_list.html",
        {"publishers": publishers},
    )


@login_required
def create_publisher(request):
    """Allow editors to create publishers."""

    if request.user.role != "editor":
        return redirect("home")

    if request.method == "POST":
        form = PublisherForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("publisher_list")
    else:
        form = PublisherForm()

    return render(request, "news_app/publisher_form.html", {"form": form})


@login_required
def edit_publisher(request, publisher_id):
    """Allow editors to update publisher editor and journalist assignments."""

    if request.user.role != "editor":
        return redirect("home")

    publisher = get_object_or_404(Publisher, id=publisher_id)

    if request.method == "POST":
        form = PublisherForm(request.POST, instance=publisher)

        if form.is_valid():
            form.save()
            return redirect("publisher_list")
    else:
        form = PublisherForm(instance=publisher)

    return render(request, "news_app/publisher_form.html", {"form": form})
