import requests
import sys

# API Anahtarı ve Temel URL
API_KEY = "c3fc627b15e8115e23485149217ecf08"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    """Belirtilen şehir için hava durumu bilgilerini çeker."""
    
    params = {
        'q': city,
        'appid': API_KEY,
        'units': 'metric',
        'lang': 'tr'
    }
    
    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        
        data = response.json()
        
        main_weather = data['weather'][0]['description']
        temp = data['main']['temp']
        feels_like = data['main']['feels_like']
        
        result = f"""
        {city.capitalize()} İçin Hava Durumu:
        -----------------------------------
        Durum:     {main_weather.capitalize()}
        Sıcaklık:  {temp}°C
        Hissedilen: {feels_like}°C
        """
        return result
        
    except requests.exceptions.HTTPError as err:
        if response.status_code == 404:
            return f"\nHata: '{city}' şehri bulunamadı. Lütfen kontrol edin."
        elif response.status_code == 401:
            return "\nHata: API Anahtarı geçersiz."
        else:
            return f"\nBir API hatası oluştu: {err}"
    except requests.exceptions.RequestException as err:
        return f"\nBir ağ hatası oluştu: {err}"
    except KeyError:
        return "\nHata: API'den gelen veri formatı beklenmedik."

if __name__ == "__main__":
    if len(sys.argv) > 1:
        sehir_adi = " ".join(sys.argv[1:])
        print(get_weather(sehir_adi))
    else:
        try:
            sehir_adi = input("Hava durumunu öğrenmek istediğiniz şehri girin: ")
            if sehir_adi:
                print(get_weather(sehir_adi))
            else:
                print("Bir şehir adı girmediniz.")
        except EOFError:
            print("\nGiriş alınamadı. Çıkılıyor.")
