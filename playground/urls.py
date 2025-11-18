
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('monday/', admin.site.urls),
    path('message/', include('quotes.Urls')),
    path('massage/', include('quotes.Urls')),  # alias for common typo
]