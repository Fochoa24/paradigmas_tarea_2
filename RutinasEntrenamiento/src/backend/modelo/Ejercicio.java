package backend.modelo;

/**
 * Clase abstracta que representa un ejercicio del centro de entrenamiento.
 *
 * <p><b>Decisión de diseño (POO):</b> {@code Ejercicio} es abstracta y concentra
 * todos los atributos comunes exigidos por el enunciado (código, nombre, nivel,
 * tiempo estimado, descripción y semana de último uso). El <i>tipo</i> de ejercicio
 * NO se guarda como un atributo de texto, sino que se determina por la subclase
 * concreta ({@link EjercicioCardiovascular} o {@link EjercicioFuerza}) a través del
 * método abstracto {@link #getTipo()}. Esto aplica herencia y polimorfismo: cada
 * subclase "sabe" qué tipo es y aporta su propio foco de entrenamiento.</p>
 *
 * <p>Los atributos se mantienen privados (encapsulamiento) y se exponen mediante
 * getters; sólo {@code semanaUltimoUso} es modificable, porque cambia cuando el
 * ejercicio se incorpora a una nueva rutina.</p>
 */
public abstract class Ejercicio {

    private final String codigo;        // Código identificador único del ejercicio.
    private final String nombre;        // Nombre del ejercicio.
    private final NivelIntensidad nivel;// Nivel de intensidad asociado.
    private final int tiempoEstimadoMin;// Tiempo estimado de ejecución, en minutos.
    private final String descripcion;   // Descripción de la ejecución esperada.
    private int semanaUltimoUso;        // Semana en la que fue usado por última vez.

    /**
     * Constructor base, invocado por las subclases mediante {@code super(...)}.
     *
     * @param codigo            código identificador (no vacío).
     * @param nombre            nombre del ejercicio (no vacío).
     * @param nivel             nivel de intensidad.
     * @param tiempoEstimadoMin tiempo estimado en minutos (mayor que cero).
     * @param descripcion       descripción de la ejecución.
     * @param semanaUltimoUso   semana en que se usó por última vez (0 si nunca).
     */
    protected Ejercicio(String codigo, String nombre, NivelIntensidad nivel,
                        int tiempoEstimadoMin, String descripcion, int semanaUltimoUso) {
        this.codigo = codigo;
        this.nombre = nombre;
        this.nivel = nivel;
        this.tiempoEstimadoMin = tiempoEstimadoMin;
        this.descripcion = descripcion;
        this.semanaUltimoUso = semanaUltimoUso;
    }

    /**
     * Tipo del ejercicio. Lo define cada subclase concreta (polimorfismo).
     * @return el {@link TipoEjercicio} de este ejercicio.
     */
    public abstract TipoEjercicio getTipo();

    /**
     * Foco principal de entrenamiento, específico de cada tipo de ejercicio.
     * Se muestra como información adicional en la ventana de revisión.
     * @return descripción breve del objetivo físico que trabaja el ejercicio.
     */
    public abstract String getFocoPrincipal();

    // ----- Getters (encapsulamiento) -----

    public String getCodigo() {
        return codigo;
    }

    public String getNombre() {
        return nombre;
    }

    public NivelIntensidad getNivel() {
        return nivel;
    }

    public int getTiempoEstimadoMin() {
        return tiempoEstimadoMin;
    }

    public String getDescripcion() {
        return descripcion;
    }

    public int getSemanaUltimoUso() {
        return semanaUltimoUso;
    }

    /**
     * Actualiza la semana de último uso. Se invoca cuando el ejercicio se
     * incorpora a una rutina, para poder aplicar la restricción de no repetición
     * en semanas consecutivas en futuras generaciones.
     *
     * @param semana semana en la que se está usando ahora el ejercicio.
     */
    public void setSemanaUltimoUso(int semana) {
        this.semanaUltimoUso = semana;
    }

    /**
     * Dos ejercicios se consideran iguales si comparten el mismo código
     * identificador. Esto facilita evitar duplicados en el arreglo cargado.
     */
    @Override
    public boolean equals(Object obj) {
        if (this == obj) return true;
        if (!(obj instanceof Ejercicio)) return false;
        return codigo.equalsIgnoreCase(((Ejercicio) obj).codigo);
    }

    @Override
    public int hashCode() {
        return codigo.toLowerCase().hashCode();
    }

    @Override
    public String toString() {
        return codigo + " - " + nombre + " (" + getTipo() + ", " + nivel + ")";
    }
}
