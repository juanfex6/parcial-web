from django.urls import path
from . import views

urlpatterns = [
    
    path('', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('copas/', views.copa_list, name='copa_list'),
    path('copas/nueva/', views.copa_create, name='copa_create'),
    path('copas/<int:pk>/', views.copa_detail, name='copa_detail'),
    path('copas/<int:pk>/editar/', views.copa_edit, name='copa_edit'),
    path('copas/<int:pk>/eliminar/', views.copa_delete, name='copa_delete'),

]