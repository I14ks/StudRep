from django.shortcuts import render

def main_page(request):
    return render(request, "signIn/signIn.html")  # БЕЗ "Frontend/index.html"!