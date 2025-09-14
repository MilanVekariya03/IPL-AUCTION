from django.urls import path
from . import views

urlpatterns=[
    path('register/',views.register_view,name='register'),
    #path('',views.,name='login'),
    # path('logout/',views.logout_view,name='logout'),
    # path('dashboard/',views.dashboard_view,name='dashboard'),
    path('', views.auction_view, name='auction'),
    path('bid/', views.bid_view, name='bid'),
    path('not_view/', views.not_view, name='notview'),
    path('next_player/', views.next_player_view, name='next_player'),
    path('sold/', views.sold_view, name='sold'),
    path('unsold/', views.unsold_view, name='unsold'),
    path('refresh/',views.refresh_view,name='refresh'),
    path('teaminfo/',views.teaminfo,name='teaminfo'),
]