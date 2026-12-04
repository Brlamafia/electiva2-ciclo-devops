# Aplicación web Hola Mundo con Docker

Aplicación web sencilla escrita en Python y empaquetada en una imagen Docker.

Este repositorio reúne la práctica final de DevOps: aplicación web, pruebas
unitarias, contenedor Docker, publicación de la imagen y despliegue continuo.

## Ejecutar las pruebas

```bash
pip install -r requirements.txt
pytest -v
```

Las pruebas comprueban el contenido de la página principal y la respuesta de
la ruta de salud `/health`.

## Construir la imagen

```bash
docker build -t ciclo-devops-hola-mundo .
```

## Ejecutar el contenedor

```bash
docker run -d --name ciclo-devops-web -p 8082:8000 ciclo-devops-hola-mundo
```

Abrir `http://localhost:8082` en el navegador.

## Verificar el servicio

```bash
curl http://localhost:8082/health
```

La ruta `/health` devuelve `{"status":"ok"}` cuando la aplicación funciona correctamente.

## Imagen publicada

```bash
docker pull brlamafia/electiva2-ciclo-devops:latest
```

Imagen pública: https://hub.docker.com/r/brlamafia/electiva2-ciclo-devops

## Integración y despliegue continuos

El workflow `.github/workflows/docker-render.yml` se ejecuta con cada cambio enviado a la rama `main`:

1. Instala las dependencias de Python.
2. Ejecuta las pruebas unitarias con `pytest`.
3. Construye la imagen para `linux/amd64`.
4. Publica las etiquetas `latest` y el SHA del commit en Docker Hub.
5. Solicita un nuevo despliegue mediante la API de Render.

El repositorio utiliza los siguientes secretos de GitHub Actions:

- `DOCKERHUB_USERNAME`: nombre de usuario de Docker Hub.
- `DOCKERHUB_TOKEN`: token de acceso de Docker Hub con permiso de lectura y escritura.
- `RENDER_API_KEY`: clave de API de Render con permiso para desplegar servicios.
- `RENDER_SERVICE_ID`: identificador del servicio web de Render.

Las credenciales no se almacenan en el código ni en el historial de Git.

## Producción

- Aplicación: https://electiva2-ciclo-devops.onrender.com
- Comprobación de salud: https://electiva2-ciclo-devops.onrender.com/health
- Ejecuciones de GitHub Actions: https://github.com/Brlamafia/electiva2-ciclo-devops/actions/workflows/docker-render.yml
