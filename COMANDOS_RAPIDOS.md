# ⚡ Comandos Rápidos - Deploy Backend

## 🚀 PUBLICAR NO GITHUB (PRIMEIRA VEZ)

**Na pasta `backend/`:**

```bash
# 1. Inicializar Git
git init

# 2. Adicionar arquivos
git add .

# 3. Commit inicial
git commit -m "Backend SoundPulse - Pronto para deploy"

# 4. Conectar ao GitHub (MUDE SEU-USUARIO!)
git remote add origin https://github.com/SEU-USUARIO/soundpulse-backend.git

# 5. Push
git branch -M main
git push -u origin main
```

**✅ Pronto! Código no GitHub**

---

## 🔄 ATUALIZAR CÓDIGO (Depois da primeira vez)

```bash
# 1. Ver mudanças
git status

# 2. Adicionar tudo
git add .

# 3. Commit
git commit -m "Descrição da mudança"

# 4. Push
git push
```

**✅ Render faz deploy automático!**

---

## 🧪 TESTAR LOCALMENTE

```bash
# Rodar servidor
python app.py

# Testar no navegador:
# http://localhost:5000/api/health
```

---

## 🌐 APÓS DEPLOY NO RENDER

**URL do backend:**
```
https://SEU-APP.onrender.com
```

**Testar:**
```bash
# Health check
curl https://SEU-APP.onrender.com/api/health

# Busca
curl "https://SEU-APP.onrender.com/api/search?query=test&limit=5"
```

---

## 📝 CHECKLIST RÁPIDO

### Antes de fazer deploy:

- [ ] `requirements.txt` atualizado
- [ ] `.gitignore` configurado (não commitar `oauth.json`!)
- [ ] `app.py` sem erros
- [ ] Testado localmente

### Deploy:

- [ ] Código no GitHub
- [ ] Web Service criado no Render
- [ ] Build Command: `pip install -r requirements.txt`
- [ ] Start Command: `gunicorn app:app`

### Depois do deploy:

- [ ] `/api/health` funciona
- [ ] `/api/search` funciona
- [ ] URL atualizada no app Flutter (`app_config.dart`)
- [ ] App testado com backend online

---

## 🔗 LINKS ÚTEIS

- GitHub: https://github.com/SEU-USUARIO/soundpulse-backend
- Render Dashboard: https://dashboard.render.com/
- Logs: Ver no dashboard do Render

---

**🎯 TUDO PRONTO PARA PUBLICAR!**

