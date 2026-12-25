# Tribunal de Natal da IA

Aplicativo Streamlit em português que usa o Gemini para dar um veredito natalino sobre o ano de 2026.

## Executar localmente

```bash
python -m venv .venv
source .venv/bin/activate  # No Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

Configure `GEMINI_API_KEY` nos Secrets do Streamlit ou informe sua chave no próprio aplicativo para testar.
