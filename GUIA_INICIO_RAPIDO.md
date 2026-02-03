
# 🚀 Guía de Inicio Rápido

Esta guía te ayudará a poner en marcha la aplicación en menos de 5 minutos.

## ⚡ Pasos Rápidos

### 1️⃣ Configurar Backend (Terminal 1)

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

✅ El backend estará en: http://localhost:8000

### 2️⃣ Configurar Frontend (Terminal 2)

```bash
cd frontend
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
python notas_app.py
```

✅ La aplicación Tkinter se abrirá automáticamente

## 🎯 Probar la Aplicación

1. Haz clic en **"➕ Nueva Nota"**
2. Escribe un título y contenido
3. Haz clic en **"💾 Guardar"**
4. ¡Tu primera nota está creada!

## 🔧 Comandos Útiles

### Backend Django

```bash
# Crear superusuario para admin
python manage.py createsuperuser

# Acceder al panel admin
# http://localhost:8000/admin

# Ejecutar tests
python manage.py test api

# Ver API en el navegador
# http://localhost:8000/api/notas/
```

### Frontend Tkinter

```bash
# Ejecutar aplicación
python notas_app.py

# Crear ejecutable
pip install pyinstaller
pyinstaller --onefile --windowed --name "BlocNotas" notas_app.py
```

## ❓ Problemas Comunes

### Error: "No se pudo conectar al servidor"

**Solución**: Asegúrate de que el backend Django esté ejecutándose en http://localhost:8000

```bash
cd backend
python manage.py runserver
```

### Error: "Module not found"

**Solución**: Instala las dependencias

```bash
pip install -r requirements.txt
```

### Error: "Port 8000 already in use"

**Solución**: Usa otro puerto

```bash
python manage.py runserver 8001
```

Y actualiza en `frontend/notas_app.py`:
```python
self.API_URL = "http://localhost:8001/api/notas/"
```

## 📚 Próximos Pasos

- [ ] Explora el panel de administración de Django
- [ ] Crea múltiples notas
- [ ] Prueba editar y eliminar notas
- [ ] Genera el ejecutable con PyInstaller
- [ ] Personaliza la interfaz Tkinter

## 🆘 Ayuda

Si encuentras problemas, revisa:
- README.md (documentación completa)
- backend/api/tests.py (ejemplos de uso de la API)
- Logs del servidor Django en la terminal

¡Disfruta tu bloc de notas! 📝✨
