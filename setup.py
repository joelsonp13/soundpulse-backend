#!/usr/bin/env python3
"""
Script para configurar autenticação OAuth do YouTube Music
Execute este script para configurar a autenticação
"""

from ytmusicapi import setup_oauth

def main():
    print("=" * 50)
    print("Configuração de Autenticação OAuth - YouTube Music")
    print("=" * 50)
    print("\nEste script irá configurar a autenticação OAuth.")
    print("Você será direcionado para fazer login no YouTube Music.")
    print("\nApós completar a autenticação, um arquivo 'oauth.json' será criado.")
    print("\n" + "=" * 50)
    
    try:
        setup_oauth(filepath='oauth.json', open_browser=True)
        print("\n✓ Autenticação configurada com sucesso!")
        print("✓ Arquivo 'oauth.json' criado.")
        print("\nAgora você pode usar todas as funcionalidades da API.")
    except Exception as e:
        print(f"\n✗ Erro durante a autenticação: {e}")
        print("\nVocê ainda pode usar o app sem autenticação,")
        print("mas algumas funcionalidades estarão limitadas.")

if __name__ == "__main__":
    main()

