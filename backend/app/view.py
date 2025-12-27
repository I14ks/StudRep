from django.shortcuts import render

def main_page(request):
    # return render(request, 'pages/main/main.html')
    return render(request, 'main/main.html')