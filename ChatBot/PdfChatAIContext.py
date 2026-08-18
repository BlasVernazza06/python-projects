import os
import PyPDF2
from openai import OpenAI
from dotenv import load_dotenv

# Cargar las variables de entorno
load_dotenv()

# Configurar cliente de Groq (o de OpenAI si usás otro)
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),  # asegúrate de tener esta variable en tu .env
    base_url="https://api.groq.com/openai/v1"
)

# Función para extraer texto del PDF, utilizamos las dependencia PyPDF2
def extraer_texto_pdf(ruta_pdf):
    texto = ""
    with open(ruta_pdf, "rb") as archivo:

        # Utilizamos la propiedad de la dependencia de leer el pdf PdfReader.
        # Se trata a las pagina como parte de iteraciones, por lo tanto debemos
        # recorrer cada pagina una por una, y agregarla a la variable que las junta.
        lector = PyPDF2.PdfReader(archivo)
        for pagina in lector.pages:
            texto += pagina.extract_text()
    return texto

# Ingresar el pdf dependiendo de la ruta en la que se encuentra.
contenido_pdf = extraer_texto_pdf("Blas_Vernazza_CV.pdf")

if not contenido_pdf:
    print("⚠️ No se pudo extraer texto (puede ser un PDF escaneado o vacío).")
else:
    print(f"✅ Texto extraído ({len(contenido_pdf)} caracteres)")


print("🤖 Chatbot iniciado (escribe 'salir' para terminar)\n")


while True:
    user_input= input("Tú: ")

    print("")

    # el texto introducido en el input, lo hacemos lower.
    # si el texto es igual a salir, rompemos el bucle
    if user_input.lower() == "salir":
        print("Chatbot: ¡Hasta Luego!")
        break

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": contenido_pdf},
            {"role": "user", "content": user_input}
        ]
    )

    print("Chatbot:", response.choices[0].message.content)

    print("")


print("\n🤖 Respuesta del modelo:\n")
print(response.choices[0].message.content)
