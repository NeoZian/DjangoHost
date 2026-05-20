from django.urls import path
from .views import SalesDataListView, SalesDataCreateView, SalesDataUpdateView, SalesDataDeleteView
urlpatterns = [
    path('', SalesDataListView.as_view(), name='data-list'),
    path('new/', SalesDataCreateView.as_view(), name='data-create'),
    path('<int:pk>/edit/', SalesDataUpdateView.as_view(), name='data-update'),
    path('<int:pk>/delete/', SalesDataDeleteView.as_view(), name='data-delete')
]
