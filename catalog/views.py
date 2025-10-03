import requests
from django.shortcuts import render
from .models import Furniture
from .forms import RequestForm

TELEGRAM_TOKEN = '8499891358:AAGTaNkYhV2_I0Xu1LOSjffpnKtaOM4u7aY'
TELEGRAM_CHAT_ID = '6380067663'

def send_telegram(name, phone):
    text = f"Новая заявка!\nИмя: {name}\nТелефон: {phone}"
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        'chat_id': TELEGRAM_CHAT_ID,
        'text': text
    }
    try:
        requests.post(url, data=payload, timeout=5)
    except Exception:
        pass  # Можно добавить логирование ошибок

def home(request):
    furniture_list = Furniture.objects.all()
    form = RequestForm()
    success = False

    if request.method == "POST":
        form = RequestForm(request.POST)
        if form.is_valid():
            new_request = form.save()
            send_telegram(new_request.name, new_request.phone)
            success = True
            form = RequestForm()  # очистить форму

    return render(request, 'home.html', {
        'furniture_list': furniture_list,
        'form': form,
        'success': success
    })