# urls.py imports
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# models.py imports
from django.db import models

# views.py imports
from django.shortcuts import render, redirect, get_object_or_404