import streamlit as st
from google import genai

# Configuração da página
st.set_page_config(page_title="Veredito do Polo Norte 2026", page_icon="🎅", layout="centered")

# Efeito de neve logo ao abrir
st.snow()

# Título e introdução
st.title("🎅 Tribunal de Natal da IA")
st.subheader("Descubra se em 2026 você merece presente ou carvão!")
st.write("Conte 3 coisas que você fez esse ano e a IA oficial do Polo Norte vai dar o seu veredito.")

# Configuração da API Key (no Streamlit Cloud você coloca nos Secrets)
api_key = st.secrets.get("GEMINI_API_KEY") or st.text_input("Cole sua API Key do Gemini (para testar):", type="password")

# Formulário para a pessoa preencher
with st.form("veredito_form"):
    nome = st.text_input("Seu nome:")
    feito1 = st.text_input("1. Algo bom que você fez em 2026:")
    feito2 = st.text_input("2. Uma gafe ou vacilo que você cometeu:")
    feito3 = st.text_input("3. Um objetivo que você cumpriu (ou procrastinou):")

    enviado = st.form_submit_button("⚖️ Julgar meu 2026!")

# Lógica da IA
if enviado:
    if not api_key:
        st.error("Ops! Falta configurar a chave da API.")
    elif not nome or not (feito1 or feito2 or feito3):
        st.warning("Preencha pelo menos seu nome e uma ação para o julgamento!")
    else:
        with st.spinner("Os elfos estão analisando sua ficha... 📜"):
            try:
                client = genai.Client(api_key=api_key)

                prompt = f"""
                Você é o 'Juiz de Natal do Polo Norte', uma IA bem-humorada e sarcástica na medida certa.
                Analise o ano de 2026 de {nome} com base nesses 3 fatos:
                - Algo bom: {feito1}
                - Vacilo: {feito2}
                - Objetivo/Procrastinação: {feito3}

                Responda EXATAMENTE neste formato (usando markdown):
                ### 📊 Nota de Comportamento: [X]%
                ### 🎁 Veredito: [Presente / Carvão / Meia furada / Etc.]
                **Justificativa Oficial:** [Escreva um parágrafo curto, engraçado e criativo analisando os fatos]
                """

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )

                st.success("Julgamento concluído!")
                st.markdown("---")
                st.markdown(response.text)
                st.markdown("---")
                st.caption("Tire um print e poste nos Stories me marcando! 🎄")

            except Exception as e:
                st.error(f"Erro ao consultar os elfos: {e}")
