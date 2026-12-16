#!/usr/bin/env python3
"""Genera con ElevenLabs los audios de la voz guiada (voz «Danna») a partir de tools/frases.json.

Uso (en tu computador, con la clave solo en tu terminal; nunca en el repositorio):
    (opcional) export ELEVENLABS_API_KEY="tu_clave"   # si no la defines, el script te la pide con la escritura oculta
    python3 tools/generar-audios.py es            # solo español (lo recomendado para empezar)
    python3 tools/generar-audios.py es en fr      # varios idiomas
    python3 tools/generar-audios.py es --prueba   # solo 3 frases, para escuchar la voz antes de gastar créditos

No necesita instalar nada (usa solo la biblioteca estándar de Python 3).
Crea audio/<idioma>/<id>.mp3 y audio/index.json. Si un audio ya existe, no lo vuelve a pedir.
Después súbelos con:  git add audio && git commit -m "Audios de la voz guiada" && git push
Si falta algún audio, la app usa la voz del navegador para esa frase."""
import hashlib, json, os, pathlib, sys, time, urllib.request, urllib.error

RAIZ = pathlib.Path(__file__).resolve().parent.parent
VOZ = os.environ.get('ELEVENLABS_VOICE_ID', 'fQliGXtt7iUiCv49UhpV')   # Danna
MODELO = os.environ.get('ELEVENLABS_MODEL', 'eleven_multilingual_v2')
FORMATO = 'mp3_44100_128'

def pedir(texto, clave):
    url = 'https://api.elevenlabs.io/v1/text-to-speech/%s?output_format=%s' % (VOZ, FORMATO)
    cuerpo = json.dumps({
        'text': texto, 'model_id': MODELO,
        'seed': int(os.environ.get('ELEVENLABS_SEED', '42')),   # misma semilla en todas las frases: tono más parejo
        'voice_settings': {
            'stability': float(os.environ.get('ELEVENLABS_STABILITY', '0.9')),   # más alto = más uniforme entre frases
            'similarity_boost': float(os.environ.get('ELEVENLABS_SIMILARITY', '0.8')),
            'style': 0.0, 'use_speaker_boost': True,
            'speed': float(os.environ.get('ELEVENLABS_SPEED', '0.95')),
        },
    }).encode('utf-8')
    req = urllib.request.Request(url, data=cuerpo, method='POST', headers={
        'xi-api-key': clave, 'Content-Type': 'application/json', 'Accept': 'audio/mpeg'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()

def explicar(e):
    cuerpo = ''
    try: cuerpo = e.read().decode('utf-8', 'replace')[:300]
    except Exception: pass
    pistas = {401: 'La clave no es válida.', 402: 'Tu plan no permite usar esta voz o no quedan créditos.',
              404: 'La voz no está en tu cuenta: agrégala a «Mis voces» en ElevenLabs.',
              422: 'La solicitud no es válida.', 429: 'Demasiadas solicitudes; se reintentará.'}
    return 'HTTP %s. %s %s' % (e.code, pistas.get(e.code, ''), cuerpo)

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    prueba = '--prueba' in sys.argv
    idiomas = args or ['es']
    clave = os.environ.get('ELEVENLABS_API_KEY', '').strip()
    if not clave:
        import getpass
        clave = getpass.getpass('Pega tu clave de ElevenLabs (no se ve al escribir) y presiona Enter: ').strip()
    if not clave:
        sys.exit('No se ingresó ninguna clave.')
    frases = json.loads((RAIZ / 'tools' / 'frases.json').read_text(encoding='utf-8'))
    ruta_idx = RAIZ / 'audio' / 'index.json'
    indice = json.loads(ruta_idx.read_text(encoding='utf-8')) if ruta_idx.exists() else {}
    for idioma in idiomas:
        if idioma not in frases: sys.exit('Idioma no disponible: ' + idioma)
        lista = frases[idioma][:3] if prueba else frases[idioma]
        total = sum(len(x) for x in lista)
        print('%s: %d frases, %d caracteres (se descuentan de tus créditos de ElevenLabs).' % (idioma, len(lista), total))
        carpeta = RAIZ / 'audio' / idioma; carpeta.mkdir(parents=True, exist_ok=True)
        mapa = indice.setdefault(idioma, {})
        for n, texto in enumerate(lista, 1):
            nombre = hashlib.sha1((idioma + '|' + texto).encode('utf-8')).hexdigest()[:12] + '.mp3'
            destino = carpeta / nombre
            if destino.exists():
                mapa[texto] = nombre; continue
            for intento in range(4):
                try:
                    destino.write_bytes(pedir(texto, clave)); mapa[texto] = nombre
                    print('  [%d/%d] %s' % (n, len(lista), texto[:60])); break
                except urllib.error.HTTPError as e:
                    print('  ', explicar(e))
                    if e.code in (401, 402, 404, 422): sys.exit(1)
                    time.sleep(3 * (intento + 1))
                except Exception as e:
                    print('  error de red:', e); time.sleep(3 * (intento + 1))
            time.sleep(0.2)
        ruta_idx.write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding='utf-8')
    print('Listo. Revisa audio/ y súbelo con git.')

if __name__ == '__main__':
    main()
