# 🚀 Guia de Deploy - SoundPulse Backend

## 📋 Pré-requisitos

- Conta no serviço de hospedagem (Railway, Render, etc.)
- Git instalado
- Código do backend funcionando localmente

---

## 🌐 OPÇÃO 1: Railway.app (RECOMENDADO)

### Vantagens:
- ✅ Gratuito (500 horas/mês)
- ✅ Deploy automático via Git
- ✅ SSL/HTTPS automático
- ✅ Fácil configuração

### Passos:

1. **Criar conta em https://railway.app**

2. **Instalar Railway CLI:**
```bash
npm install -g @railway/cli
```

3. **No diretório backend/, execute:**
```bash
# Login
railway login

# Criar projeto
railway init

# Deploy
railway up

# Ver logs
railway logs
```

4. **Obter a URL:**
```bash
railway domain
```
Você receberá algo como: `https://soundpulse-backend-production.up.railway.app`

5. **Configurar variáveis de ambiente (opcional):**
```bash
railway variables set FLASK_ENV=production
```

---

## 🌐 OPÇÃO 2: Render.com

### Vantagens:
- ✅ Gratuito
- ✅ SSL automático
- ⚠️ Dorme após 15min inativo (demora 30s para acordar)

### Passos:

1. **Criar conta em https://render.com**

2. **New → Web Service**

3. **Conectar repositório GitHub** (faça push do código antes)

4. **Configurações:**
   - **Environment:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Port:** `5000`

5. **Deploy automático!**

URL gerada: `https://soundpulse-backend.onrender.com`

---

## 🌐 OPÇÃO 3: PythonAnywhere

### Vantagens:
- ✅ Gratuito (500MB)
- ✅ Sempre ativo
- ⚠️ Configuração manual

### Passos:

1. **Criar conta em https://www.pythonanywhere.com**

2. **Upload dos arquivos:**
   - Files → Upload → selecione todos os arquivos do backend

3. **Instalar dependências:**
```bash
# No console Bash do PythonAnywhere
pip install --user -r requirements.txt
```

4. **Configurar Web App:**
   - Web → Add new web app
   - Flask
   - Python 3.10
   - Path: `/home/seuusuario/app.py`

5. **WSGI Configuration:**
Edite o arquivo WSGI e cole:
```python
import sys
path = '/home/seuusuario'
if path not in sys.path:
    sys.path.append(path)

from app import app as application
```

6. **Reload** → URL: `https://seuusuario.pythonanywhere.com`

---

## 📱 Atualizar o App Flutter

Depois de fazer deploy, atualize o IP no Flutter:

**Arquivo:** `soundpulseapp/lib/services/api_service.dart`

```dart
static const String baseUrl = 'https://SEU-DOMINIO-AQUI/api';
```

Exemplos:
```dart
// Railway
static const String baseUrl = 'https://soundpulse-backend-production.up.railway.app/api';

// Render
static const String baseUrl = 'https://soundpulse-backend.onrender.com/api';

// PythonAnywhere
static const String baseUrl = 'https://seuusuario.pythonanywhere.com/api';
```

---

## 🔒 Segurança para Produção

### 1. Remover Debug Mode

No `app.py`, mude:
```python
if __name__ == '__main__':
    # PRODUÇÃO - NÃO use debug=True
    app.run(host='0.0.0.0', port=5000, debug=False)
```

### 2. Configurar CORS Específico

Depois de publicar o app, limite CORS ao domínio do app:
```python
# app.py
CORS(app, resources={
    r"/api/*": {
        "origins": ["https://play.google.com"]  # Apenas Google Play
    }
})
```

### 3. Rate Limiting (Evitar abuso)

Instale:
```bash
pip install Flask-Limiter
```

No `app.py`:
```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

@app.route('/api/search', methods=['GET'])
@limiter.limit("10 per minute")  # Máximo 10 buscas por minuto
def search():
    # ...
```

---

## 🧪 Testar Backend em Produção

Após deploy, teste no navegador:

```
https://SEU-DOMINIO/api/health
```

Deve retornar:
```json
{
  "status": "ok",
  "authenticated": false
}
```

Teste busca:
```
https://SEU-DOMINIO/api/search?query=test&limit=5
```

---

## 📊 Monitoramento

### Railway:
```bash
railway logs
railway status
```

### Render:
- Dashboard → Logs em tempo real

### PythonAnywhere:
- Web → Log files

---

## ⚠️ Problemas Comuns

**1. "Application failed to start"**
- Verifique `requirements.txt`
- Verifique `Procfile`
- Veja logs do servidor

**2. "CORS error" no app**
- Verifique configuração CORS
- Certifique-se que `flask-cors` está instalado

**3. "503 Service Unavailable" (Render)**
- Normal se está "dormindo"
- Aguarde 30s que ele acorda

**4. "ytmusicapi 403 Forbidden"**
- Use modo público (sem OAuth)
- Remova `oauth.json` do deploy

---

## 💡 Dica Final

Para desenvolvimento:
- Use Railway (mais rápido)

Para produção séria:
- Use serviço pago (Heroku $7/mês, DigitalOcean $6/mês)
- Melhor uptime
- Sem sleep
- Mais confiável

