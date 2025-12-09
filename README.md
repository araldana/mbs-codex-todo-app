# mbs-codex-todo-app

Aplicación web de Lista de Tareas (TODO List) desarrollada con Python, Flask y SQLAlchemy.

## Instalación y ejecución

1. Instala las dependencias:
	```powershell
	pip install flask flask_sqlalchemy
	```

2. Ejecuta la aplicación:
	```powershell
	python app.py
	```

3. Abre tu navegador en [http://localhost:5000](http://localhost:5000)

## Características
- SPA con Bootstrap y AJAX
- Agregar, editar, completar y eliminar tareas
- Persistencia en SQLite
- Mensajes de éxito/error y validaciones

## Estructura
- `app.py`: Código principal
- `templates/index.html`: Interfaz web
- `static/styles.css`: Estilos personalizados