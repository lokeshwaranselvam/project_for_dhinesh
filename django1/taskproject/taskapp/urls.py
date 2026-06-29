from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_id, name='create_id'),
    path('card/<int:pk>/', views.view_id, name='view_id'),
    path('all/', views.all_ids, name='all_ids'),
]