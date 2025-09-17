# 📘 flutter_lints_docs

Este repositorio contiene un script en Python que genera un PDF con
todas las reglas de flutter_lints
(https://dart.dev/tools/linter-rules/all), traducidas al español y
acompañadas de ejemplos de uso.
Ideal para aprender y tener una guía rápida de referencia. 🚀

---

### ⚙️ Instalación (paso a paso)

## 1. Clona el repo

git clone https://github.com/pierre-juarez/flutter_lints_docs
cd flutter_lints_docs

## 2. (Opcional) Crear y activar un entorno virtual

- Windows:

  python -m venv venv
  venv\Scripts\activate

- Linux / macOS:

  python -m venv venv
  source venv/bin/activate

### 3. Instala las dependencias

Ya tienes un requirements.txt en el repo (solo incluye lo necesario,
reportlab):

    pip install -r requirements.txt

---

### 4. 🏃 Ejecutar el script (genera el PDF)

    python script.py

El PDF quedará en el directorio principal:
📄 flutter_lints_rules.pdf

---

## 📂 Estructura del repo

    flutter_lints_docs/
    ├── script.py                # Script principal
    ├── requirements.txt         # Dependencias mínimas (reportlab)
    ├── README.md                # Documentación
    ├── assets/
    │   └── presentation.png     # Captura de pantalla del PDF generado

---

## 🖼️ Vista previa

![Vista previa](assets/presentation.png)

---

## ✅ Notas

- El PDF incluye: nombre de la regla, explicación en español y
  ejemplos de código.
- Si quieres modificar o agregar reglas, edita directamente el array
  rules en script.py.

---

## 🙌 Contribuciones

Si deseas contribuir a este proyecto, por favor sigue estos pasos:

1. Haz un fork del repositorio.
2. Crea una nueva rama:

```bash
git checkout -b feature/nueva-caracteristica
```

3. Realiza tus cambios y haz un commit:

```bash
git commit -m 'Agrega nueva característica'
```

4. Sube tus cambios:

```bash
git push origin feature/nueva-caracteristica
```

5. Abre un Pull Request 🚀

---

## 👨‍💻 Créditos

Desarrollado con ♥️ por [Pierre Juarez](https://www.linkedin.com/in/pierre-juarez/) 😊

---
