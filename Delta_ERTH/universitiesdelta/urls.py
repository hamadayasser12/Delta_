from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('delta/', views.delta_view, name='delta-university'),
    path('sphinx/', views.sphinx_view, name='sphinx-university'),
    path('nile/', views.nile_view, name='nile-valley'),

]


