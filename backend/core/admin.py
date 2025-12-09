from django.contrib import admin
from .models import PaymentInfo

@admin.register(PaymentInfo)
class PaymentInfoAdmin(admin.ModelAdmin):
    list_display = ("paypal_email", "trc20_address")
