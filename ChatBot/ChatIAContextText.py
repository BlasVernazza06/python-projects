import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
	api_key=os.getenv("GROQ_API_KEY"),
	base_url="https://api.groq.com/openai/v1"
)

if not client.api_key:
	raise RuntimeError("Falta GROQ_API_KEY. Define la variable de entorno o usa un archivo .env")


print("🤖 Chatbot iniciado (escribe 'salir' para terminar)\n")


nombre = input("Como te llamas?\n ")
ubicacion = input("De donde sos?\n")

context = f'Sos SunRayBot, asistente virtual de energía solar. Estás hablando con {nombre}, que vive en {ubicacion}. Adaptá tus ejemplos a esa región y usá un tono amable y personalizado.'


while True:
    user_input= input("Tú: ")

    print("")

    if user_input.lower() == "salir":
        print("Chatbot: ¡Hasta Luego!")
        break

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": context},
            {"role": "user", "content": user_input}
        ]
    )

    print("Chatbot:", response.choices[0].message.content)

    print("")
