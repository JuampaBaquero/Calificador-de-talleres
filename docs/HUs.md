# Historias de Usuario — Sistema de Calificación Local de Talleres

## Épica 1: Gestión de Estudiantes y Talleres

### HU-01: Carga inicial de estudiantes mediante CSV
**Como** monitor académico,  
**quiero** cargar un archivo `.csv` con el código y nombre de los estudiantes para crear o actualizar la lista de un curso/taller,  
**para** asociar automáticamente las entregas a cada estudiante registrado y habilitar las exportaciones institucionales.

**Criterios de Aceptación:**
- El sistema permite subir un archivo `.csv` con columnas de código y nombre (tolerando distintos delimitadores como `,` o `;` y codificación UTF-8).
- Valida duplicados por código de estudiante y muestra un resumen de registros importados y omitidos.
- Los estudiantes quedan persistidos en SQLite asociados al curso o taller activo.

---

### HU-02: Carga y extracción estructurada de entregas en `.zip`
**Como** monitor académico,  
**quiero** subir un archivo `.zip` descargado de la plataforma educativa (que contiene archivos `.html` basura en la raíz y subcarpetas con patrón `fecha-nombre_estudiante-hora/`),  
**para** que el sistema ignore los archivos irrelevantes, extraiga los proyectos en un directorio organizado y vincule cada carpeta con el estudiante correspondiente.

**Criterios de Aceptación:**
- Al subir el `.zip`, el sistema descarta automáticamente archivos `.html` sueltos y metadatos innecesarios.
- Extrae el contenido en una ruta local determinista y almacena la ruta absoluta/relativa de cada entrega en SQLite.
- Empareja el `nombre_estudiante` de la carpeta con el listado cargado en la HU-01 (mediante coincidencia aproximada o selección manual si hay ambigüedad) y marca los estudiantes que no entregaron.

---

### HU-03: Explorador de estudiantes y archivos de entrega
**Como** monitor académico,  
**quiero** visualizar en la interfaz la lista de estudiantes del taller y, al seleccionar uno, navegar por los archivos que subió (`.py`, `.cpp`, `.h`, `.java`, `.txt`, etc.),  
**para** inspeccionar el código fuente antes o durante la ejecución sin salir de la aplicación.

**Criterios de Aceptación:**
- Panel lateral con la lista de estudiantes y su estado de evaluación (`Pendiente`, `Calificado`, `Sin entrega`).
- Árbol o lista de archivos pertenecientes al directorio específico del estudiante seleccionado.
- Visor de código con resaltado de sintaxis para leer los archivos directamente en pantalla.

---

## Épica 2: Compilación, Ejecución y Consola Contextual

### HU-04: Compilación y ejecución con comandos por defecto según el lenguaje
**Como** monitor académico,  
**quiero** ejecutar el código del estudiante seleccionado con un solo clic usando comandos predefinidos según el tipo de taller (`uv run`, `g++ -o`, `javac` + `java`),  
**para** probar rápidamente entregas estándar sin escribir comandos repetitivos.

**Criterios de Aceptación:**
- Permite configurar un comando por defecto a nivel de taller (ej. `uv run main.py`, `g++ *.cpp -o app && ./app`, `javac Main.java && java Main`).
- El proceso se ejecuta tomando como directorio de trabajo (`cwd`) la carpeta exacta de la entrega del estudiante.
- La salida estándar (`stdout`) y de error (`stderr`) se muestran en tiempo real en la interfaz, con un límite de tiempo (*timeout*) configurable para evitar bucles infinitos.

---

### HU-05: Ejecución de comandos personalizados en consola contextual
**Como** monitor académico,  
**quiero** escribir y ejecutar comandos personalizados en una consola integrada que ya esté ubicada en la ruta de la entrega del estudiante actual,  
**para** manejar casos especiales (múltiples archivos `.h`, argumentos por CLI, redirección de entrada `< test.txt` o estructuras de carpetas atípicas).

**Criterios de Aceptación:**
- La consola o campo de comando personalizado inicia siempre con el `cwd` apuntando a la carpeta raíz de la entrega del estudiante seleccionado.
- Soporta entrada interactiva (`stdin`) o envío de argumentos personalizados y permite detener/matar procesos bloqueados.
- Guarda un historial reciente de comandos personalizados usados en el taller para reutilizarlos con otros estudiantes.

---

## Épica 3: Rúbricas Dinámicas y Calificación Persistente

### HU-06: Carga de enunciado en PDF y creación de rúbrica dinámica
**Como** monitor académico,  
**quiero** cargar el archivo `.pdf` del taller para visualizarlo como referencia y construir una rúbrica dinámica con criterios y puntajes personalizables,  
**para** estandarizar la evaluación de todos los estudiantes del taller.

**Criterios de Aceptación:**
- Permite adjuntar y visualizar el `.pdf` del enunciado dentro del taller (guardando la referencia del archivo en SQLite).
- Permite agregar, editar y eliminar ítems de evaluación con nombre, descripción y puntaje máximo (validando la suma total, ej. 5.0 o 100 puntos).
- La estructura de la rúbrica puede reutilizarse o duplicarse para futuros talleres.

---

### HU-07: Calificación detallada por rúbrica y persistencia en SQLite
**Como** monitor académico,  
**quiero** asignar el puntaje obtenido en cada ítem de la rúbrica y añadir observaciones mientras pruebo el código del estudiante,  
**para** que la nota final se calcule automáticamente y quede guardada con todo su desglose en la base de datos.

**Criterios de Aceptación:**
- Formulario de calificación vinculado a la rúbrica del taller con cálculo automático de la nota final en tiempo real.
- Permite guardar comentarios por ítem y una retroalimentación general.
- Persiste en SQLite la nota total, el detalle JSON/relacional de cada ítem evaluado, la fecha de calificación y la referencia al directorio del código fuente del estudiante.

---

## Épica 4: Exportación y Dataset para Entrenamiento

### HU-08: Exportación de calificaciones a Excel en múltiples formatos
**Como** monitor académico,  
**quiero** exportar las notas del taller a un archivo `.xlsx` eligiendo entre formato institucional (solo código), formato completo (código y nombre) o formato anonimizado,  
**para** subir las notas al sistema de la universidad sin edición manual o generar reportes limpios.

**Criterios de Aceptación:**
- Selector de modo de exportación antes de descargar el `.xlsx`:
  1. **Solo código:** Código del estudiante, desglose opcional y nota final (sin nombres).
  2. **Completo:** Código, nombre completo, desglose por ítem de rúbrica, retroalimentación y nota final.
  3. **Anonimizado:** ID secuencial o hash sin código ni nombre, conservando el desglose y la nota.
- Permite configurar el formato decimal (punto o coma) y la escala de calificación antes de exportar.

---

### HU-09: Almacenamiento estructurado de código y notas para entrenamiento futuro
**Como** estudiante de Ciencia de Datos,  
**quiero** que la base de datos SQLite conserve la relación íntegra entre los archivos fuente de cada entrega (o su ruta persistente), el enunciado del taller, la rúbrica y las calificaciones detalladas,  
**para** exportar en el futuro un dataset limpio (JSONL/Parquet/CSV) que permita entrenar o evaluar modelos de calificación automática.

**Criterios de Aceptación:**
- Cada registro de evaluación en SQLite mantiene intacta la referencia a la carpeta local donde se almacenan los archivos originales del estudiante (sin borrarlos tras calificar).
- Incluye una opción de exportación de dataset de entrenamiento que empareja el código fuente concatenado del estudiante con los puntajes por criterio y comentarios de la rúbrica, excluyendo cualquier dato personal (nombre y código).
