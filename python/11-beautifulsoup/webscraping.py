#requisição 
import requests

#biblioteca que transforma em objeto Python
from bs4 import BeautifulSoup

##'request.get' - pegar algo na pagina
pagina = requests.get('https://quotes.toscrape.com/')


#raspagem da pagina- texto html
dados_pagina = BeautifulSoup(pagina.text, 'html.parser')

todas_frasesrapida = dados_pagina.find_all('span', itemprop="text")

for div in todas_frasesrapida:
    print(div.text)


#(print(dados_pagina.prettify()))

...
todas_frases = dados_pagina.find_all('div', class_="quote")

for div in todas_frases:
    #print(div)
    
    texto = div.find('span', class_='text').text
    print(texto)'''