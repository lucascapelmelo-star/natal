import streamlit as st
from openai import OpenAI

# Configuração da página
st.set_page_config(page_title="Veredito do Polo Norte 2026", page_icon="🎅", layout="centered")

# Visual natalino
st.markdown(
    """
    <style>
    .stApp {
        background:
            radial-gradient(ellipse at 50% 0%, rgba(22, 91, 51, 0.42), transparent 55%),
            #0E1117;
    }
    .block-container {
        max-width: 760px;
        padding-top: 2.5rem;
        padding-bottom: 3rem;
    }
    #MainMenu, footer, header,
    .viewerBadge_container__1QSob,
    .viewerBadge_link__1S137,
    [data-testid="manage-app-button"],
    [data-testid="stToolbar"] {
        display: none !important;
    }
    .holiday-banner {
        padding: 1rem 1.25rem;
        margin: 0 auto 1.5rem;
        border: 1px solid rgba(244, 208, 111, 0.55);
        border-radius: 18px;
        background: linear-gradient(120deg, rgba(115, 24, 32, 0.88), rgba(22, 91, 51, 0.88));
        color: #FFE8A3;
        text-align: center;
        font-size: 1rem;
        letter-spacing: 0.04em;
        box-shadow: 0 10px 35px rgba(0, 0, 0, 0.22);
    }
    h1, h2, h3 {
        color: #FFF7E5 !important;
    }
    h1 {
        text-align: center;
        text-shadow: 0 2px 18px rgba(212, 36, 38, 0.35);
    }
    [data-testid="stForm"] {
        padding: 1.4rem 1.5rem 1rem;
        border: 1px solid rgba(244, 208, 111, 0.35);
        border-radius: 18px;
        background: rgba(22, 91, 51, 0.22);
        box-shadow: 0 14px 38px rgba(0, 0, 0, 0.22);
    }
    [data-testid="stTextInput"] label {
        color: #F7EBD0 !important;
        font-weight: 600;
    }
    [data-testid="stTextInput"] input {
        border-radius: 10px;
        border-color: rgba(244, 208, 111, 0.4);
        background-color: rgba(14, 17, 23, 0.82);
    }
    [data-testid="stFormSubmitButton"] button {
        width: 100%;
        min-height: 3rem;
        border: 0;
        border-radius: 12px;
        background: linear-gradient(100deg, #B91F2A, #D42426 55%, #B91F2A);
        color: white;
        font-size: 1.05rem;
        font-weight: 700;
        box-shadow: 0 6px 20px rgba(212, 36, 38, 0.3);
        transition: transform 150ms ease, box-shadow 150ms ease;
    }
    [data-testid="stFormSubmitButton"] button:hover {
        color: white;
        transform: translateY(-2px);
        box-shadow: 0 9px 24px rgba(212, 36, 38, 0.42);
    }
    [data-testid="stMarkdownContainer"] hr {
        border-color: rgba(244, 208, 111, 0.38);
    }
    [data-testid="stCaptionContainer"] {
        text-align: center;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Neve
st.snow()

# Título e introdução
st.markdown('<div class="holiday-banner">✨ ❄️ &nbsp; EDIÇÃO ESPECIAL DE NATAL 2026 &nbsp; ❄️ ✨</div>', unsafe_allow_html=True)
st.title("🎅 Tribunal de Natal da IA")
st.subheader("Descubra se em 2026 você merece presente ou carvão!")
st.write("Conte 3 coisas que você fez esse ano e a IA oficial do Polo Norte vai dar o seu veredito.")
st.info("🔒 **Privacidade:** Nenhum dado é salvo ou enviado para mim. O texto vai direto para a IA gerar seu veredito e some assim que você fecha a página!")

# A chave da API deve ser configurada nos Secrets do Streamlit como NVIDIA_API_KEY
api_key = st.secrets.get("NVIDIA_API_KEY")

# Formulário para a pessoa preencher
with st.form("veredito_form"):
    nome = st.text_input("Seu nome:")
    feito1 = st.text_input("1. Algo bom que você fez em 2026:")
    feito2 = st.text_input("2. Uma gafe ou vacilo que você cometeu:")
    feito3 = st.text_input("3. Um objetivo que você cumpriu (ou procrastinou):")

    enviado = st.form_submit_button("🎁 ⚖️ Julgar meu 2026! 🎄")

# Lógica da IA usando NVIDIA NIM
if enviado:
    if not api_key:
        st.error("Ops! Falta configurar a chave da API da NVIDIA.")
    elif not nome or not (feito1 or feito2 or feito3):
        st.warning("Preencha pelo menos seu nome e uma ação para o julgamento!")
    else:
        with st.spinner("Os elfos estão analisando sua ficha... 📜"):
            try:
                # Conectando no endpoint da NVIDIA
                client = OpenAI(
                    base_url="https://integrate.api.nvidia.com/v1",
                    api_key=api_key
                )

                prompt = f"""
                Você é o 'Juiz de Natal do Polo Norte', uma IA bem-humorada e sarcástica na medida certa.
                Analise o ano de 2026 de {nome} com base nesses 3 fatos:
                - Algo bom: {feito1}
                - Vacilo: {feito2}
                - Objetivo/Procrastinação: {feito3}

                Responda em português do Brasil e EXATAMENTE neste formato (usando markdown):
                ### 📊 Nota de Comportamento: [X]%
                ### 🎁 Veredito: [Presente / Carvão / Meia furada / Etc.]
                **Justificativa Oficial:** [Escreva um parágrafo curto, engraçado e criativo analisando os fatos]
                """

                response = client.chat.completions.create(
                    model="qwen/qwen4-35b-a3b",
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.7,
                    max_tokens=400
                )

                msg = response.choices[0].message
                resultado = (
                    msg.content
                    or getattr(msg, "reasoning_content", None)
                    or "Os elfos se enrolaram no papel de presente! Tente clicar novamente."
                )

                st.success("Julgamento concluído!")
                st.markdown("---")
                st.markdown(resultado)
                st.markdown("---")
                st.caption("Tire um print e poste nos Stories me marcando! 🎄")

            except Exception as e:
                error_details = getattr(e, "body", None)
                if error_details is None and getattr(e, "response", None) is not None:
                    error_details = e.response.text

                error_message = f"Erro ao consultar os elfos: {e}"
                if error_details:
                    error_message += f"\nDetalhes da API: {error_details}"
                st.error(error_message)

st.caption("Feito por Lucas Capel 🎄")
