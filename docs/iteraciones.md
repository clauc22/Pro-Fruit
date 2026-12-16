# Iteraciones de Pro Fruit

Historia del diseño del prototipo, desde la primera prueba hasta la versión final. El proyecto partió con el nombre *Cuidemos nuestra fruta* y desde la v3 se llama **Pro Fruit**.

## Línea de tiempo

| Fecha | Hito |
|---|---|
| 26 y 27-10-2026 | Prueba de la v1 (escala de grises) |
| 04-11-2026 | Versión v2 en HTML (22 pantallas) |
| 23-11-2026 | Prueba de la v2 |
| 26-11-2026 | Informe de marcha blanca con mejoras M1 a M4 |
| 30-11-2026 | Construcción y prueba de la v3, con comparación A/B frente a la v2 |
| 01-12-2026 | Versión final con contenido definitivo y 12 fotos reales |

Los resultados de cada prueba están en [resultados.md](resultados.md).

## Los 6 cambios principales

1. **Ingreso:** el código de turno se reemplazó por el RUT. El QR quedó solo para descargar la app.
2. **Identidad:** se aplicó la identidad Pro Fruit (logo, paleta y tipografía Nunito; el 16-12-2026 se cambió a Roboto, de Material Design 3).
3. **Contenido por puesto:** módulos separados para cosecha y packing.
4. **Cierre de módulo:** el botón principal pasó a ser «Siguiente módulo».
5. **Diseño universal:** modo claro y oscuro, texto ajustable hasta 150 %, contraste AA y estados sin señal.
6. **Fotos reales:** 12 fotos, una por ventana de los 4 módulos.

## Extensión posterior a la versión final

- **10-12-2026, multilenguaje:** se agregó un selector de idioma (español, inglés y francés) en la barra superior. El español sigue siendo el idioma por defecto y el contenido de los módulos no cambia, solo se traduce.
- **10-12-2026, voz guiada:** se agregó lectura en voz alta de todas las pantallas (botón del altavoz), con pausa, repetición y dos velocidades. En español usa voz latinoamericana cuando el dispositivo la tiene. Falta probarla con trabajadores en terreno, sobre todo con ruido ambiente.

- **15-12-2026, mejoras de usabilidad:** formato automático del RUT con ejemplo visible; etiqueta «Tu puesto» con contraste sobre 4,5:1; botón **Escuchar** con pausa en cada ventana de los módulos, sin reproducción automática; botón de texto con etiqueta «Texto» y etiquetas en toda la barra superior; frases más cortas e íconos en los pasos; aviso de uso responsable del celular; botón «Cambiar» de 44 px, botón «Ver mis insignias» y entrada guiada al primer módulo. Además, bienvenida y privacidad quedaron en una sola pantalla, nuevo fondo de las pantallas de entrada y elegir el puesto lleva directo al inicio. Estos cambios aún no se prueban con personas; los textos acortados requieren validación de Calidad.

- **16-12-2026, ajustes de interfaz:** fondo de círculos redibujado según la nueva referencia, sin deformarlo; se eliminó el botón «Usar RUT de prueba»; la voz guiada se activa desde el parlante y muestra recién ahí los botones de reproducción y velocidad, sin lectura automática; tipografía Roboto (Material Design 3).

- **16-12-2026, navegación y maqueta:** se probó una franja de color por sección arriba y se descartó. Ahora la sección activa del menú inferior va en rojo con texto blanco. Negrita solo en títulos, números de bienvenida en círculo rojo, «O» amarilla del fondo completa, y prototipo montado en una maqueta de celular en pantallas de computador.

## Propuestas para la implementación 2027

- Definir con los supervisores los momentos de uso, con preferencia antes del turno.
- Revisión de TI y ciberseguridad, y validación de los contenidos por Calidad.
