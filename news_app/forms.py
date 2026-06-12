"""Forms for user registration, article creation, newsletters, and publishers."""
from django import forms
from .models import Article, Newsletter, CustomUser, Publisher
from django.contrib.auth.forms import UserCreationForm


class RegistrationForm(UserCreationForm):
    """
    Form for registering new users with roles.
    """

    class Meta:
        model = CustomUser
        fields = [
            'username',
            'email',
            'role',
            'password1',
            'password2'
        ]


class ArticleForm(forms.ModelForm):
    """Form for creating and editing articles."""

    class Meta:
        model = Article
        fields = ["title", "content", "publisher"]

    def __init__(self, *args, **kwargs):
        """Limit publisher choices to journalist's assigned publishers."""
        user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)

        if user and user.role == "journalist":
            self.fields["publisher"].queryset = Publisher.objects.filter(
                journalists=user
            )


class NewsletterForm(forms.ModelForm):
    """Form for creating newsletters from approved articles."""

    class Meta:
        model = Newsletter
        fields = [
            "title",
            "description",
            "publisher",
            "articles",
        ]

    def __init__(self, *args, **kwargs):
        """Limit newsletter article choices to approved articles."""
        super().__init__(*args, **kwargs)

        self.fields["articles"].queryset = Article.objects.filter(
            approved=True
        )


class PublisherForm(forms.ModelForm):
    """Form for creating and editing publishers."""

    class Meta:
        model = Publisher
        fields = ["name", "editors", "journalists"]

    def __init__(self, *args, **kwargs):
        """Filter editor and journalist selection lists by role."""
        super().__init__(*args, **kwargs)
        self.fields["editors"].queryset = CustomUser.objects.filter(
            role="editor"
        )
        self.fields["journalists"].queryset = CustomUser.objects.filter(
            role="journalist"
        )
   