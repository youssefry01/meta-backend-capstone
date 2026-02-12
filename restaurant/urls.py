from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name="index"),
    path('about/', views.about, name="about"),
    path('menu/', views.MenuItemsView.as_view(), name="menu"),
    path('menu-item/<int:pk>/', views.SingleMenuItemView.as_view(), name="menu-item"), 
    path('bookings/', views.BookingView.as_view(), name='bookings'),
    path('bookings/<int:pk>/', views.SingleBookingView.as_view(), name='booking-detail'),
]