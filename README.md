# 🎵 SoundPulse Backend

Backend API para o app SoundPulse - Player de música com integração ao YouTube Music.

## 🔧 Tecnologias

- **Python 3.10+**
- **Flask** - Framework web
- **ytmusicapi** - API do YouTube Music
- **Flask-CORS** - Cross-Origin Resource Sharing

## 📋 Pré-requisitos

- Python 3.10 ou superior
- pip (gerenciador de pacotes Python)

## 🚀 Instalação Local

### 1. Clonar o repositório

```bash
git clone https://github.com/SEU-USUARIO/soundpulse-backend.git
cd soundpulse-backend
```

### 2. Criar ambiente virtual

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Executar servidor

```bash
python app.py
```

Servidor rodará em: `http://localhost:5000`

## 📡 Endpoints da API

### Health Check
```
GET /api/health
```
Retorna status da API.

### Buscar Músicas
```
GET /api/search?query=TERMO&limit=20&filter=songs
```
Busca músicas, álbuns, artistas ou playlists.

**Parâmetros:**
- `query` (obrigatório): Termo de busca
- `limit` (opcional): Número de resultados (padrão: 20)
- `filter` (opcional): songs, albums, artists, playlists

### Obter Música
```
GET /api/song/<video_id>
```
Retorna detalhes de uma música específica.

### Obter Álbum
```
GET /api/album/<browse_id>
```
Retorna detalhes de um álbum.

### Obter Artista
```
GET /api/artist/<browse_id>
```
Retorna detalhes de um artista.

### Obter Playlist
```
GET /api/playlist/<browse_id>?limit=100
```
Retorna músicas de uma playlist.

### Recomendações
```
GET /api/recommendations/<video_id>?limit=20
```
Retorna músicas relacionadas.

### Músicas em Lote
```
POST /api/songs/batch
Content-Type: application/json

{
  "videoIds": ["id1", "id2", "id3"]
}
```
Retorna detalhes de múltiplas músicas.

## 🌐 Deploy

### Render.com (Recomendado)

1. **Criar conta:** https://render.com
2. **New Web Service**
3. **Conectar repositório GitHub**
4. **Configurar:**
   - Environment: Python 3
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
5. **Deploy!**

URL gerada: `https://seu-app.onrender.com`

### Railway.app

```bash
# Instalar CLI
npm install -g @railway/cli

# Deploy
railway login
railway init
railway up
```

### Variáveis de Ambiente

Para produção, configure:

```env
FLASK_ENV=production
PORT=5000
```

## 🔒 Segurança

- ✅ CORS habilitado
- ✅ Modo público (sem autenticação)
- ⚠️ Para produção: desabilite `debug=True`

## 📝 Notas

- API usa YTMusic em **modo público**
- Não requer autenticação OAuth
- Perfeito para apps de terceiros

## 🐛 Troubleshooting

**Erro: "No module named 'ytmusicapi'"**
```bash
pip install -r requirements.txt
```

**Erro: "Port already in use"**
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:5000 | xargs kill -9
```

**Erro: CORS**
```python
# Já configurado em app.py
CORS(app)
```

## 📄 Licença

Este projeto é para uso educacional.

## 👨‍💻 Autor

Nicolas - SoundPulse App

## 🔗 Links

- App Flutter: [Repositório do App]
- Documentação ytmusicapi: https://ytmusicapi.readthedocs.io/
