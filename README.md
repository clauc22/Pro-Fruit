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

Dentro de cada ventana de los módulos hay además un botón **Escuchar**, que lee solo esa ventana, con pausa, y nunca se reproduce solo.

El botón del altavoz, arriba a la derecha, activa una voz que lee en voz alta cada pantalla: títulos, textos, opciones del quiz (“Opción A: …”), la respuesta correcta o incorrecta y, al final, qué botón tocar para continuar. Al activarla aparece una barra con **Escuchar de nuevo**, **Pausar / Reanudar** y **Voz normal / Voz lenta**.

- En español se prefiere una voz latinoamericana (es-CL, luego es-419, es-MX, es-US). Si el dispositivo solo tiene voz de España, se usa esa y se avisa con un mensaje.
- La voz sigue el idioma elegido en la app (español, inglés o francés) y vuelve a leer la pantalla al cambiarlo.
- La calidad y el acento dependen de las voces instaladas en el celular o el navegador. Si el dispositivo no tiene voz para el idioma, la app lo informa.
- Si la voz estaba activada al recargar, espera el primer toque para hablar, porque los navegadores no permiten sonido automático.
- Lo que se escribe en el campo del RUT nunca se lee en voz alta.
- Se recuerda en el navegador solo si la voz está activada y su velocidad. Algunos navegadores usan voces en línea, por lo que el texto de la pantalla podría procesarse fuera del dispositivo; el RUT no se envía.

## Cambios del 15-12-2026

- **Entrada:** pantalla de descarga con diseño nuevo, y bienvenida y privacidad unidas en una sola pantalla, con un aviso de uso responsable del celular.
- **RUT:** los puntos y el guion se agregan solos mientras se escribe, con un ejemplo siempre visible.
- **Puesto de trabajo:** al tocar el puesto se entra directo al inicio, sin botón de confirmar. Si hubo un error, el botón **Cambiar** del inicio permite corregirlo.
- **Inicio:** botón «Cambiar» de al menos 44 px, etiqueta «Tu puesto» con contraste mayor a 4,5:1, botón «Empezar mi primer módulo» (entrada guiada) y botón «Ver mis insignias».
- **Barra superior:** cada botón tiene su etiqueta visible (Voz, idioma, Texto, Oscuro o Claro).
- **Módulos:** frases más cortas e íconos en los pasos, y botón **Escuchar** en cada ventana.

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
