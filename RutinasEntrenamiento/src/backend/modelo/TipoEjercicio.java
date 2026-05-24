package backend.modelo;

/**
 * Enumeración de los tipos de ejercicio que maneja el centro de entrenamiento.
 *
 * <p>El enunciado define dos tipos: ejercicios cardiovasculares y ejercicios de
 * fuerza. Usar un {@code enum} (en lugar de cadenas de texto sueltas) garantiza
 * que el tipo siempre sea uno de los valores válidos y evita errores de tipeo.</p>
 */
public enum TipoEjercicio {

    /** Ejercicio orientado al sistema cardiorrespiratorio (resistencia aeróbica). */
    CARDIOVASCULAR("Cardiovascular"),

    /** Ejercicio orientado al desarrollo de fuerza / masa muscular. */
    FUERZA("Fuerza");

    /** Texto legible que se muestra en la interfaz gráfica. */
    private final String etiqueta;

    TipoEjercicio(String etiqueta) {
        this.etiqueta = etiqueta;
    }

    /** @return el texto legible para mostrar al usuario (ej. "Cardiovascular"). */
    public String getEtiqueta() {
        return etiqueta;
    }

    /**
     * Convierte un texto del archivo CSV en un valor del enum, de forma tolerante
     * (ignora mayúsculas/minúsculas y espacios sobrantes).
     *
     * @param texto valor leído desde el archivo (ej. "cardiovascular", "FUERZA").
     * @return el {@link TipoEjercicio} correspondiente.
     * @throws IllegalArgumentException si el texto no corresponde a ningún tipo válido.
     */
    public static TipoEjercicio desde(String texto) {
        if (texto != null) {
            String t = texto.trim().toUpperCase();
            for (TipoEjercicio tipo : values()) {
                if (tipo.name().equals(t) || tipo.etiqueta.equalsIgnoreCase(texto.trim())) {
                    return tipo;
                }
            }
        }
        throw new IllegalArgumentException("Tipo de ejercicio no reconocido: \"" + texto + "\"");
    }

    @Override
    public String toString() {
        return etiqueta;
    }
}
