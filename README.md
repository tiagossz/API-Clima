# API de Localização / Tempo

Script Python para consultar o clima (WeatherAPI) de uma cidade via entrada do usuário.

## Instalação

```bash
python -m venv venv
source venv/bin/activate  # Linux / macOS
venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

## Uso

1. Coloque sua chave da WeatherAPI em variável de ambiente `WEATHERAPI_KEY` ou modifique `api.py` com sua chave (não commit o segredo).
2. Execute:

```bash
python api.py
```

3. Informe uma cidade (ex: `São Paulo`) e veja resultado.

## Nota de segurança
Nunca adicione chaves de API diretamente no repositório. Use `.env` ou variáveis de ambiente e incluia `.env` no `.gitignore`.
