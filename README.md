# 📋 Gestor de Tareas Diarias

Una aplicación web completa para organizar y gestionar tus tareas diarias, construida con Django y Bootstrap.

## 🚀 Características

- ✅ **CRUD completo**: Crear, leer, actualizar y eliminar tareas
- 🎯 **Sistema de prioridades**: 4 niveles (Baja, Media, Alta, Urgente)
- ✔️ **Estado de completado**: Marcar tareas como terminadas
- 📅 **Fechas automáticas**: Registro de creación y actualización
- 📱 **Diseño responsive**: Interfaz adaptable con Bootstrap 5
- 🎨 **Código de colores**: Identificación visual por prioridad
- 🔍 **Interfaz intuitiva**: Navegación simple y clara

## 🛠️ Tecnologías Utilizadas

- **Backend**: Django 4.x (Python)
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Base de datos**: SQLite3
- **Formularios**: Django Forms con validación
- **Estilos**: Bootstrap + CSS personalizado

## 📁 Estructura del Proyecto

```
task_manager/
├── manage.py                 # Script principal de Django
├── db.sqlite3               # Base de datos SQLite
├── requirements.txt         # Dependencias del proyecto
├── task_manager/           # Configuración principal
│   ├── __init__.py
│   ├── settings.py         # Configuración de Django
│   ├── urls.py            # URLs principales
│   └── wsgi.py            # Configuración WSGI
├── tasks/                  # Aplicación de tareas
│   ├── __init__.py
│   ├── admin.py           # Configuración del admin
│   ├── apps.py            # Configuración de la app
│   ├── forms.py           # Formularios Django
│   ├── models.py          # Modelos de datos
│   ├── urls.py            # URLs de la app
│   ├── views.py           # Vistas/controladores
│   └── migrations/        # Migraciones de BD
├── templates/             # Plantillas HTML
│   ├── base.html         # Plantilla base
│   └── tasks/            # Templates específicos
└── static/               # Archivos estáticos
    └── css/
        └── style.css     # Estilos personalizados
```

## 🔧 Instalación y Configuración

### Prerrequisitos
- Python 3.8+
- pip (gestor de paquetes de Python)

### Pasos de instalación

1. **Clonar/descargar el proyecto**
```bash
# Si tienes el archivo comprimido
tar -xzf task_manager_backup.tar.gz
cd task_manager
```

2. **Crear entorno virtual (recomendado)**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# o
venv\Scripts\activate     # Windows
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Configurar base de datos**
```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Crear superusuario (opcional)**
```bash
python manage.py createsuperuser
```

6. **Ejecutar servidor de desarrollo**
```bash
python manage.py runserver
```

7. **Acceder a la aplicación**
   - Abrir navegador en: http://127.0.0.1:8000
   - Panel admin: http://127.0.0.1:8000/admin

## 📖 Uso de la Aplicación

### Funcionalidades principales:

1. **📝 Crear nueva tarea**
   - Clic en "➕ Nueva Tarea"
   - Completar formulario (título, descripción, prioridad)
   - Guardar

2. **👀 Ver tareas**
   - Lista principal organizada por prioridad
   - Colores distintivos por nivel de prioridad
   - Estado visual de completado

3. **✏️ Editar tarea**
   - Clic en botón "✏️" de la tarea
   - Modificar campos necesarios
   - Guardar cambios

4. **✅ Completar tarea**
   - Clic en "✅ Completar"
   - La tarea se marca como terminada
   - Cambio visual inmediato

5. **🗑️ Eliminar tarea**
   - Clic en botón "🗑️"
   - Confirmación de eliminación
   - Borrado permanente

## 🎨 Sistema de Prioridades

| Prioridad | Color | Descripción |
|-----------|-------|-------------|
| 🔴 Urgente | Rojo | Tareas críticas que requieren atención inmediata |
| 🟡 Alta | Amarillo | Tareas importantes con deadline próximo |
| 🔵 Media | Azul | Tareas normales del día a día |
| ⚪ Baja | Gris | Tareas opcionales o de baja prioridad |

## 🗄️ Modelo de Datos

### Task (Tarea)
```python
- title: CharField(200) - Título de la tarea
- description: TextField - Descripción detallada
- priority: CharField - Nivel de prioridad (LOW, MEDIUM, HIGH, URGENT)
- completed: BooleanField - Estado de completado
- created_at: DateTimeField - Fecha de creación
- updated_at: DateTimeField - Fecha de última actualización
```

## 🔒 Características de Seguridad

- Validación de formularios Django
- Protección CSRF habilitada
- Sanitización automática de datos
- Configuración de seguridad Django por defecto

## 🚀 Despliegue en Producción

Para desplegar en producción, considera:

1. **Variables de entorno**
   - SECRET_KEY
   - DEBUG = False
   - ALLOWED_HOSTS

2. **Base de datos**
   - PostgreSQL o MySQL para producción
   - Configurar DATABASE_URL

3. **Archivos estáticos**
   - Configurar STATIC_ROOT
   - Usar whitenoise o servidor web

4. **Servidor web**
   - Gunicorn + Nginx
   - O plataformas como Heroku, Railway, etc.

## 🤝 Contribuciones

Este proyecto fue desarrollado como una aplicación de gestión de tareas personal. Las mejoras y sugerencias son bienvenidas.

## 📄 Licencia

Proyecto de uso libre para fines educativos y personales.

## 👨‍💻 Desarrollado con

- ❤️ Pasión por el desarrollo web
- 🐍 Python y Django
- 🎨 Bootstrap para el diseño
- ☕ Mucho café durante el desarrollo

---

**Versión**: 1.0  
**Última actualización**: Septiembre 2024
