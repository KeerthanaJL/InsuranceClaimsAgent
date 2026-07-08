from django.urls import path
from . import views

urlpatterns = [
    path('', views.upload_document, name='upload'),
        path('api/', views.claim_api, name='claim_api'),
]