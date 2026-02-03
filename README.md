
# 📝 Bloc de Notas - Django + Tkinter

Aplicación de bloc de notas con backend Django REST API y frontend de escritorio con Tkinter.

## 🏗️ Arquitectura

- **Backend**: Django + Django REST Framework (API REST)
- **Frontend**: Tkinter (Aplicación de escritorio)
- **Base de datos**: SQLite
- **Empaquetado**: PyInstaller

## 📋 Requisitos

- Python 3.8 o superior
- pip

## 🚀 Instalación y Configuración

### 1. Clonar el repositorio

```bash
git clone <tu-repositorio>
cd bloc-notas-django-tkinter
```

### 2. Configurar el Backend (Django)

```bash
# Navegar a la carpeta del backend
cd backend

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En Windows:
venv\Scripts\activate
# En Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Realizar migraciones
python manage.py makemigrations
python manage.py migrate

# Crear superusuario (opcional)
python manage.py createsuperuser

# Iniciar servidor
python manage.py runserver
```

El backend estará disponible en: `http://localhost:8000`

### 3. Configurar el Frontend (Tkinter)

```bash
# Abrir una nueva terminal
cd frontend

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En Windows:
venv\Scripts\activate
# En Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar aplicación
python notas_app.py
```

## 📡 API Endpoints

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/notas/` | Listar todas las notas |
| GET | `/api/notas/<id>/` | Obtener una nota específica |
| POST | `/api/notas/` | Crear nueva nota |
| PUT | `/api/notas/<id>/` | Actualizar nota completa |
| PATCH | `/api/notas/<id>/` | Actualizar nota parcial |
| DELETE | `/api/notas/<id>/` | Eliminar nota |

## 🎨 Interfaz Tkinter

La aplicación de escritorio incluye:

- ✅ Lista de notas con fechas
- ✅ Crear nuevas notas
- ✅ Editar notas existentes
- ✅ Eliminar notas
- ✅ Actualizar lista automáticamente
- ✅ Validación de campos
- ✅ Manejo de errores de conexión

## 📦 Empaquetar con PyInstaller

Para crear un ejecutable independiente:

```bash
cd frontend

# Instalar PyInstaller
pip install pyinstaller

# Crear ejecutable (una sola archivo)
pyinstaller --onefile --windowed --name "BlocNotas" notas_app.py

# Con icono personalizado (opcional)
# pyinstaller --onefile --windowed --icon=icon.ico --name "BlocNotas" notas_app.py
```

El ejecutable se generará en `frontend/dist/BlocNotas.exe` (Windows) o `frontend/dist/BlocNotas` (Linux/Mac)

**⚠️ Importante**: El backend Django debe estar ejecutándose para que la aplicación funcione.

## 🧪 Pruebas

### Probar la API con curl

```bash
# Listar notas
curl http://localhost:8000/api/notas/

# Crear nota
curl -X POST http://localhost:8000/api/notas/ \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Mi primera nota", "contenido": "Contenido de prueba"}'

# Obtener nota específica
curl http://localhost:8000/api/notas/1/

# Actualizar nota
curl -X PUT http://localhost:8000/api/notas/1/ \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Nota actualizada", "contenido": "Nuevo contenido"}'

# Eliminar nota
curl -X DELETE http://localhost:8000/api/notas/1/
```

## 🔧 Solución de Problemas

### Error de CORS

Si encuentras errores de CORS, verifica que `django-cors-headers` esté instalado y configurado correctamente en `settings.py`.

### Error de conexión en Tkinter

- Verifica que el backend Django esté ejecutándose en `http://localhost:8000`
- Comprueba que no haya firewall bloqueando el puerto 8000

### PyInstaller no encuentra módulos

Usa el flag `--hidden-import`:

```bash
pyinstaller --onefile --windowed --hidden-import=requests --name "BlocNotas" notas_app.py
```

## 📁 Estructura del Proyecto

```
bloc-notas-django-tkinter/
├── backend/
│   ├── notas_backend/
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── api/
│   │   ├── migrations/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── manage.py
│   └── requirements.txt
├── frontend/
│   ├── notas_app.py
│   └── requirements.txt
└── README.md
```

## 🎯 Características Futuras

- [ ] Búsqueda de notas
- [ ] Categorías y etiquetas
- [ ] Exportar/Importar notas (JSON)
- [ ] Modo oscuro
- [ ] Sincronización en la nube
- [ ] Cifrado de notas

## 📄 Licencia

MIT License

## 👨‍💻 Autor

Tu nombre aquí
