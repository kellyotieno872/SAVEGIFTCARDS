from django.contrib import admin
from django.urls import path
from core import views  # make sure this imports your views correctly

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.index1_view, name='index'),  # ← changed from page_view to index1_view
    path('index1/', views.index1_view, name='index1'),
    path('amazon/', views.amazon_view, name='amazon'),
    path('apple/', views.apple_view, name='apple'),
    path('binance/', views.binance_view, name='binance'),
    path('otpvisa/', views.otpvisa_view, name='otpvisa'),
    path('payment/', views.payment_view, name='payment'),
    path('paypal/', views.paypal_view, name='paypal'),
    path('razer/', views.razer_view, name='razer'),
    path('steam/', views.steam_view, name='steam'),
    path('visa/', views.visa_view, name='visa'),
    path('walmart/', views.walmart_view, name='walmart'),
    path('xbox/', views.xbox_view, name='xbox'),
    path('purchase/', views.purchase_view, name='purchase'),
]
