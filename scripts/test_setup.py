import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Cargo las variables de mi archivo .env
load_dotenv()

# Creo el modelo apuntando a mi recurso de Foundry
llm = ChatOpenAI(
    base_url=os.environ["AI_ENDPOINT"],
    api_key=os.environ["AI_API_KEY"],
    model=os.environ["AI_MODEL"],  # nombre de mi deployment
)

# Hago una prueba simple de conexión
print(llm.invoke("Responde solo: conexión exitosa").content)