from django.shortcuts import render
import base64
import matplotlib.pyplot as plt
from io import BytesIO

def generate_forecast_graph(timeframe='monthly'):
    plt.figure(figsize=(10, 4))
    if timeframe == 'weekly':
        periods = ['W1', 'W2', 'W3', 'W4']
        actual = [5200, 4800, 5100, 4700]
        adjust = [0, 200, 100, 300]
        final = [5200, 5000, 5200, 5000]
    else:
        periods = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        actual = [23000, 22000, 21000, 18000, 27000, 17000,
                  36000, 26000, 23000, 34000, 22000, 36000]
        adjust = [0, 24000, 0, 0, 0, 26000, 27000, 0, 0, 0, 0, 30000]
        final = [23000, 24000, 21000, 18000, 27000, 26000,
                 27000, 26000, 23000, 34000, 22000, 30000]

    plt.plot(periods, actual, label='Actual', marker='o')
    plt.plot(periods, adjust, label='Adjust', marker='s')
    plt.plot(periods, final, label='Final', marker='x')
    plt.title(f'{timeframe.capitalize()} Forecast - SKU1')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    buffer = BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    image_png = buffer.getvalue()
    buffer.close()
    return base64.b64encode(image_png).decode('utf-8')

def home_view(request):
    return render(request, 'myApp/home.html')

def weekly_forecast_view(request):
    context = {
        'graph': generate_forecast_graph('weekly'),
        'mape': 4.7,
        'mae': 300,
        'mse': 90000,
    }
    return render(request, 'myApp/weekly.html', context)

def monthly_forecast_view(request):
    context = {
        'graph': generate_forecast_graph('monthly'),
        'mape': 6.3,
        'mae': 1500,
        'mse': 2500000,
    }
    return render(request, 'myApp/monthly.html', context)
