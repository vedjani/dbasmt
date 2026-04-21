from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('setup-sample-data/', views.setup_sample_data, name='setup_sample_data'),
    path('post/<slug:slug>/', views.post_detail, name='post_detail'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/create/', views.create_post, name='create_post'),
]
