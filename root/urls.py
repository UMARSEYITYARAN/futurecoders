
from django.contrib import admin
from django.urls import path

from app.views import IndexView, ContactView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('contact/', ContactView.as_view(), name='contact'),
    path('', IndexView.as_view(), name='index'),
]
