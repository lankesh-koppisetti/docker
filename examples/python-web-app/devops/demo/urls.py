from django.urls import path,include

from . import views

urlpatterns = [
    path('/demo', include('demo.urls')),
    path('', views.index, name='index'),
]
