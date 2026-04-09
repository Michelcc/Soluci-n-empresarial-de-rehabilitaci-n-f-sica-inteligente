# Plataforma Web Inteligente de Rehabilitacion Fisica

Backend corporativo en Python para una plataforma de rehabilitación física inteligente, diseñado con arquitectura hexagonal, API REST, autenticación JWT y persistencia en MySQL.

## Resumen ejecutivo

Esta solución está orientada a escenarios empresariales y clínicos donde se requiere:

- Gestión de pacientes, ejercicios y sesiones de rehabilitación.
- Preparación para integración con visión artificial y evaluación postural.
- Exposición profesional del servicio mediante una landing y documentación web.
- Una base mantenible para evolucionar hacia un producto real.

## Estructura

```text
rehabilitacion_system/
|-- ai_service/
|   |-- api/
|   |-- models/
|   |-- posture_detection/
|   |-- video_processing/
|   `-- main.py
|-- backend/
|   |-- app/
|   |-- tests/
|   |-- requirements.txt
|   `-- run.py
|-- database/
|   `-- schema.sql
`-- README.md
```

## Tecnologias

- Python 3.11
- Flask
- MySQL
- JWT
- MediaPipe, OpenCV y TensorFlow como puntos de integracion

## Experiencia de demostracion

Cuando el backend está en ejecución, tienes dos vistas listas para presentar:

- `/` muestra una landing institucional del sistema.
- `/docs` muestra una vista ejecutiva de endpoints con una prueba en vivo del health check.
- `/dashboard` muestra metricas operativas y sesiones recientes.
- `/swagger` muestra documentacion tipo OpenAPI para perfil tecnico.
- `ai_service/main.py` expone un servicio de IA independiente en el puerto `5050`.

## Pasos para ejecutar

1. Crear entorno virtual:

```powershell
py -3.11 -m venv .venv
```

2. Activarlo:

```powershell
.\.venv\Scripts\Activate.ps1
```

3. Instalar dependencias:

```powershell
pip install -r backend\requirements.txt
```

4. Crear la base de datos en MySQL:

```sql
SOURCE database/schema.sql;
```

5. Configurar variables de entorno:

```powershell
$env:MYSQL_HOST="localhost"
$env:MYSQL_PORT="3306"
$env:MYSQL_USER="root"
$env:MYSQL_PASSWORD="1234"
$env:MYSQL_DATABASE="rehabilitacion_db"
$env:SECRET_KEY="1234"
```

6. Iniciar el backend:

```powershell
cd backend
py -3.11 run.py
```

7. Ejecutar pruebas:

```powershell
cd ..
.\.venv\Scripts\python.exe -m pytest backend\tests
```

## Endpoints principales

- `GET /health`
- `POST /api/usuarios`
- `GET /api/usuarios`
- `POST /api/auth/login`
- `GET /api/ejercicios`
- `POST /api/ejercicios/ejecutar`
- `GET /api/sesiones`
- `GET /api/dashboard/overview`
- `GET /api/usuarios/<id>/historial`

## Nota de arquitectura

- `domain/`: entidades y reglas puras.
- `application/`: casos de uso.
- `infrastructure/`: MySQL, JWT, IA.
- `adapters/`: controladores REST y adaptadores externos.
- `middleware/`: autenticacion y CORS.

## Presentacion recomendada

Para una demo frente a empresa o jurado, abre estas rutas:

- `http://127.0.0.1:5000/`
- `http://127.0.0.1:5000/docs`
- `http://127.0.0.1:5000/dashboard`
- `http://127.0.0.1:5000/swagger`
- `http://127.0.0.1:5000/api/ejercicios`
- `http://127.0.0.1:5050/`

## Siguiente paso recomendado

Conectar `mediapipe_service.py` con el procesamiento real de frames y registrar tambien la tabla `resultados` por cada analisis.
