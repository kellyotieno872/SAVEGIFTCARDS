# Create your models here.
from django.db import models

class PaymentInfo(models.Model):
    paypal_email = models.EmailField("PayPal Email", default="NOT AVAILABLE NOW")
    trc20_address = models.CharField("TRC20 Wallet Address", max_length=100, default="0xbcCbb9d29B1A2E2AF2a3c37f8ee1161Dd580796C")

    def __str__(self):
        return "Payment Info"
