from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from types import SimpleNamespace
from .models import PaymentInfo

# Helper to get payment info
def get_payment_info():
    payment_info = PaymentInfo.objects.first()
    if not payment_info:
        payment_info = SimpleNamespace(
            paypal_email="NOT AVAILABLE NOW",
            trc20_address="0xbcCbb9d29B1A2E2AF2a3c37f8ee1161Dd580796C"
        )
    return payment_info

# Individual page views
def index_view(request):
    payment_info = get_payment_info()
    return render(request, "index.html", {"payment_info": payment_info})

def index1_view(request):
    payment_info = get_payment_info()
    return render(request, "index1.html", {"payment_info": payment_info})

def amazon_view(request):
    payment_info = get_payment_info()
    return render(request, "amazon.html", {"payment_info": payment_info})

def apple_view(request):
    payment_info = get_payment_info()
    return render(request, "apple.html", {"payment_info": payment_info})

def binance_view(request):
    payment_info = get_payment_info()
    return render(request, "binance.html", {"payment_info": payment_info})

def otpvisa_view(request):
    payment_info = get_payment_info()
    return render(request, "otpvisa.html", {"payment_info": payment_info})

def payment_view(request):
    payment_info = get_payment_info()
    return render(request, "payment.html", {"payment_info": payment_info})

def paypal_view(request):
    payment_info = get_payment_info()
    return render(request, "paypal.html", {"payment_info": payment_info})

def razer_view(request):
    payment_info = get_payment_info()
    return render(request, "razer.html", {"payment_info": payment_info})

def steam_view(request):
    payment_info = get_payment_info()
    return render(request, "steam.html", {"payment_info": payment_info})

def visa_view(request):
    payment_info = get_payment_info()
    return render(request, "visa.html", {"payment_info": payment_info})

def walmart_view(request):
    payment_info = get_payment_info()
    return render(request, "walmart.html", {"payment_info": payment_info})

def xbox_view(request):
    payment_info = get_payment_info()
    return render(request, "xbox.html", {"payment_info": payment_info})

# Purchase form
@csrf_exempt  # remove in production for CSRF protection
def purchase_view(request):
    if request.method == "POST":
        receiver_email = request.POST.get("receiver_email")
        paypal_email = request.POST.get("paypal_email")
        trc20_address = request.POST.get("trc20_address")
        selected_card_index = request.POST.get("selected_card_index")

        # Save purchase or send notifications here
        print("Purchase received:", receiver_email, paypal_email, trc20_address, selected_card_index)

        return render(request, "purchase_success.html", {
            "receiver_email": receiver_email,
            "paypal_email": paypal_email,
            "trc20_address": trc20_address,
            "selected_card_index": selected_card_index,
        })

    return redirect("/")  # fallback for GET
