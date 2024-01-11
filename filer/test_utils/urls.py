# -*- coding: utf-8 -*-

from __future__ import absolute_import

from django.conf import settings
from django.urls import include, re_path
from django.contrib import admin
from django.views.static import serve

admin.autodiscover()

urlpatterns = [
    re_path(r'^media/(?P<path>.*)$', serve,
        {'document_root': settings.MEDIA_ROOT, 'show_indexes': True}),
    re_path(r'^admin/', admin.site.urls),
    re_path(r'^', include('filer.server.urls')),
    re_path(r'^filer/', include('filer.urls')),
]
