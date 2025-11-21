# 🛒 Personal Shopper IA - Agente de Compras Inteligente

Agente autónomo de IA que navega automáticamente en Amazon, busca productos y extrae información detallada usando visión artificial (GPT-4o).

## 🎯 Características

- **Navegación Autónoma**: Usa Playwright para controlar un navegador real
- **Búsqueda Inteligente**: Maneja cookies, popups y elementos dinámicos de Amazon
- **Análisis Visual con IA**: GPT-4o analiza capturas de pantalla para extraer información
- **Instrucciones Personalizables**: Define qué datos extraer (precio, envío, características, reseñas, etc.)
- **Multi-región**: Compatible con Amazon.es, Amazon.com, Amazon.com.mx
- **Interfaz Amigable**: Frontend en Streamlit para uso sin código

## 🚀 Demo

El agente puede:
- ✅ Buscar cualquier producto en Amazon
- ✅ Extraer precios, fechas de entrega y características
- ✅ Analizar reseñas y especificaciones técnicas
- ✅ Comparar información de manera estructurada
- ✅ Adaptarse a instrucciones personalizadas

## 🛠️ Tecnologías

- **Backend**: FastAPI + Python 3.10+
- **Automatización**: Playwright (control de navegador)
- **IA**: OpenAI GPT-4o (análisis visual)
- **Frontend**: Streamlit
- **Gestión de dependencias**: uv (recomendado) o pip

## 📋 Requisitos Previos

- Python 3.10 o superior
- Cuenta de OpenAI con acceso a GPT-4o
- API Key de OpenAI

## 🔧 Instalación

### 1. Clonar el repositorio
```bash
git clone https://github.com/TU_USUARIO/personal-shopper-ia.git
cd personal-shopper-ia
```

### 2. Instalar dependencias

**Opción A: Con uv (recomendado)**
```bash
pip install uv
uv venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
uv pip install -r requirements.txt
```

**Opción B: Con pip tradicional**
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Instalar navegadores de Playwright
```bash
playwright install chromium
```

### 4. Configurar variables de entorno

Crea un archivo `.env` en la raíz del proyecto:
```env
OPENAI_API_KEY=tu_api_key_aqui
```

## 🎮 Uso

### Iniciar el Backend (FastAPI)
```bash
uv run uvicorn app.main:app --reload
# O con Python normal: uvicorn app.main:app --reload
```
El servidor estará en: http://127.0.0.1:8000

### Iniciar el Frontend (Streamlit)
En otra terminal:
```bash
uv run streamlit run app/frontend.py
# O: streamlit run app/frontend.py
```
La interfaz web se abrirá automáticamente en tu navegador.

### Flujo de Uso

1. Selecciona la tienda de Amazon (`.es`, `.com`, `.com.mx`)
2. Escribe el nombre del producto a buscar
3. Personaliza las instrucciones para el agente (opcional)
4. Haz clic en "🚀 Buscar y Analizar"
5. Espera mientras el agente navega y extrae información
6. Revisa el análisis generado por la IA

## 📁 Estructura del Proyecto
```
personal-shopper-ia/
├── app/
│   ├── agent.py          # Lógica del agente de navegación
│   ├── frontend.py       # Interfaz Streamlit
│   └── main.py           # API FastAPI
├── .env                  # Variables de entorno (no subir a Git)
├── requirements.txt      # Dependencias del proyecto
└── README.md            # Este archivo
```

## ⚙️ Cómo Funciona

1. **Navegación**: Playwright abre un navegador Chrome y navega a Amazon
2. **Búsqueda**: Introduce el término de búsqueda y maneja popups automáticamente
3. **Selección**: Hace clic en el primer producto disponible
4. **Captura**: Toma una captura de pantalla de la página del producto
5. **Análisis**: Envía la imagen a GPT-4o con instrucciones personalizadas
6. **Resultado**: Retorna información estructurada al usuario

## 🎨 Personalización

### Modificar Instrucciones de Análisis

Edita el campo de texto en la interfaz con instrucciones como:
```
1. Precio exacto en EUR y disponibilidad
2. Tiempo de envío más rápido
3. Principales características técnicas
4. Resumen de reseñas (positivas y negativas)
5. ¿Incluye garantía extendida?
```

El agente adaptará su análisis según tus necesidades.

## ⚠️ Limitaciones Conocidas

- **CAPTCHA**: Amazon puede mostrar CAPTCHAs si detecta automatización excesiva
- **Cambios en Amazon**: El HTML de Amazon cambia frecuentemente
- **Rate Limits**: OpenAI tiene límites de requests por minuto
- **Costos**: Cada análisis consume tokens de GPT-4o

## 🔐 Seguridad

- ⚠️ **Nunca subas tu archivo `.env` a Git**
- ⚠️ Mantén tu API key de OpenAI privada
- ⚠️ Usa este proyecto con fines educativos o personales

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add: nueva característica'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📝 Roadmap

- [ ] Soporte para más tiendas (eBay, MercadoLibre)
- [ ] Exportar resultados a CSV/JSON
- [ ] Comparación de múltiples productos
- [ ] Alertas de precio
- [ ] Integración con Gemini/Claude para reducir costos


⚡ **Tip**: Usa este agente con moderación para evitar ser bloqueado por Amazon