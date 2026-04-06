import requests
from bs4 import BeautifulSoup
import json


url = 'http://quotes.toscrape.com/'

response = requests.get(url)

if response.status_code == 200:
    
    soup = BeautifulSoup(response.text, 'html.parser')
    
    data_kumpulan = []
    
    quotes = soup.find_all('div', class_='quote')
    
    for q in quotes:

        teks = q.find('span', class_='text').text
        penulis = q.find('small', class_='author').text
        
        data_kumpulan.append({
            'kutipan': teks,
            'penulis': penulis
        })
        
    with open('hasil_scraping.json', 'w', encoding='utf-8') as file:
        json.dump(data_kumpulan, file, indent=4, ensure_ascii=False)
        
    print("Scraping berhasil! Data telah disimpan di 'hasil_scraping.json'")

else:
    print(f"Gagal mengakses website. Status code: {response.status_code}")