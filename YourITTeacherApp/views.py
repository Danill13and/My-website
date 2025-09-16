from django.shortcuts import render, redirect
import telepot
from config import TOKEN

# Create your views here.
bot = telepot.Bot(TOKEN)
def main(request):

    language = request.GET.get("language")
    if language == "eng":
        return redirect("test")
    
    if request.method == "POST":
        name = request.POST.get('name')
        surname = request.POST.get('surname')
        age = request.POST.get('age')
        tell = request.POST.get('tell')
        sosial_media = request.POST.get('sosial_media')

        bot.sendMessage(1252114085, f'Name: {name}, surname: {surname}, \nage: {age} \nphone number:{tell} \nsosial media: {sosial_media}')
        

    return render(request, 'main.html')

def test(request):
    language = request.GET.get("language")
    if language == "rus":
        return redirect("main")
    
    if request.method == "POST":
        name = request.POST.get('name')
        surname = request.POST.get('surname')
        age = request.POST.get('age')
        tell = request.POST.get('tell')
        sosial_media = request.POST.get('sosial_media')

        bot.sendMessage(1252114085, f'Name: {name}, surname: {surname}, \nage: {age} \nphone number:{tell} \nsosial media: {sosial_media}')

    return render(request, "main(eng).html")