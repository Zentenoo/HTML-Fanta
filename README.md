# Sitio web Fanta (práctica)

Ejercicio simple de HTML, CSS y JavaScript: un sitio estático de cuatro páginas inspirado en la marca Fanta. El objetivo era practicar maquetación con HTML y CSS, y consumir APIs públicas desde JavaScript puro, sin frameworks.

> Proyecto de práctica sin relación con The Coca-Cola Company. Los logos e imágenes pertenecen a sus dueños.

## Arquitectura

**Sitio estático multipágina.** Cada sección es un archivo HTML independiente que comparte una hoja de estilos (`css/estilos.css`) y un script común. No hay proceso de build ni servidor: el navegador carga los archivos directamente. La parte dinámica son peticiones del lado del cliente a APIs públicas.

## Páginas

| Página | Contenido |
|---|---|
| `index.html` | Inicio |
| `nosotros.html` | Sobre la marca |
| `servicios.html` | Productos y sabores |
| `contacto.html` | Formulario de contacto con lista de países y mapa |

## Integraciones

- **Clima** (`js/myscript.js`): buscador del clima de una ciudad con la API de OpenWeather (`fetch`).
- **Países** (`js/Contacto.js`): llena el selector de países desde la API REST Countries (`XMLHttpRequest`).
- **Mapa** (`contacto.html`): mapa con Leaflet y mapas de OpenStreetMap (sin claves de API).

## Cómo verlo

No necesita instalación: abre `index.html` en el navegador.

## Estructura

```
css/estilos.css   # Estilos
js/myscript.js    # Buscador del clima (OpenWeather)
js/Contacto.js    # Lista de países (REST Countries)
img/              # Imágenes
```
