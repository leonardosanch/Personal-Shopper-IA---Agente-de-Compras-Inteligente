from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from contextlib import asynccontextmanager
from app.agent import BrowserAgent
from dotenv import load_dotenv

load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    agent_instance.playwright = None 
    yield
    await agent_instance.stop()

app = FastAPI(title="AI Shopping Agent", lifespan=lifespan)
agent_instance = BrowserAgent()

class ShoppingRequest(BaseModel):
    store_url: str
    product_name: str
    # Ahora este campo es crucial: recibirá tus preguntas desde el frontend
    custom_instructions: str 

@app.post("/shop")
async def shop(request: ShoppingRequest):
    # 1. Navegar y Buscar (El agente hace el trabajo sucio de clicks)
    status = await agent_instance.search_on_amazon(request.store_url, request.product_name)
    
    if status != "OK":
        return {"status": "Error", "mensaje": status}

    # 2. Usar TUS instrucciones dinámicas
    # Le añadimos un pequeño prefijo de sistema para asegurar que actúe bien,
    # pero el cuerpo de las preguntas será 100% lo que tú escribas.
    final_prompt = f"""
    Actúa como un analista experto. Basado en lo que ves en la pantalla del producto:
    {request.custom_instructions}
    """
    
    # 3. Analizar
    resultado = await agent_instance.analyze_current_page(final_prompt)
    
    return {
        "producto_buscado": request.product_name,
        "analisis_agente": resultado
    }