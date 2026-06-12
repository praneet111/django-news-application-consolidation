News Project
============

The `news_project` package contains the main Django project configuration.

Main Files
----------

`settings.py`
    Stores project settings such as installed apps, middleware, database configuration,
    static files, authentication settings, and REST framework configuration.

`urls.py`
    Connects the admin panel, frontend application routes, authentication routes,
    and API routes.

`wsgi.py`
    Provides the WSGI application entry point for deployment.

Configuration Notes
-------------------

The project uses environment variables for sensitive settings such as the secret key,
debug mode, allowed hosts, and database credentials.

This helps prevent private passwords and access tokens from being committed to GitHub.
