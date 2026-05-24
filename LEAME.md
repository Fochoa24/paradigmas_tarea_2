# LEAME - Sistema de Gestión de Rutinas de Entrenamiento Personalizadas

Este proyecto es la solución a la **Tarea 2 de Paradigmas de Programación (PTEC102)**. Implementa un sistema con interfaz gráfica (Java Swing) para la administración y generación de rutinas deportivas personalizadas basadas en el nivel de intensidad y tipo de ejercicio, garantizando que no se repitan ejercicios en semanas consecutivas.

---

## 🛠️ Requisitos de Ejecución

* **Java Development Kit (JDK)**: Versión 17 o superior.
* **Sistema Operativo**: Multiplataforma (Windows, macOS, Linux).

---

## 🚀 Instrucciones para Compilar y Ejecutar

El proyecto se puede compilar y ejecutar directamente desde la terminal de comandos (consola) o importándolo en un IDE (como IntelliJ IDEA, Eclipse o VS Code).

### Desde la Consola de Comandos
Abra una terminal en la carpeta raíz del proyecto (`RutinasEntrenamiento`) y ejecute los siguientes comandos:

1. **Crear el directorio de salida (si no existe)**:
   ```bash
   mkdir out
   ```

2. **Compilar el código fuente**:
   ```bash
   javac -d out -sourcepath src src/app/Main.java
   ```
   *(Este comando compilará todas las dependencias del proyecto de forma recursiva).*

3. **Ejecutar la aplicación**:
   ```bash
   java -cp out app.Main
   ```

---

## 📂 Organización de los Datos en el Archivo CSV

El sistema permite cargar los ejercicios desde un archivo con extensión `.csv` o `.txt` con codificación **UTF-8**.

### Estructura de Columnas
Cada línea del archivo representa un ejercicio y contiene exactamente **7 campos** separados por comas:

```text
codigo,nombre,tipo,nivel,tiempoMin,semanaUltimoUso,descripcion
```

1. **código**: Código identificador único (ej. `C01`, `F01`). No puede estar vacío y es insensible a mayúsculas.
2. **nombre**: Nombre descriptivo del ejercicio.
3. **tipo**: Debe corresponder a uno de los tipos válidos (aceptados de forma tolerante):
   * `CARDIOVASCULAR`
   * `FUERZA`
4. **nivel**: Debe corresponder a uno de los niveles de intensidad definidos en el centro:
   * `BASICO` o `Básico`
   * `INTERMEDIO` o `Intermedio`
   * `AVANZADO` o `Avanzado`
   * `ALTO_RENDIMIENTO` o `Alto rendimiento`
5. **tiempoMin**: Tiempo estimado en minutos (entero positivo mayor que cero).
6. **semanaUltimoUso**: Número de la semana en la que el ejercicio fue incorporado a una rutina (entero mayor o igual a 0). El valor `0` indica que nunca se ha usado.
7. **descripción**: Explicación de la correcta ejecución del ejercicio. Va al final de la línea para permitir comas internas en el texto sin corromper la separación de campos.

*Nota: La primera línea puede contener encabezados; el cargador la omitirá automáticamente si detecta la palabra clave "codigo". Las líneas en blanco también se ignoran.*

---

## 🧠 Alcances y Supuestos de Diseño

1. **Persistencia en Memoria (Vector)**: Los ejercicios se cargan del archivo CSV y se mantienen en memoria durante toda la ejecución de la aplicación mediante una colección dinámica (`List<Ejercicio>`). De acuerdo con el enunciado, las actualizaciones de uso (`semanaUltimoUso`) se mantienen en memoria durante la ejecución y no se sobrescriben en el archivo CSV de origen.
2. **Validación Exhaustiva**: El sistema realiza las siguientes validaciones sobre el archivo:
   * **Archivo inexistente o ilegible**: Lanza `ArchivoNoEncontradoException`.
   * **Campos obligatorios incompletos**: Lanza `DatosIncompletosException` si el código, nombre, descripción o cualquier campo clave falta.
   * **Errores de formato**: Lanza `FormatoInvalidoException` si hay tipos/niveles desconocidos, números no válidos (tiempo negativo o menor a 1, semanas negativas) o si el archivo no tiene ejercicios válidos.
   * **Códigos Duplicados**: El cargador valida mediante una estructura hash (`Set`) que ningún ejercicio posea el mismo código que otro anterior en el archivo.
3. **Manejo de Errores mediante Excepciones**: Los errores en el backend no interrumpen la ejecución del programa. Se capturan mediante bloques `try-catch` y se notifican al frontend, el cual despliega mensajes explicativos a través de cuadros de diálogo interactivos (`JOptionPane`).
4. **Restricción de No Repetición**: Un ejercicio se considera no disponible para la semana `S` si su semana de último uso es exactamente `S - 1` (la semana inmediatamente anterior). Si el ejercicio se usó antes (por ejemplo, en `S - 2` o antes) o nunca se ha usado (`0`), está completamente disponible.
5. **Arquitectura Desacoplada (MVC + Observer)**:
   * **Backend**: `GestorEntrenamiento` actúa como el controlador y fachada de negocio. Procesa las solicitudes en un hilo secundario único (`ExecutorService`) para evitar que la interfaz de usuario se congele.
   * **Frontend**: Ventanas Swing que heredan de `JFrame`/`JDialog`. Son suscriptores reactivos que reciben notificaciones asíncronas desde el backend a través del hilo EDT (`SwingUtilities::invokeLater`), asegurando la integridad gráfica de Swing.
6. **Polimorfismo en Ejercicios**: Se utiliza una estructura polimórfica en los ejercicios. La clase abstracta `Ejercicio` define la interfaz común, y las clases `EjercicioCardiovascular` y `EjercicioFuerza` aportan comportamientos concretos como su foco deportivo específico.
