import tkinter as tk
import requests
from io import BytesIO
from PIL import Image, ImageTk
import random
from datetime import datetime
API_KEY = input("Введите API ключ: ")
CITY = input("Введите название города (например, Moscow): ") or "Moscow"
params = {
    'q': CITY,
    'appid': API_KEY,
    'units': 'metric',
    'lang': 'ru',
    'mode': 'json'
}

response1 = requests.get(
    "https://api.openweathermap.org/data/2.5/weather",
    params=params,
    timeout=10
)
data1 = response1.json()
print(f"Ответ API: {data1}")    
   
if data1.get('cod') == 200:
    weather = data1['weather'][0]['description'].capitalize()
    temp = data1['main']['temp']
    feels_like = data1['main']['feels_like']
    humidity = data1['main']['humidity']
    pressure = data1['main']['pressure']
    wind_speed = data1['wind']['speed']
        
    pressure_mm = pressure * 0.75006 
    print(f"Погода в городе {CITY.upper()}")
    print(f"\n Время: {datetime.now().strftime('%d.%m.%Y %H:%M')}")
    print(f"\n Температура: {temp:.1f}°C")
    print(f"Ощущается как: {feels_like:.1f}°C")
    print(f"\n Влажность: {humidity}%")
    print(f"\n Давление: {pressure} гПа ({pressure_mm:.1f} мм рт. ст.)")
    print(f"\n Ветер: {wind_speed:.1f} м/с")
    print(f"\n Облачность: {weather}")




profession = input("Профессия: ")

params = {
    'text': profession,        
    'per_page': 5,
    'page': 0
}

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'  
}

print(f"Ищем: {profession}")

response = requests.get('https://api.hh.ru/vacancies', params=params, headers=headers)       

data = response.json()
    
if 'items' in data and data['items']:
    vacancies = data['items']
    print(f"\nВсего вакансий: {data['found']}")
        
    for i, vac in enumerate(vacancies, 1):
        print(f"\n{i}. {vac.get('name', 'Без названия')}")
            
        employer = vac.get('employer', {})
        employer_name = employer.get('name', 'Не указана') if employer else "Не указана"
        print(f"   Компания: {employer_name}")
            
        salary = vac.get('salary')
        if salary:
            sal_from = salary.get('from', '')
            sal_to = salary.get('to', '')
            curr = salary.get('currency', '')
            if sal_from and sal_to:
                print(f"   Зарплата: {sal_from} - {sal_to} {curr}")
            elif sal_from:
                    print(f"   Зарплата: от {sal_from} {curr}")
            elif sal_to:
                    print(f"   Зарплата: до {sal_to} {curr}")
            else:
                    print(f"   Зарплата: не указана")
        else:
                print(f"   Зарплата: не указана")
            
        area = vac.get('area', {})
        city = area.get('name', 'Не указан') if area else "Не указан"
        print(f"   Город: {city}")
            
        experience = vac.get('experience', {})
        exp_text = experience.get('name', 'Не указан') if experience else "Не указан"
        print(f"   Опыт: {exp_text}")
            
        employment = vac.get('employment', {})
        emp_text = employment.get('name', 'Не указана') if employment else "Не указана"
        print(f"   Занятость: {emp_text}")
            
        print(f"   Ссылка: {vac.get('alternate_url', 'Нет ссылки')}")





def load_neko():
    try:
        status_label.config(text="Загрузка")
        btn.config(state="disabled")
        root.update()
        
        categories = ["neko", "waifu", "husbando", "kitsune"]
        category = random.choice(categories)
        
        response = requests.get(f"https://nekos.best/api/v2/{category}", timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            img_url = data['results'][0]['url']
            
            img_response = requests.get(img_url, timeout=10)
            
            if img_response.status_code == 200:
                img_data = BytesIO(img_response.content)
                pil_image = Image.open(img_data)
                
                pil_image.thumbnail((500, 400), Image.Resampling.LANCZOS)
                
                photo = ImageTk.PhotoImage(pil_image)
                
                label.config(image=photo)
                label.image = photo
                
                artist = data['results'][0].get('artist_name', 'Неизвестен')
                status_label.config(text=f"{category}| Художник: {artist}")
    finally:
        btn.config(state="normal")
root = tk.Tk()
root.title("Генератор аниме картинок")
root.geometry("600x600")

title = tk.Label(root, text="ГЕНЕРАТОР АНИМЕ КАРТИНОК", font=("Arial", 18))
title.pack(pady=10)


frame = tk.Frame(root, bg="gray", width=500, height=400)
frame.pack(pady=10)
frame.pack_propagate(False)


label = tk.Label(frame, bg="lightgray")
label.pack(expand=True, fill="both")


btn = tk.Button(
    root, 
    text="СЛЕДУЮЩЕЕ",
    font=("Arial", 14),
    bg="purple",
    fg="white",
    padx=20,
    pady=10,
    command=load_neko
)
btn.pack(pady=20)


status_label = tk.Label(root, text="Нажми кнопку!", font=("Arial", 10))
status_label.pack()


load_neko()

root.mainloop()
