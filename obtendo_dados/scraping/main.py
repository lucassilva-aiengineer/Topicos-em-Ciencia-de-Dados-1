# Scraping 
# Scraping ou raspagem se trata de uma forma muito interessante de obtenção de dados



from bs4 import BeautifulSoup 
import requests 
import sys 

def acessando_site():

    url = "https://jovempan.com.br/"

    if requests.get(url).status_code != 200:

        print("Requisição Mau sucedida!")
        sys.exit(1)

    html = requests.get(url).text 
    soup = BeautifulSoup(html, 'html5lib')

    return soup 



def acessando_elementos():

    soup = acessando_site()

    primeiro_pargrafo = soup.find("p").text 

    print(primeiro_pargrafo)


def obtendo_palavras():

    soup = acessando_site()

    lista_palavras = soup.find("h2").text.split()

    return lista_palavras 


def salvando_palavras():

    palavras = obtendo_palavras()

    with open("obtendo_dados\\dados\\textos\\palavras_capa_jp.txt", "w", encoding= 'utf-8') as arquivo:

        for palavra in palavras:
            arquivo.write(f"{palavra}\n") 


def acessando_atributos()-> None:

    soup = acessando_site()

    """
        Acessando atributos de tags específicas 
    """

    primeiro_paragrafo_id = soup.p['id']    
    primeiro_paragrafo_id_2 = soup.p.get('id') # Retorna None caso o id não seja encontrado 

    print(primeiro_paragrafo_id)
    print(primeiro_paragrafo_id_2)



def acessando_varias_tags():


    soup = acessando_site()

    todos_os_paragrafos = soup.find_all('p')

    # Quantos tipos de paragrafo nós temos?

    # tipos = {paragrafo.get("id") for paragrafo in todos_os_paragrafos} 

    # Sem os nones 

    tipos = {paragrafo.get("id") for paragrafo in todos_os_paragrafos if paragrafo.get("id")}

    print(tipos)


def acessando_tags_classes_especificas(): 

    soup = acessando_site()

    capas_materias = soup('p', {'class': 'title'}) 

    with open("obtendo_dados\\dados\\textos\\noticias_importantes.txt", "w",encoding= 'utf-8') as arquivo:

        for capa in capas_materias:
            arquivo.write(f"{capa.text}")


def main():

    # acessando_elementos() 

    # Salvando as palavras encontradas 

    # acessando_atributos()

    # acessando_varias_tags()

    acessando_tags_classes_especificas()

if __name__ == '__main__':
    main()