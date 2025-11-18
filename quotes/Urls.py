from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    # Accept both with and without trailing slash so `/massage/5` and `/massage/5/` work
    path('<int:day>/', views.days_week_with_number, name='day-by-number'),
    path('<int:day>', views.days_week_with_number),
    path('<str:day>/', views.days_week, name='day-quote'),
    path('<str:day>', views.days_week),
]
"""
Backward compatibility module: import urlpatterns from the standard
`quotes.urls` so old imports using `quotes.Urls` continue to work.
"""