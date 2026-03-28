from django.contrib import admin

try:
    from django.urls import re_path
    urlpatterns = [re_path(r'^admin/', admin.site.urls)]
except ImportError:
    from django.conf.urls import url
    urlpatterns = [url(r'^admin/', admin.site.urls)]
