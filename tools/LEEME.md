# Voz guiada con ElevenLabs (voz «Danna»)

La app ya sabe reproducir audios pregrabados. Si no hay audio para una frase, usa la voz del navegador.

## Pasos (en tu computador)

1. Agrega la voz **Danna** (ID `fQliGXtt7iUiCv49UhpV`) a tu cuenta, en «Mis voces» de ElevenLabs.
2. Crea una clave de API en ElevenLabs (Developers → API Keys). **No la pegues en el chat ni la subas al repositorio.**
3. En una terminal, dentro de la carpeta del proyecto:
   ```
   export ELEVENLABS_API_KEY="tu_clave"      # Windows PowerShell: $env:ELEVENLABS_API_KEY="tu_clave"
   python3 tools/generar-audios.py es --prueba   # genera 3 frases para escuchar la voz
   python3 tools/generar-audios.py es            # genera todo el español
   ```
4. Sube los audios: `git add audio && git commit -m "Audios de la voz guiada" && git push`.

## Cuánto cuesta (caracteres que se descuentan del plan)

| Idioma | Frases | Caracteres |
|---|---|---|
| Español | 256 | ≈ 12.200 |
| Inglés | 256 | ≈ 11.800 |
| Francés | 256 | ≈ 14.300 |

## Si cambian los textos

Ejecuta `python3 tools/extraer-frases.py` (necesita `pip install playwright` y `playwright install chromium`) y luego vuelve a correr el generador: solo pedirá las frases nuevas.
