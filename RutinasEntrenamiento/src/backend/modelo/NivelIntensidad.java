package backend.modelo;

/**
 * Niveles de intensidad (exigencia) que maneja el centro de entrenamiento.
 *
 * <p>El enunciado define cuatro niveles. Se modelan como {@code enum} y se ordenan
 * de menor a mayor exigencia; ese orden (el ordinal del enum) puede usarse a futuro
 * para comparar dificultades.</p>
 */
public enum NivelIntensidad {

    BASICO("Básico"),
    INTERMEDIO("Intermedio"),
    AVANZADO("Avanzado"),
    ALTO_RENDIMIENTO("Alto rendimiento");

    /** Texto legible para mostrar en la interfaz gráfica. */
    private final String etiqueta;

    NivelIntensidad(String etiqueta) {
        this.etiqueta = etiqueta;
    }

    /** @return el texto legible (ej. "Alto rendimiento"). */
    public String getEtiqueta() {
        return etiqueta;
    }

    /**
     * Convierte un texto del archivo CSV en un nivel, de forma tolerante.
     * Acepta tanto el nombre interno ("ALTO_RENDIMIENTO") como la etiqueta
     * ("Alto rendimiento"), ignorando mayúsculas/minúsculas y espacios.
     *
     * @param texto valor leído desde el archivo.
     * @return el {@link NivelIntensidad} correspondiente.
     * @throws IllegalArgumentException si el texto no corresponde a ningún nivel válido.
     */
    public static NivelIntensidad desde(String texto) {
        if (texto != null) {
            String limpio = texto.trim();
            String normalizado = limpio.toUpperCase().replace(' ', '_');
            for (NivelIntensidad nivel : values()) {
                if (nivel.name().equals(normalizado) || nivel.etiqueta.equalsIgnoreCase(limpio)) {
                    return nivel;
                }
            }
        }
        throw new IllegalArgumentException("Nivel de intensidad no reconocido: \"" + texto + "\"");
    }

    @Override
    public String toString() {
        return etiqueta;
    }
}
