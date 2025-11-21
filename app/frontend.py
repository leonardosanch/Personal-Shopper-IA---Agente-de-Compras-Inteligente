import streamlit as st
import requests

st.set_page_config(page_title="Agente de Compras AI", page_icon="🛒", layout="wide")

st.title("🛒 Personal Shopper IA (Modo Flexible)")

# Dividimos la pantalla: Izquierda (Controles), Derecha (Resultados)
col_izq, col_der = st.columns([1, 1])

with col_izq:
    st.subheader("1. Configuración de Búsqueda")
    store = st.selectbox("Tienda:", ["https://www.amazon.es", "https://www.amazon.com.mx", "https://www.amazon.com"])
    product = st.text_input("Producto:", placeholder="Ej: Macbook Air M2")
    
    st.markdown("---")
    st.subheader("2. ¿Qué quieres saber?")
    
    # Aquí está la clave: Texto editable con valor por defecto
    default_questions = """1. Precio exacto y moneda.
2. Fecha de entrega más rápida.
3. Resumen de las 3 características principales.
4. ¿Qué dicen las reseñas negativas? (Busca en la parte inferior).
5. Extrae la tabla de especificaciones técnicas si la ves."""
    
    user_questions = st.text_area(
        "Edita las instrucciones para el Agente:", 
        value=default_questions,
        height=200
    )
    
    run_btn = st.button("🚀 Buscar y Analizar", type="primary", use_container_width=True)

with col_der:
    st.subheader("3. Resultados del Agente")
    
    if run_btn:
        if not product:
            st.warning("⚠️ Por favor escribe un producto.")
        else:
            status_placeholder = st.empty()
            status_placeholder.info(f"🕵️‍♂️ Entrando a {store} y buscando '{product}'...")
            
            try:
                # Enviamos TODO al backend, incluidas tus preguntas personalizadas
                response = requests.post(
                    "http://127.0.0.1:8000/shop",
                    json={
                        "store_url": store, 
                        "product_name": product,
                        "custom_instructions": user_questions
                    }
                )
                
                if response.status_code == 200:
                    data = response.json()
                    if data.get("status") == "Error":
                        status_placeholder.error(data["mensaje"])
                    else:
                        status_placeholder.success("¡Análisis completado!")
                        st.markdown("### 📝 Informe Generado")
                        st.markdown(data["analisis_agente"])
                        
                        with st.expander("Ver datos técnicos (JSON)"):
                            st.json(data)
                else:
                    status_placeholder.error(f"Error del servidor: {response.status_code}")
            except Exception as e:
                status_placeholder.error(f"Error de conexión: {e}")