# API de Gestión de Tareas con FastAPI

Este proyecto consiste en una API REST para gestionar una lista de tareas o To-Do List.
Las tareas se almacenan en un archivo local llamado `tasks.json`, por lo que no es necesario utilizar una base de datos.

## Tecnologías utilizadas

- Python
- FastAPI
- Uvicorn
- Pydantic
- JSON como almacenamiento local
- Git para control de versiones

## Estructura del proyecto

```text
todo_fastapi_app/
│
├── main.py
├── tasks.json
├── requirements.txt
└── README.md
```

## Instalación

1. Clonar el repositorio o descargar el proyecto.

2. Entrar en la carpeta del proyecto:

```bash
cd todo_fastapi_app
```

3. Crear un entorno virtual:

```bash
python -m venv venv
```

4. Activar el entorno virtual:

En Windows:

```bash
venv\Scripts\activate
```

En macOS o Linux:

```bash
source venv/bin/activate
```

5. Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución del proyecto

Para ejecutar la aplicación:

```bash
uvicorn main:app --reload
```

La API estará disponible en:

```text
http://localhost:8000
```

La documentación automática de FastAPI se puede abrir en:

```text
http://localhost:8000/docs
```

## Endpoints disponibles

### Crear una tarea

```http
POST /tasks
```

Ejemplo de cuerpo JSON:

```json
{
    "titulo": "Estudiar FastAPI",
    "descripcion": "Repasar endpoints y modelos Pydantic",
    "prioridad": "alta"
}
```

### Obtener todas las tareas

```http
GET /tasks
```

### Obtener una tarea por ID

```http
GET /tasks/{id}
```

Ejemplo:

```http
GET /tasks/1
```

### Actualizar el estado de una tarea

```http
PUT /tasks/{id}
```

Ejemplo de cuerpo JSON:

```json
{
    "estado": "completada"
}
```

También se puede usar:

```json
{
    "estado": "pendiente"
}
```

### Eliminar una tarea

```http
DELETE /tasks/{id}
```

Ejemplo:

```http
DELETE /tasks/1
```

## Pruebas

La API se puede probar desde Swagger entrando en:

```text
http://localhost:8000/docs
```

También se puede probar con Postman realizando peticiones HTTP a los endpoints indicados.

## Uso de Git recomendado

Comandos básicos para subir el proyecto a un repositorio:

```bash
git init
git add .
git commit -m "Crear API básica de tareas con FastAPI"
git branch -M main
git remote add origin URL_DEL_REPOSITORIO
git push -u origin main
```

## Funcionalidades implementadas

- Crear tareas.
- Listar todas las tareas.
- Obtener una tarea por su ID.
- Actualizar el estado de una tarea.
- Eliminar tareas.
- Guardar los datos en un archivo JSON local.
- Validación de datos con Pydantic.
- Campo adicional de prioridad.
- Campo de fecha de creación.
