from django.contrib import admin

from .models import (
    Publisher,
    CustomUser,
    Article,
    Newsletter
)

admin.site.register(Publisher)
admin.site.register(CustomUser)
admin.site.register(Article)
admin.site.register(Newsletter)
