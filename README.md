# Pro Fruit

App de onboarding para trabajadores de temporada de la agroindustria. Prototipo navegable desarrollado como **Proyecto de Título** para **Garcés Fruit** (exportadora de cerezas).

**Autora:** Claudia Cifuentes (Diseñador)
**Institución:** Inacap, Sede Rancagua · Diseño Digital Profesional

> Prototipo en línea: <https://pro-fruit.vercel.app>

## De qué trata

Cada temporada llegan trabajadores nuevos que necesitan aprender rápido cómo cuidar la fruta y cómo desenvolverse en el proceso. Pro Fruit les entrega un onboarding simple, con pasos cortos, lenguaje claro y fotos reales, pensado para usarse en el celular y sin ayuda de un supervisor.

El proyecto partió con el nombre *Cuidemos nuestra fruta* y pasó a llamarse **Pro Fruit** en la versión 3.

## Idiomas

El prototipo está disponible en **español** (por defecto), **inglés** y **francés**. Se cambia con el botón de la bandera y el código del idioma (ES, EN, FR), arriba a la derecha, y la elección se recuerda en ese navegador.

Para compartir el prototipo ya en un idioma, agrega el parámetro `lang` al enlace:

- <https://pro-fruit.vercel.app/?lang=en>
- <https://pro-fruit.vercel.app/?lang=fr>

Las traducciones al inglés y al francés son una primera versión y conviene que las revise una persona hablante nativa, en especial los términos de la industria de la cereza.

## Voz guiada


El botón del altavoz, arriba a la derecha, activa la voz guiada. Desde ese momento aparecen dos controles debajo de la barra superior: **Escuchar** (que pasa a **Pausar** y **Reanudar**) y **Voz normal / Voz lenta**. La voz nunca se reproduce sola: lee la pantalla actual, con títulos, textos, opciones del quiz (“Opción A: …”), la respuesta y qué botón tocar para continuar, solo cuando se toca **Escuchar**. Al apagar el altavoz los controles desaparecen.

- En español se prefiere una voz latinoamericana (es-CL, luego es-419, es-MX, es-US). Si el dispositivo solo tiene voz de España, se usa esa y se avisa con un mensaje.
- La voz sigue el idioma elegido en la app (español, inglés o francés) y se detiene al cambiarlo.
- La calidad y el acento dependen de las voces instaladas en el celular o el navegador. Si el dispositivo no tiene voz para el idioma, la app lo informa.
- Lo que se escribe en el campo del RUT nunca se lee en voz alta.
- Se recuerda en el navegador solo si la voz está activada y su velocidad. Algunos navegadores usan voces en línea, por lo que el texto de la pantalla podría procesarse fuera del dispositivo; el RUT no se envía.

## Audios con ElevenLabs

La app reproduce audios pregrabados con la voz Danna cuando existen en la carpeta `audio/`; si no existen, usa la voz del navegador. Las instrucciones para generarlos están en [tools/LEEME.md](tools/LEEME.md).

## Cambios del 16-12-2026 (segunda tanda, ajustada)

- **Menú inferior:** la sección activa se pinta completa en rojo con texto blanco; las demás quedan en gris sobre fondo blanco. Se quitó la franja de color de la zona superior.
- **Maqueta de teléfono:** en pantallas de computador (desde 600 px de ancho) el prototipo se muestra dentro de un celular, que se escala para caber en la ventana. En un celular real se ve a pantalla completa, sin marco.
- **Pesos de texto:** la negrita queda solo en títulos; el resto pasa a regular o medio.
- **Bienvenida:** los números 1, 2 y 3 van en círculo rojo con número blanco.
- **Fondo:** las tres formas (verde, amarilla y rosada) se trazaron a partir de la imagen de referencia, con su contorno orgánico y sin convertirlas en círculos ni elipses.

## Cambios del 16-12-2026

- **Fondo:** los círculos de las pantallas de inicio se redibujaron con las formas exactas de la nueva referencia, sin deformarlos ni agregar hojas.
- **RUT:** se eliminó el botón «Usar RUT de prueba».
- **Voz guiada:** se activa desde el ícono del parlante; recién ahí aparecen los botones de reproducción y de velocidad. Se quitó el botón «Escuchar» dentro de cada ventana y la lectura automática.
- **Tipografía:** el prototipo usa **Roboto** (400, 500 y 700), la fuente base de Material Design 3, incrustada en el archivo.

## Cambios del 15-12-2026

- **Entrada:** pantalla de descarga con diseño nuevo, y bienvenida y privacidad unidas en una sola pantalla, con un aviso de uso responsable del celular.
- **RUT:** los puntos y el guion se agregan solos mientras se escribe, con un ejemplo siempre visible.
- **Puesto de trabajo:** al tocar el puesto se entra directo al inicio, sin botón de confirmar. Si hubo un error, el botón **Cambiar** del inicio permite corregirlo.
- **Inicio:** botón «Cambiar» de al menos 44 px, etiqueta «Tu puesto» con contraste mayor a 4,5:1, botón «Empezar mi primer módulo» (entrada guiada) y botón «Ver mis insignias».
- **Barra superior:** cada botón tiene su etiqueta visible (Voz, idioma, Texto, Oscuro o Claro).
- **Módulos:** frases más cortas e íconos en los pasos.

Los textos acortados de los módulos conservan el contenido, pero conviene que Calidad los valide antes de usarlos con el personal.

## Prototipos

| Versión | Descripción | Enlace |
|---|---|---|
| v2 | Segunda iteración, aún con el nombre anterior "Cuidemos nuestra fruta" | [Ver prototipo v2](https://claude.ai/artifact/Qt7xDktQ4Z5oBvNxywssGc) |
| v3 | Versión final, con identidad Pro Fruit y fotos reales (este repositorio) | [Ver prototipo v3](https://claude.ai/artifact/RYhX8Ntv1K6JWSbxHqxNaV) · [pro-fruit.vercel.app](https://pro-fruit.vercel.app) |

## Estructura del repositorio

```
index.html          Prototipo v3 (un solo archivo, autocontenido)
docs/resultados.md  Resultados agregados de las pruebas de usabilidad
docs/iteraciones.md Línea de tiempo y cambios entre versiones
```

`index.html` incluye estilos, tipografías e imágenes dentro del mismo archivo. No necesita instalación ni compilación: se abre directo en el navegador.

## Resultados en breve

La facilidad percibida subió de 4,6 en la v1 a 5,0 en la v3, y en la v3 las 5 personas completaron las tareas sin ayuda. Son muestras de 5 personas, así que los resultados son orientativos. El detalle y sus límites están en [docs/resultados.md](docs/resultados.md).

## Nota de privacidad

- Los resultados publicados son **agregados**: no incluyen nombres, RUT ni otros datos de las personas que participaron en las pruebas.
- El RUT que aparece en el prototipo es un **dato de ejemplo**, no pertenece a ninguna persona real.
- El prototipo no envía información a ningún servidor. Lo único que guarda, en el navegador de cada persona, es el idioma elegido, para recordarlo la próxima vez.

## Licencia y uso

Proyecto académico elaborado para Garcés Fruit. Si quieres reutilizar contenido o imágenes, contacta antes a la autora.
