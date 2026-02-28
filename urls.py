from django.urls import path
from . import views

app_name = 'web_glory'

urlpatterns = [
    path('', views.index, name='index'),
    path('my_record/', views.my_record, name='my_record'),
    path('record/', views.record, name='record'),
    path('add/', views.ServicesCreateView.as_view(), name='add'),
    path ('cost/', views.cost, name='cost'),
    path('job/', views.job, name='job'),
    path('<int:id>', views.ServicesDeleteView.as_view(), name='delete'),
    #path('my_form/', views.my_form, name='my_form'),
    path('<int:id>/edit_form', views.edit_form, name='edit_form'),
    ]