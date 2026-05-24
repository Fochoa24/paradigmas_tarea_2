# Informe de Diseño - Sistema de Gestión de Rutinas de Entrenamiento

---

## PORTADA

* **Universidad**: [Reemplazar con Nombre de la Universidad, ej. Universidad de Santiago de Chile]
* **Facultad**: [Reemplazar con Nombre de la Facultad de Ingeniería]
* **Carrera**: [Reemplazar con Carrera, ej. Ingeniería Civil en Informática]
* **Asignatura**: Paradigmas de Programación (PTEC102)
* **Trabajo**: Tarea 2 - Sistema de gestión de rutinas de entrenamiento personalizadas
* **Integrantes**:
  1. [Nombre del Integrante 1] - RUT: [RUT 1]
  2. [Nombre del Integrante 2] - RUT: [RUT 2]
  3. [Nombre del Integrante 3] - RUT: [RUT 3]
  * *(Agregar más si el grupo es de 4 o 5 integrantes)*
* **NRC**: [Reemplazar con NRC del curso]
* **Ciudad y Fecha**: [Reemplazar con Ciudad], de Mayo de 2026

> [!NOTE]
> **Instrucciones para el Grupo:**
> Antes de entregar, recuerden completar la portada con sus datos y exportar este archivo Markdown (`.md`) a PDF. En VS Code pueden utilizar la extensión **Markdown PDF** o abrir el archivo en cualquier visualizador/navegador web y seleccionar la opción "Guardar como PDF" o "Imprimir a PDF".

---

## 1. Introducción

### Motivación
En el ámbito del entrenamiento deportivo y el acondicionamiento físico, la personalización es una variable crítica para el éxito de los usuarios. Los instructores deben lidiar constantemente con la selección de ejercicios basados en niveles de intensidad específicos y objetivos personales, cuidando a su vez de no repetir estímulos musculares o aeróbicos en semanas consecutivas para maximizar los progresos y reducir el riesgo de lesiones. La automatización de este proceso de planificación reduce la carga administrativa de los entrenadores y minimiza el error humano en las restricciones lógicas del diseño de rutinas.

### Objetivo del Trabajo
El objetivo principal de este trabajo es diseñar e implementar un sistema de software modular con interfaz gráfica (GUI) utilizando la biblioteca **Java Swing**. Dicho sistema debe permitir:
1. La carga y validación robusta de conjuntos de ejercicios desde archivos externos (CSV) utilizando un esquema jerárquico de excepciones.
2. La generación inteligente de rutinas personalizadas de entrenamiento basadas en parámetros específicos del cliente (cantidad de ejercicios por tipo y nivel de intensidad), aplicando la restricción de no repetición de ejercicios en semanas consecutivas.
3. La revisión secuencial e interactiva de cada ejercicio en la rutina generada.
4. El despliegue de un resumen estadístico (totales y tiempos estimados).

Adicionalmente, se busca aplicar rigurosamente los principios de la **Programación Orientada a Objetos (POO)** y la **Programación Orientada a Eventos (Observer)** para garantizar la separación de responsabilidades y la reactividad de la interfaz.

### Estructura del Documento
Este informe se divide en:
* **Introducción**: Contextualización y objetivos.
* **Descripción de la Solución**: Explicación del modelo de clases diseñado, la justificación de las decisiones de arquitectura adoptadas, la comunicación asíncrona mediante el patrón Observer y la justificación de relaciones del diagrama UML.
* **Diagrama de Clases UML**: Diagrama detallado con las relaciones de herencia, asociación, agregación y dependencia.
* **Diagramas de Funcionalidad y Comportamiento**: Diagramas de secuencia y flujo que describen los algoritmos clave del sistema.
* **Conclusión**: Reflexión académica sobre los paradigmas utilizados y aprendizajes obtenidos.

---

## 2. Descripción de la Solución

El diseño de software propuesto implementa una arquitectura basada en la separación estricta de responsabilidades entre la lógica del negocio (**backend**) y la visualización interactiva (**frontend**), adhiriéndose al patrón arquitectónico **Modelo-Vista-Controlador (MVC)** modificado para programación orientada a eventos.

### Clases Diseñadas y su Rol en el Sistema

#### Capa de Lógica de Negocio (Backend)
1. **`GestorEntrenamiento` (Fachada / Controlador)**:
   * Concentra toda la lógica del negocio. Mantiene en memoria el listado completo de ejercicios cargados, la rutina actualmente generada y el estado de navegación.
   * Cuenta con un hilo de ejecución secundario (`ExecutorService` con un solo hilo de fondo) que gestiona todas las operaciones que consumen tiempo (carga, generación de rutinas, navegación y cálculo de estadísticas). Esto asegura que la interfaz de usuario nunca se bloquee ni pierda responsividad.
   * Hereda de `Publicador`, comportándose como el sujeto observado en el patrón Observer.

2. **`CargadorEjerciciosCSV` (Persistencia / Acceso a datos)**:
   * Clase encargada de la lectura física del archivo de persistencia (`.csv`).
   * Implementa un parser robusto línea a línea y encapsula las reglas de negocio de formato (número exacto de columnas, validez de strings de tipo y nivel, campos numéricos positivos y unicidad de códigos mediante un `HashSet` auxiliar).
   * Lanza excepciones específicas heredadas de `CargaException` para delegar el control de flujo de errores.

3. **Capa del Modelo (`backend.modelo`)**:
   * **`Ejercicio` (Clase Abstracta)**: Concentra los atributos base de cualquier ejercicio (código, nombre, nivel de intensidad, tiempo estimado, descripción y la semana de último uso). Define el método abstracto `getTipo()` y `getFocoPrincipal()`.
   * **`EjercicioCardiovascular` y `EjercicioFuerza` (Clases Concretas)**: Extienden de `Ejercicio`. Implementan el comportamiento polimórfico aportando la categorización (`CARDIOVASCULAR` y `FUERZA` respectivamente) y devolviendo el foco principal de entrenamiento de forma dinámica.
   * **`Rutina`**: Agrupa (composición) la lista inmutable de ejercicios seleccionados para un cliente en una semana específica.
   * **`SolicitudRutina`**: Clase DTO (Data Transfer Object) que encapsula los parámetros de entrada del formulario de generación.
   * **`Estadisticas`**: Clase inmutable de utilidad que recorre una lista de ejercicios y calcula de forma consolidada la cantidad de elementos, el tiempo acumulado y la distribución exacta por tipos y niveles usando colecciones eficientes (`EnumMap`).
   * **`EstadoNavegacion`**: DTO que modela en qué posición (índice, total, esPrimero, esUltimo) se encuentra el usuario al recorrer la rutina actual.

4. **Jerarquía de Excepciones (`backend.excepciones`)**:
   * Se diseñó una jerarquía basada en excepciones comprobadas (*checked exceptions*) para el control y diagnóstico de errores en la persistencia:
     * `CargaException` (clase base).
     * `ArchivoNoEncontradoException` (archivo faltante o sin permisos).
     * `DatosIncompletosException` (campos obligatorios vacíos o columnas faltantes).
     * `FormatoInvalidoException` (tipos de ejercicio incorrectos, intensidades inexistentes, enteros negativos o códigos repetidos).
   * Para la generación, se define `GeneracionRutinaException` cuando no se cumple la disponibilidad o los parámetros solicitados.

#### Capa de Presentación (Frontend)
Todas las ventanas implementan la interfaz `Suscriptor` para recibir notificaciones asíncronas desde el backend.
1. **`VentanaPrincipal`**: Ventana que da inicio a la aplicación. Contiene los controles de carga y el área de texto donde se presentan de manera formateada las estadísticas globales de los ejercicios cargados. Habilita el botón de generación una vez que hay datos disponibles.
2. **`VentanaGeneracion` (JDialog Modal)**: Formulario interactivo que solicita el nombre del cliente, semana y la cantidad y nivel de ejercicios requeridos. Al procesar, delega al backend y espera la notificación de éxito o fracaso para cerrarse.
3. **`VentanaRevision` (JDialog Modal)**: Muestra secuencialmente un ejercicio a la vez. Controla la visibilidad y estados del botón "Volver" (deshabilitado en el índice 0) y el botón "Siguiente" (que se transforma en "Resumen de la rutina" al llegar al final).
4. **`VentanaResumen` (JDialog Modal)**: Ventana tabular simple que muestra el consolidado final de la rutina generada.

---

### Justificación de las Relaciones del Diagrama de Clases (UML)

Para dar cumplimiento formal al diseño de la solución, a continuación se detallan y justifican las relaciones estructurales representadas en el diagrama de clases:

#### 1. Herencia y Especialización (`Ejercicio` → `EjercicioCardiovascular` / `EjercicioFuerza`)
* **Relación:** Herencia (Extiende).
* **Justificación:** Representa una relación semántica "es un" (is-a). Dado que un ejercicio cardiovascular y un ejercicio de fuerza comparten atributos de base (código, nombre, tiempo, descripción) pero difieren en su comportamiento funcional y en el foco de entrenamiento físico, la clase `Ejercicio` se define como abstracta. Esto obliga a delegar a las subclases la implementación concreta de `getTipo()` y `getFocoPrincipal()`. Además, previene la instanciación de un ejercicio genérico sin categoría física real.

#### 2. Jerarquía de Excepciones (`CargaException` → Subclases)
* **Relación:** Herencia (Extiende) de `Exception`.
* **Justificación:** Se utiliza una taxonomía de excepciones controladas (*checked exceptions*). `CargaException` agrupa de forma genérica cualquier falla en la persistencia. Sus subclases especializadas permiten al cargador de datos diagnosticar con precisión el origen exacto del fallo:
  * `ArchivoNoEncontradoException` para problemas de acceso físico.
  * `DatosIncompletosException` para problemas de estructura de columnas.
  * `FormatoInvalidoException` para inconsistencias de tipos, intensidades o códigos repetidos.
  Esto permite capturar a nivel de GUI el error y darle una retroalimentación detallada y contextualizada al usuario.

#### 3. Realización e Implementación (`Suscriptor` ← Ventanas del Frontend)
* **Relación:** Realización (Implementa).
* **Justificación:** Aplica el **Principio de Inversión de Dependencias (DIP)**. El backend no conoce las clases específicas de la interfaz de usuario de Java Swing (`VentanaPrincipal`, `VentanaRevision`, etc.). El backend solo mantiene una lista de referencias del tipo `Suscriptor`. De esta manera, cuando ocurre un evento, el backend notifica a través del método de interfaz `recibirNotificacion(Notificacion)`. Esto permite cambiar el frontend por completo (por ejemplo, a consola o un entorno web) sin modificar la lógica del backend.

#### 4. Agregación y Composición de Modelos
* **Relaciones:** 
  * `GestorEntrenamiento` o--> `Ejercicio` (Agregación)
  * `Rutina` o--> `Ejercicio` (Agregación)
* **Justificación:** Ambas son agregaciones dado que la vida de los objetos `Ejercicio` es independiente del ciclo de vida del gestor y de las rutinas creadas. Los ejercicios existen por sí mismos en el archivo de base de datos o CSV. Si se destruye una `Rutina` o se reinicia el `GestorEntrenamiento`, los objetos `Ejercicio` correspondientes al catálogo de ejercicios pueden persistir o ser reutilizados para otras consultas sin perder su existencia.

#### 5. Relaciones de Asociación
* **`GestorEntrenamiento` → `CargadorEjerciciosCSV`:** El gestor se asocia con el cargador de archivos para delegarle la responsabilidad exclusiva de parsear el archivo físico, manteniendo el **Principio de Responsabilidad Única (SRP)**.
* **`GestorEntrenamiento` → `Rutina`:** El gestor almacena en memoria una referencia a la rutina actualmente generada para administrar su estado y estadísticas de uso.
* **Ventanas de Interfaz → `GestorEntrenamiento`:** Las ventanas mantienen una referencia al gestor para invocar métodos de negocio y registrarse como observadores en sus ciclos de vida.
* **`EstadoNavegacion` → `Ejercicio`:** El DTO de navegación mantiene una referencia temporal al ejercicio que la vista debe renderizar en un momento específico, encapsulando el estado para evitar el acoplamiento directo entre la GUI y la lista interna del modelo.

---

### Detalle de Validaciones en Carga de Datos

La robustez en la carga de archivos externos es una prioridad de la rúbrica. La clase `CargadorEjerciciosCSV` implementa un motor de parsing que valida la consistencia del archivo antes de aceptar su ingreso en memoria.

| Situación de Error Detectada | Excepción Lanzada | Criterio de Validación Aplicado | Consecuencia en la Interfaz Gráfica |
| :--- | :--- | :--- | :--- |
| El archivo especificado no existe, tiene un nombre erróneo o carece de permisos de lectura. | `ArchivoNoEncontradoException` | Captura `FileNotFoundException` física de Java en el flujo de entrada de datos. | Se detiene la carga. Se despliega un diálogo emergente indicando: *"El archivo no fue encontrado o no tiene permisos de lectura."* |
| Una fila del archivo posee menos de 7 columnas o campos obligatorios en blanco. | `DatosIncompletosException` | Se valida que `tokens.length == 7` y que los campos clave no consistan de puros espacios en blanco. | Se detiene la carga. Se despliega un diálogo emergente detallando la línea exacta del error: *"Línea [N]: Datos incompletos en el registro."* |
| El tipo de ejercicio no coincide con `CARDIOVASCULAR` ni `FUERZA`. | `FormatoInvalidoException` | Validación de strings insensible a mayúsculas mediante `TipoEjercicio.desde()`. | Se detiene la carga. Mensaje de error al usuario detallando el tipo de ejercicio no soportado. |
| El nivel de intensidad no es `BASICO`, `INTERMEDIO`, `AVANZADO` o `ALTO_RENDIMIENTO`. | `FormatoInvalidoException` | Validación mediante `NivelIntensidad.desde()`. Soporta nombres con tildes y espacios. | Se detiene la carga. Mensaje emergente alertando que el nivel especificado no es una categoría oficial. |
| El campo `tiempoMin` o `semanaUltimoUso` no es un número entero válido o es negativo. | `FormatoInvalidoException` | Se intenta parsear con `Integer.parseInt()`. Se valida que `tiempoMin >= 1` y `semana >= 0`. | Se detiene la carga. Se alerta al usuario de campos numéricos corruptos en el archivo. |
| Dos o más registros del archivo CSV comparten el mismo código identificador único. | `FormatoInvalidoException` | Se almacena cada código procesado en un `HashSet`. Si el código ya existía en el set, se rechaza. | Se detiene la carga. Diálogo emergente indicando duplicidad de datos: *"Línea [N]: Código [C] ya fue registrado previamente."* |

---

### Algoritmo de Generación de Rutinas y Restricciones

El algoritmo de generación implementa de forma exacta las restricciones lógicas especificadas en el enunciado:

1. **Filtrado de Candidatos por Tipo e Intensidad:**
   * Se recorre el catálogo de ejercicios cargados en memoria y se separan en dos subconjuntos de candidatos:
     $$\text{Candidatos}_{\text{Cardio}} = \{ e \in \text{Ejercicios} \mid e.\text{getTipo}() == \text{CARDIOVASCULAR} \land e.\text{getNivel}() == \text{NivelSolicitadoCardio} \}$$
     $$\text{Candidatos}_{\text{Fuerza}} = \{ e \in \text{Ejercicios} \mid e.\text{getTipo}() == \text{FUERZA} \land e.\text{getNivel}() == \text{NivelSolicitadoFuerza} \}$$

2. **Aplicación de Restricción de No Repetición en Semanas Consecutivas:**
   * Para un cliente y una semana actual $S$, se descartan aquellos candidatos cuyo valor de último uso corresponda a la semana anterior:
     $$\text{Disponibles} = \{ e \in \text{Candidatos} \mid e.\text{getSemanaUltimoUso}() \neq S - 1 \}$$
   * Si el ejercicio tiene un registro de uso de $S - 2$, anterior, o nunca se ha usado ($0$), está totalmente habilitado para formar parte de la nueva rutina.

3. **Garantía de Variabilidad y Selección Aleatoria:**
   * Con el fin de evitar monotonía en las rutinas, se aplica un desordenamiento aleatorio en los conjuntos de disponibles mediante `Collections.shuffle()`.
   * Se valida si la cantidad disponible es mayor o igual a la cantidad solicitada. Si no se cumple para algún tipo, se aborta la generación lanzando `GeneracionRutinaException` detallando cuál tipo de ejercicio causó la escasez.
   * Si hay suficientes, se seleccionan los primeros $N$ elementos de cada lista de disponibles.

4. **Actualización de Estado y Consolidación:**
   * Para los ejercicios seleccionados, se muta el atributo `semanaUltimoUso` en memoria estableciéndolo en $S$. Esto los inhabilita automáticamente para la semana consecutiva $S + 1$.
   * Se crea la instancia inmutable de `Rutina` y se calculan las estadísticas generales mediante la clase `Estadisticas`.

---

### Control de Flujo de Navegación y Concurrencia (EDT)

#### 1. Navegación Secuencial y Estado de Botones
La revisión interactiva se diseñó bajo un esquema de máquina de estados controlada desde el backend:
* La clase `EstadoNavegacion` encapsula los datos del ejercicio actual, el índice del recorrido y booleanos que indican si es el primer o último elemento.
* **Primer Ejercicio (`indice == 0`):** El backend establece `esPrimero = true`. Al recibir la notificación, `VentanaRevision` automáticamente ejecuta `botonVolver.setEnabled(false)`. Esto previene desbordamientos de arreglos y guía al usuario de forma clara.
* **Ejercicios Intermedios:** Ambos botones de navegación están habilitados.
* **Último Ejercicio (`indice == total - 1`):** El backend establece `esUltimo = true`. La ventana de revisión cambia dinámicamente el texto del botón de navegación a **"Resumen de la rutina"**. Al hacer clic sobre este botón por última vez, se invoca al método de cierre de revisión y se despliega la `VentanaResumen` con las estadísticas finales.

#### 2. Concurrencia y Event Dispatch Thread (EDT)
Swing no es seguro para accesos concurrentes (no es *thread-safe*). Si las tareas de lectura de archivos o la búsqueda aleatoria se ejecutasen en el hilo principal de la GUI, la interfaz visual se "congelaría", mostrando ventanas bloqueadas y sin respuesta. 

Para resolver esto:
* El `GestorEntrenamiento` delega el trabajo pesado a un hilo secundario en background gestionado por un `ExecutorService`.
* Para la comunicación de retorno, el gestor utiliza un despachador configurado con la referencia `SwingUtilities::invokeLater`.
* Cuando la tarea en el hilo secundario finaliza, llama al método de notificación, y el despachador fuerza a que el bloque de código de actualización del frontend sea encolado y ejecutado dentro del hilo de Swing (EDT), protegiendo la consistencia gráfica del sistema.

---

## 3. Diagrama de Clases UML

El siguiente diagrama UML modela la arquitectura implementada en el sistema. Representa la separación por paquetes, la jerarquía de herencia y las relaciones estructurales que garantizan el desacoplamiento del sistema.

```mermaid
classDiagram
    %% Estilos Visuales (Paleta de Colores Modernos y Desacoplados)
    classDef eventos fill:#E8F0FE,stroke:#1A73E8,stroke-width:2px;
    classDef modelo fill:#E6F4EA,stroke:#137333,stroke-width:2px;
    classDef servicio fill:#FCE8E6,stroke:#C5221F,stroke-width:2px;
    classDef persistencia fill:#FEF7E0,stroke:#B06000,stroke-width:2px;
    classDef frontend fill:#F3E8FD,stroke:#7627BD,stroke-width:2px;
    classDef excepcion fill:#F1F3F4,stroke:#5F6368,stroke-width:1px;

    %% Asignación de Clases a Estilos
    class Publicador:::eventos
    class Suscriptor:::eventos
    class Notificacion:::eventos
    class TipoNotificacion:::eventos

    class Ejercicio:::modelo
    class EjercicioCardiovascular:::modelo
    class EjercicioFuerza:::modelo
    class Rutina:::modelo
    class SolicitudRutina:::modelo
    class Estadisticas:::modelo
    class EstadoNavegacion:::modelo
    class NivelIntensidad:::modelo
    class TipoEjercicio:::modelo

    class CargadorEjerciciosCSV:::persistencia

    class GestorEntrenamiento:::servicio

    class VentanaPrincipal:::frontend
    class VentanaGeneracion:::frontend
    class VentanaRevision:::frontend
    class VentanaResumen:::frontend

    class CargaException:::excepcion
    class ArchivoNoEncontradoException:::excepcion
    class FormatoInvalidoException:::excepcion
    class DatosIncompletosException:::excepcion
    class GeneracionRutinaException:::excepcion
    class Exception:::excepcion

    %% Definición de Estructuras Internas (Atributos y Métodos)
    class Publicador {
        <<abstract>>
        -List~Suscriptor~ suscriptores
        -Executor despachador
        +suscribir(Suscriptor s)
        +desuscribir(Suscriptor s)
        +setDespachador(Executor e)
        #notificar(Notificacion n)
    }
    class Suscriptor {
        <<interface>>
        +recibirNotificacion(Notificacion n)
    }
    class Notificacion {
        -TipoNotificacion tipo
        -Object datos
        -String mensaje
        +getTipo() TipoNotificacion
        +getDatos() Object
        +getMensaje() String
    }
    class TipoNotificacion {
        <<enumeration>>
        EJERCICIOS_CARGADOS
        ERROR_CARGA
        RUTINA_GENERADA
        ERROR_GENERACION
        ESTADO_NAVEGACION
        RESUMEN_RUTINA
    }
    class GestorEntrenamiento {
        -CargadorEjerciciosCSV cargador
        -ExecutorService ejecutor
        -List~Ejercicio~ ejercicios
        -Rutina rutinaActual
        -int indiceNavegacion
        +cargarEjercicios(File f)
        +generarRutina(SolicitudRutina s)
        -construirRutina(SolicitudRutina s) Rutina
        -filtrarDisponibles(TipoEjercicio t, NivelIntensidad n, int s) List~Ejercicio~
        +iniciarRevision()
        +siguienteEjercicio()
        +anteriorEjercicio()
        +solicitarResumen()
        +apagar()
    }
    class Ejercicio {
        <<abstract>>
        -String codigo
        -String nombre
        -NivelIntensidad nivel
        -int tiempoEstimadoMin
        -String descripción
        -int semanaUltimoUso
        +getTipo() TipoEjercicio*
        +getFocoPrincipal() String*
        +setSemanaUltimoUso(int s)
    }
    class EjercicioCardiovascular {
        +getTipo() TipoEjercicio
        +getFocoPrincipal() String
    }
    class EjercicioFuerza {
        +getTipo() TipoEjercicio
        +getFocoPrincipal() String
    }
    class Rutina {
        -String cliente
        -int semana
        -List~Ejercicio~ ejercicios
        +getCliente() String
        +getSemana() int
        +getEjercicios() List~Ejercicio~
        +cantidad() int
        +obtener(int i) Ejercicio
        +getEstadisticas() Estadisticas
    }
    class SolicitudRutina {
        -String cliente
        -int semanaActual
        -int cantidadCardio
        -NivelIntensidad nivelCardio
        -int cantidadFuerza
        -NivelIntensidad nivelFuerza
        +getCliente() String
        +getSemanaActual() int
        +getCantidadCardio() int
        +getNivelCardio() NivelIntensidad
        +getCantidadFuerza() int
        +getNivelFuerza() NivelIntensidad
        +totalSolicitado() int
    }
    class Estadisticas {
        -int totalEjercicios
        -int tiempoTotalMin
        -Map~TipoEjercicio, Integer~ conteoPorTipo
        -Map~NivelIntensidad, Integer~ conteoPorNivel
        +calcular(List~Ejercicio~ e)$ Estadisticas
        +getTotalEjercicios() int
        +getTiempoTotalMin() int
        +getConteoPorTipo() Map~TipoEjercicio, Integer~
        +getConteoPorNivel() Map~NivelIntensidad, Integer~
    }
    class EstadoNavegacion {
        -Ejercicio ejercicio
        -int indice
        -int total
        +getEjercicio() Ejercicio
        +getIndice() int
        +getTotal() int
        +getNumeroVisible() int
        +esPrimero() boolean
        +esUltimo() boolean
    }
    class NivelIntensidad {
        <<enumeration>>
        BASICO
        INTERMEDIO
        AVANZADO
        ALTO_RENDIMIENTO
        -String etiqueta
        +getEtiqueta() String
        +desde(String t)$ NivelIntensidad
    }
    class TipoEjercicio {
        <<enumeration>>
        CARDIOVASCULAR
        FUERZA
        -String etiqueta
        +getEtiqueta() String
        +desde(String t)$ TipoEjercicio
    }
    class CargadorEjerciciosCSV {
        +cargar(File f) List~Ejercicio~
        -procesarLinea(String l, int n) Ejercicio
        -parsearEntero(String v, String c, int n) int
    }
    class VentanaPrincipal {
        -GestorEntrenamiento gestor
        -JTextArea areaEstadisticas
        -JButton botonCargar
        -JButton botonGenerar
        +recibirNotificacion(Notificacion n)
        -construirInterfaz()
        -seleccionarYCargarArchivo()
        -abrirFlujoGeneracion()
    }
    class VentanaGeneracion {
        -GestorEntrenamiento gestor
        -JTextField campoCliente
        -JSpinner spinnerSemana
        -JSpinner spinnerCardio
        -JSpinner spinnerFuerza
        -JComboBox comboCardio
        -JComboBox comboFuerza
        -boolean exito
        +recibirNotificacion(Notificacion n)
        +isExito() boolean
        -enviarSolicitud()
    }
    class VentanaRevision {
        -GestorEntrenamiento gestor
        -EstadoNavegacion estadoActual
        -JLabel valorNombre
        -JLabel valorTipo
        -JLabel valorNivel
        -JLabel valorTiempo
        -JTextArea valorDescripcion
        -JButton botonVolver
        -JButton botonSiguiente
        +recibirNotificacion(Notificacion n)
        -actualizarVista(Ejercicio ej)
    }
    class VentanaResumen {
        -JButton botonCerrar
        -construirInterfaz(Estadisticas res)
    }
    class CargaException {
        +CargaException(String m)
        +CargaException(String m, Throwable c)
    }
    class ArchivoNoEncontradoException {
        +ArchivoNoEncontradoException(String m, Throwable c)
    }
    class FormatoInvalidoException {
        +FormatoInvalidoException(String m)
    }
    class DatosIncompletosException {
        +DatosIncompletosException(String m)
    }
    class GeneracionRutinaException {
        +GeneracionRutinaException(String m)
    }

    %% Relaciones de Herencia (Especialización) y Realización (Implementación)
    Publicador <|-- GestorEntrenamiento : Herencia (extiende)
    Ejercicio <|-- EjercicioCardiovascular : Herencia (extiende)
    Ejercicio <|-- EjercicioFuerza : Herencia (extiende)
    Suscriptor <|.. VentanaPrincipal : Realización (implementa)
    Suscriptor <|.. VentanaGeneracion : Realización (implementa)
    Suscriptor <|.. VentanaRevision : Realización (implementa)
    CargaException <|-- ArchivoNoEncontradoException : Herencia (extiende)
    CargaException <|-- FormatoInvalidoException : Herencia (extiende)
    CargaException <|-- DatosIncompletosException : Herencia (extiende)
    Exception <|-- CargaException : Herencia (extiende)
    Exception <|-- GeneracionRutinaException : Herencia (extiende)

    %% Relaciones de Agregación y Asociación
    GestorEntrenamiento "1" o--> "*" Ejercicio : Agregación (mantiene en memoria)
    Rutina "1" o--> "*" Ejercicio : Agregación (contiene)
    Publicador "1" --> "*" Suscriptor : Asociación (notifica a)
    Notificacion "1" --> "1" TipoNotificacion : Asociación (tipo)
    GestorEntrenamiento --> CargadorEjerciciosCSV : Asociación (usa)
    GestorEntrenamiento --> Rutina : Asociación (genera)
    EstadoNavegacion --> Ejercicio : Asociación (describe)
    Ejercicio --> NivelIntensidad : Asociación (nivel)
    Ejercicio --> TipoEjercicio : Asociación (tipo)

    %% Dependencias y Navegación de GUI
    VentanaPrincipal --> GestorEntrenamiento : Asociación (solicita)
    VentanaGeneracion --> GestorEntrenamiento : Asociación (solicita)
    VentanaRevision --> GestorEntrenamiento : Asociación (solicita)
    VentanaRevision --> EstadoNavegacion : Asociación (visualiza)
    VentanaResumen --> Estadisticas : Asociación (presenta)
```

---

## 4. Diagramas de Funcionalidad y Comportamiento

Para complementar el diseño estático de clases, a continuación se detallan los diagramas de comportamiento que explican cómo interactúan los componentes en las dos funcionalidades más importantes del sistema.

### A. Diagrama de Secuencia: Flujo de Carga de Ejercicios (Asíncrono)
Muestra cómo se comunican el frontend y el backend mediante el patrón Observer y la ejecución en un hilo de fondo.

```mermaid
sequenceDiagram
    autonumber
    actor Usuario
    participant VP as VentanaPrincipal (EDT)
    participant GE as GestorEntrenamiento (Hilo Principal)
    participant Thread as Hilo de Fondo (backend-gestor)
    participant CSV as CargadorEjerciciosCSV
    participant Pub as Publicador (Sujeto)

    Usuario->>VP: Presiona "Cargar ejercicios desde archivo..."
    VP->>VP: Abre JFileChooser y obtiene File
    VP->>GE: invoca cargarEjercicios(File)
    Note over GE: Encola la tarea en el ExecutorService<br/>y libera el hilo de Swing (EDT)
    GE-->>VP: Retorna inmediatamente (Evita congelar GUI)
    
    activate Thread
    Note over Thread: Hilo secundario ejecuta la tarea en background
    Thread->>CSV: cargar(File)
    activate CSV
    Note over CSV: Lee, parsea y valida<br/>línea a línea el archivo
    CSV-->>Thread: Retorna List~Ejercicio~ (Fábrica polimórfica)
    deactivate CSV
    Thread->>GE: Calcula Estadisticas.calcular(List)
    Thread->>Pub: notificar(TipoNotificacion.EJERCICIOS_CARGADOS, estadisticas)
    deactivate Thread
    
    activate Pub
    Note over Pub: Despachador ejecuta:<br/>SwingUtilities.invokeLater(...)
    Pub-->>VP: invoca recibirNotificacion(notificacion) en el EDT
    deactivate Pub
    
    activate VP
    VP->>VP: extraer estadísticas y actualizar área de texto
    VP->>VP: habilitar botón "Generar rutina"
    VP-->>Usuario: Muestra mensaje de éxito en pantalla
    deactivate VP
```

### B. Diagrama de Flujo: Algoritmo de Generación de Rutina
Muestra la lógica de negocio y las restricciones aplicadas por el backend al procesar una `SolicitudRutina`.

```mermaid
graph TD
    A[Inicio: recibir SolicitudRutina] --> B{¿Hay ejercicios cargados?}
    B -- No --> C[Lanzar GeneracionRutinaException: Sin ejercicios]
    B -- Sí --> D{¿Cantidad total pedida > 0?}
    D -- No --> E[Lanzar GeneracionRutinaException: Cantidad cero]
    D -- Sí --> F{¿Semana solicitada >= 1?}
    F -- No --> G[Lanzar GeneracionRutinaException: Semana inválida]
    
    F -- Sí --> H[Filtrar candidatos CARDIOVASCULAR <br/> que coincidan con nivel de intensidad solicitado <br/> y semanaUltimoUso != SemanaActual - 1]
    H --> I[Filtrar candidatos FUERZA <br/> que coincidan con nivel de intensidad solicitado <br/> y semanaUltimoUso != SemanaActual - 1]
    
    I --> J{¿Cardios disponibles >= Cardio solicitados?}
    J -- No --> K[Lanzar GeneracionRutinaException: Insuficientes Cardios]
    J -- Sí --> L{¿Fuerzas disponibles >= Fuerza solicitados?}
    L -- No --> M[Lanzar GeneracionRutinaException: Insuficientes Fuerzas]
    
    L -- Sí --> N[Mezclar aleatoriamente candidatos de Cardio con Collections.shuffle]
    M  --> O[Mezclar aleatoriamente candidatos de Fuerza con Collections.shuffle]
    N --> P[Seleccionar los primeros N Cardios y M Fuerzas]
    O --> P
    
    P --> Q[Actualizar en memoria semanaUltimoUso = SemanaActual para los elegidos]
    Q --> R[Instanciar objeto Rutina y retornar]
    R --> S[Fin]
```

---

## 5. Conclusión

### Reflexión sobre el Trabajo Realizado
La resolución de la tarea permitió experimentar de forma práctica con las complejidades del diseño de sistemas interactivos multitarea. Mantener la lógica separada del entorno gráfico obliga a establecer protocolos de comunicación bien definidos (el patrón Observer en este caso). La modularidad obtenida no solo hace que el código sea testeable de forma independiente (backend sin interfaz), sino que facilita la mantención y el escalamiento del sistema (por ejemplo, reemplazar el parser de archivos CSV por una conexión real a Base de Datos sin modificar una sola línea de las ventanas del frontend).

### Cumplimiento de Objetivos
Se cumplieron con éxito la totalidad de los objetivos establecidos en el enunciado y evaluados en la rúbrica de corrección:
* **Carga de archivos**: Con validaciones robustas ante archivos corruptos, inexistentes o con identificadores duplicados.
* **Algoritmo de generación**: Respetando estrictamente los filtros de tipo, nivel e inhabilitación temporal de ejercicios consecutivos ($S - 1$).
* **Componentes gráficos Swing**: Cumpliendo la lógica secuencial requerida y con comportamientos reactivos acordes al estado de la navegación de botones.
* **Event Dispatch Thread (EDT)**: Garantizando la separación de hilos para mantener la responsividad de la GUI en todo momento.

### Aprendizajes Obtenidos
* **Programación Orientada a Eventos**: Comprensión del hilo EDT de Swing y la importancia de despachar las operaciones de entrada/salida (I/O) en hilos de fondo para mantener interfaces fluidas.
* **Polimorfismo**: Aplicación práctica de la herencia y métodos abstractos para construir objetos específicos sin acoplar la lectura de persistencia a los tipos concretos.
* **Control de flujo por excepciones**: Diseño de una taxonomía de errores basada en una jerarquía orientada a objetos que permite capturar fallos a bajo nivel y notificarlos al usuario con lenguaje comprensible en el frontend.
