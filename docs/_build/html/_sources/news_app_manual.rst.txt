News App
========

The `news_app` application contains the main business logic for the Django News Application.

Main Files
----------

`models.py`
    Defines the main database models, including users, publishers, articles, and newsletters.

`views.py`
    Handles frontend page logic such as dashboards, article creation, article approval,
    newsletters, and publisher management.

`forms.py`
    Contains Django forms for registration, articles, newsletters, and publishers.

`serializers.py`
    Converts article model data into JSON format for the REST API.

`api_views.py`
    Provides API views for listing, creating, updating, deleting, and viewing articles.

`signals.py`
    Sends notifications when an article is approved.

User Roles
----------

Reader
    Can view approved articles and subscribe to publishers or journalists.

Journalist
    Can create articles and submit them for editor approval.

Editor
    Can review and approve submitted articles.

API Functionality
-----------------

The REST API allows approved articles to be viewed and allows authenticated users
to interact with article data.
