from flask import Flask, jsonify, request
from flask_cors import CORS
from ytmusicapi import YTMusic
import os
import json

app = Flask(__name__)
CORS(app)

# Inicializar YTMusic
ytmusic = None

def init_ytmusic():
    global ytmusic
    try:
        print("🔄 Inicializando YTMusic...")
        ytmusic = YTMusic()
        print("✅ YTMusic inicializado com sucesso!")
        
        # Testar conexão
        try:
            test = ytmusic.search("test", limit=1)
            print(f"✅ Teste de busca OK: {len(test)} resultados")
        except Exception as test_error:
            print(f"⚠️ Aviso: Teste de busca falhou: {test_error}")
            
    except Exception as e:
        print(f"❌ ERRO CRÍTICO ao inicializar YTMusic: {e}")
        import traceback
        traceback.print_exc()
        # Tentar novamente
        try:
            ytmusic = YTMusic()
        except:
            ytmusic = None

init_ytmusic()

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'ok', 'authenticated': os.path.exists('oauth.json')})

@app.route('/api/search', methods=['GET'])
def search():
    try:
        # Verificar se ytmusic está inicializado
        if ytmusic is None:
            print("❌ YTMusic não inicializado!")
            return jsonify({'error': 'Service not initialized'}), 503
            
        query = request.args.get('query', '')
        filter_type = request.args.get('filter', None)
        limit = int(request.args.get('limit', 20))
        
        print(f"🔍 Recebida busca: query='{query}', filter='{filter_type}', limit={limit}")
        
        if not query:
            return jsonify({'error': 'Query parameter is required'}), 400
        
        # Limitar busca curta demais
        if len(query) < 2:
            return jsonify({'results': []})
        
        print(f"📡 Chamando ytmusic.search()...")
        results = ytmusic.search(query, filter=filter_type, limit=limit)
        print(f"✅ Busca retornou {len(results)} resultados")
        return jsonify({'results': results})
    except Exception as e:
        print(f"❌ ERRO na busca: {type(e).__name__}: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e), 'type': type(e).__name__}), 500

@app.route('/api/search/suggestions', methods=['GET'])
def search_suggestions():
    try:
        query = request.args.get('query', '')
        if not query:
            return jsonify({'suggestions': []})
        
        suggestions = ytmusic.get_search_suggestions(query)
        return jsonify({'suggestions': suggestions})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/song/<video_id>', methods=['GET'])
def get_song(video_id):
    try:
        song = ytmusic.get_song(video_id)
        return jsonify(song)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/artist/<browse_id>', methods=['GET'])
def get_artist(browse_id):
    try:
        artist = ytmusic.get_artist(browse_id)
        return jsonify(artist)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/album/<browse_id>', methods=['GET'])
def get_album(browse_id):
    try:
        album = ytmusic.get_album(browse_id)
        return jsonify(album)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/playlist/<playlist_id>', methods=['GET'])
def get_playlist(playlist_id):
    try:
        limit = int(request.args.get('limit', 100))
        playlist = ytmusic.get_playlist(playlist_id, limit=limit)
        return jsonify(playlist)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/watch-playlist/<video_id>', methods=['GET'])
def get_watch_playlist(video_id):
    try:
        limit = int(request.args.get('limit', 25))
        watch_playlist = ytmusic.get_watch_playlist(video_id, limit=limit)
        return jsonify(watch_playlist)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/lyrics/<browse_id>', methods=['GET'])
def get_lyrics(browse_id):
    try:
        lyrics = ytmusic.get_lyrics(browse_id)
        return jsonify(lyrics)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/home', methods=['GET'])
def get_home():
    try:
        home = ytmusic.get_home(limit=10)
        return jsonify(home)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/charts', methods=['GET'])
def get_charts():
    try:
        country = request.args.get('country', 'ZZ')
        charts = ytmusic.get_charts(country=country)
        return jsonify(charts)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/library/playlists', methods=['GET'])
def get_library_playlists():
    try:
        if not os.path.exists('oauth.json'):
            return jsonify({'error': 'Authentication required'}), 401
        
        playlists = ytmusic.get_library_playlists(limit=25)
        return jsonify({'playlists': playlists})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/library/songs', methods=['GET'])
def get_library_songs():
    try:
        if not os.path.exists('oauth.json'):
            return jsonify({'error': 'Authentication required'}), 401
        
        limit = int(request.args.get('limit', 25))
        songs = ytmusic.get_library_songs(limit=limit)
        return jsonify({'songs': songs})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/library/albums', methods=['GET'])
def get_library_albums():
    try:
        if not os.path.exists('oauth.json'):
            return jsonify({'error': 'Authentication required'}), 401
        
        limit = int(request.args.get('limit', 25))
        albums = ytmusic.get_library_albums(limit=limit)
        return jsonify({'albums': albums})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/library/artists', methods=['GET'])
def get_library_artists():
    try:
        if not os.path.exists('oauth.json'):
            return jsonify({'error': 'Authentication required'}), 401
        
        limit = int(request.args.get('limit', 25))
        artists = ytmusic.get_library_artists(limit=limit)
        return jsonify({'artists': artists})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/mood-categories', methods=['GET'])
def get_mood_categories():
    try:
        categories = ytmusic.get_mood_categories()
        return jsonify(categories)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/mood-playlists', methods=['GET'])
def get_mood_playlists():
    try:
        params = request.args.get('params')
        if not params:
            return jsonify({'error': 'Params required'}), 400
        
        playlists = ytmusic.get_mood_playlists(params)
        return jsonify(playlists)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/recommendations/<video_id>', methods=['GET'])
def get_recommendations(video_id):
    try:
        print(f"🎵 Obtendo recomendações para: {video_id}")
        limit = int(request.args.get('limit', 20))
        
        # Get watch playlist (related songs)
        watch_playlist = ytmusic.get_watch_playlist(video_id, limit=limit)
        
        # Extract tracks from response
        tracks = watch_playlist.get('tracks', [])
        
        print(f"✅ {len(tracks)} recomendações encontradas")
        return jsonify({'recommendations': tracks})
    except Exception as e:
        print(f"❌ Erro ao obter recomendações: {type(e).__name__}: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/songs/batch', methods=['POST'])
def get_songs_batch():
    try:
        data = request.get_json()
        video_ids = data.get('videoIds', [])
        
        if not video_ids:
            return jsonify({'error': 'videoIds required'}), 400
        
        print(f"🎵 Obtendo {len(video_ids)} músicas em lote")
        
        songs = []
        for video_id in video_ids:
            try:
                song = ytmusic.get_song(video_id)
                songs.append(song)
            except Exception as e:
                print(f"❌ Erro ao obter música {video_id}: {str(e)}")
                continue
        
        print(f"✅ {len(songs)} músicas obtidas com sucesso")
        return jsonify({'songs': songs})
    except Exception as e:
        print(f"❌ Erro no lote: {type(e).__name__}: {str(e)}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    import os
    # Use debug apenas em desenvolvimento
    debug_mode = os.environ.get('FLASK_ENV') != 'production'
    port = int(os.environ.get('PORT', 5000))
    
    app.run(host='0.0.0.0', port=port, debug=debug_mode)

