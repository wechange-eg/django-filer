# -*- coding: utf-8 -*-

from __future__ import absolute_import

from django.urls import re_path

from . import views

urlpatterns = [
    re_path(r'^(?P<path>.*)$', views.serve_protected_thumbnail),
]
