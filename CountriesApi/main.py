import os
from pathlib import Path
import requests
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env ubicado en la misma carpeta del script
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)

API_KEY = os.getenv("COUNTRIES_API_KEY")
headers = {'Authorization': f'Bearer {API_KEY}'} if API_KEY else {}


def obtener_datos_pais(user_country):

    url = f"https://api.restcountries.com/countries/v5?q={user_country}"

    try:
        response = requests.get(url, headers=headers, timeout=10)

        response.raise_for_status()

        datos = response.json()

        if not datos.get("data", {}).get("objects"):
            print(f"No se encontraron resultados para el país: '{user_country}'")
            return None

        return datos
        
    except requests.exceptions.HTTPError:
        print(f"No se pudo encontrar el país: '{user_country}'")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Error de red o conexión: {e}")
        return None

def generar_reporte(datos_pais):
    pais = datos_pais["data"]["objects"][0]

    bandera = pais.get("flag", {}).get("emoji", "")
    
    nombre_comun = pais.get("names", {}).get("translations", {}).get("spa", {}).get("common", pais["names"]["common"])
    
    capital = pais.get("capitals", ["No disponible"])[0].get("name", "No disponible")
    
    nombre_oficial = pais["names"]["official"]
    codigo_2 = pais.get("codes", {}).get("alpha_2", "N/A")
    codigo_3 = pais.get("codes", {}).get("alpha_3", "N/A")
    url_bandera = pais.get("flag", {}).get("url_png", "")

    datos_para_reporte = f"""# {bandera} Reporte de {nombre_comun}

- **Nombre oficial:** {nombre_oficial}
- **Capital:** {capital}
- **Códigos ISO:** {codigo_2} / {codigo_3}

## Bandera
![Bandera de {nombre_comun}]({url_bandera})
"""

    REPORTE_PAIS = f"reporte_{nombre_comun.lower().replace(' ', '_')}.md"


    with open(REPORTE_PAIS, "w", encoding="utf-8") as archivo:
        archivo.write(datos_para_reporte)
    print("Reporte generado con exito")

def main():
    print("--- GENERADOR DE REPORTE DE PAISES ---")
    user_country = input("Introduce el nombre del pais que quieras (En ingles): ")

    if not user_country:
        print("Debes ingresar un nombre válido.")
        return

    print(f"Buscando datos de {user_country}...")
    datos_pais = obtener_datos_pais(user_country)

    if datos_pais:
        generar_reporte(datos_pais)

if __name__ == "__main__":
    main()