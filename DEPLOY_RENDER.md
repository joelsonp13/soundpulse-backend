# 🚀 Deploy no Render.com - Passo a Passo

## ✅ Pré-requisitos

- [x] Conta no GitHub
- [x] Conta no Render.com (criar em: https://render.com)
- [x] Código do backend pronto

---

## 📋 PASSO A PASSO COMPLETO

### **1️⃣ Preparar Repositório GitHub**

#### A. Criar repositório no GitHub:

1. Acesse: https://github.com/new
2. **Nome:** `soundpulse-backend`
3. **Descrição:** "Backend API para SoundPulse - Music Player"
4. **Visibilidade:** Public ou Private (funciona nos dois)
5. Clique em **"Create repository"**

#### B. Fazer upload do código:

**No terminal (na pasta `backend/`):**

```bash
cd C:\Users\Nicolas\Documents\soundpulseapp\backend

# Inicializar Git
git init

# Adicionar arquivos
git add .

# Commit
git commit -m "Initial commit - SoundPulse Backend"

# Adicionar repositório remoto (mude SEU-USUARIO)
git remote add origin https://github.com/SEU-USUARIO/soundpulse-backend.git

# Push para GitHub
git branch -M main
git push -u origin main
```

**OU use GitHub Desktop:**
1. Abra GitHub Desktop
2. File → Add Local Repository
3. Escolha a pasta `backend/`
4. Publish repository

---

### **2️⃣ Deploy no Render**

#### A. Acessar Render:

1. Acesse: https://render.com
2. Faça login (pode usar conta do GitHub)

#### B. Criar Web Service:

1. Clique em **"New +"** (canto superior direito)
2. Selecione **"Web Service"**

#### C. Conectar Repositório:

1. Clique em **"Connect GitHub"** (se primeiro uso)
2. Autorize o Render a acessar seus repositórios
3. Encontre **"soundpulse-backend"** na lista
4. Clique em **"Connect"**

#### D. Configurar Service:

**Preencha os campos:**

```
Name: soundpulse-backend
    (ou qualquer nome que quiser)

Region: Oregon (US West)
    (escolha o mais próximo do Brasil)

Branch: main
    (branch padrão)

Runtime: Python 3
    (será detectado automaticamente)

Build Command:
    pip install -r requirements.txt

Start Command:
    gunicorn app:app
```

**Plan:**
```
Free
    ✅ Grátis
    ⚠️ Dorme após 15 min inativo
    ⚠️ 750 horas/mês
```

OU

```
Starter ($7/mês)
    ✅ Sempre ativo
    ✅ Ilimitado
    ✅ Mais rápido
```

#### E. Environment Variables (opcional):

Clique em **"Advanced"** e adicione:

```
FLASK_ENV = production
PORT = 10000
```

#### F. Deploy!

1. Clique em **"Create Web Service"**
2. Aguarde 2-5 minutos
3. ✅ Deploy concluído!

---

### **3️⃣ Obter URL**

Após o deploy, você verá:

```
Your service is live at:
https://soundpulse-backend.onrender.com
```

**Copie essa URL!**

---

### **4️⃣ Testar Backend**

**No navegador, teste:**

```
https://soundpulse-backend.onrender.com/api/health
```

**Deve retornar:**
```json
{
  "status": "ok",
  "authenticated": false
}
```

**Testar busca:**
```
https://soundpulse-backend.onrender.com/api/search?query=coldplay&limit=5
```

---

### **5️⃣ Atualizar App Flutter**

**Arquivo:** `soundpulseapp/lib/config/app_config.dart`

```dart
case 'production':
  // Mude para a URL do Render!
  return 'https://soundpulse-backend.onrender.com/api';
```

**Testar:**
```bash
# Testar com backend online
flutter run --dart-define=ENVIRONMENT=production

# Se funcionar, fazer build
flutter build appbundle --release --dart-define=ENVIRONMENT=production
```

---

## 🔄 Fazer Updates (Depois do Deploy)

**Sempre que mudar o código backend:**

```bash
cd backend

# 1. Commit mudanças
git add .
git commit -m "Descrição da mudança"

# 2. Push para GitHub
git push origin main

# 3. Render faz deploy automático!
# Aguarde 2-3 minutos
```

---

## 📊 Monitorar

**Dashboard do Render:**
- Logs em tempo real
- Uso de CPU/Memória
- Status do deploy

**Acesse:** https://dashboard.render.com/

---

## 🐛 Problemas Comuns

### **"Application failed to start"**

**Causa:** Erro no código ou dependências

**Solução:**
1. Veja os logs no dashboard
2. Verifique `requirements.txt`
3. Teste localmente: `python app.py`

### **"503 Service Unavailable" (Free tier)**

**Causa:** Serviço dormindo (15 min inativo)

**Solução:**
1. Normal no plano Free
2. Aguarde 30-60s que ele acorda
3. Ou mude para plano Starter ($7/mês)

### **CORS Error no app**

**Causa:** URL não configurada

**Solução:**
```python
# backend/app.py
CORS(app)  # Já está configurado!
```

---

## ✅ Checklist Final

Deploy completo quando:

- [ ] Repositório GitHub criado
- [ ] Código commitado e pushed
- [ ] Web Service criado no Render
- [ ] Deploy concluído com sucesso
- [ ] `/api/health` retorna JSON
- [ ] `/api/search` funciona
- [ ] URL atualizada no app Flutter
- [ ] App testado com backend online

---

## 💰 Custos

**Free Tier:**
- ✅ $0/mês
- ✅ 750 horas grátis/mês
- ⚠️ Dorme após 15 min
- ✅ Perfeito para testes

**Starter:**
- 💵 $7/mês
- ✅ Sempre ativo
- ✅ Sem limite de horas
- ✅ Recomendado para produção

---

## 🎯 Próximos Passos

Após deploy:

1. ✅ Testar todas as funcionalidades
2. ✅ Atualizar app Flutter com URL de produção
3. ✅ Fazer build final: `flutter build appbundle --release --dart-define=ENVIRONMENT=production`
4. ✅ Publicar no Google Play!

---

**🚀 BACKEND PRONTO PARA PRODUÇÃO!**

