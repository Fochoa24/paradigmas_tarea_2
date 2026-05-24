package backend.modelo;

import java.util.EnumMap;
import java.util.List;
import java.util.Map;

/**
 * Objeto de datos (DTO) con las estadísticas calculadas sobre un conjunto de
 * ejercicios. Se reutiliza en dos lugares:
 * <ul>
 *   <li>Tras la <b>carga</b>: estadísticas de todos los ejercicios disponibles.</li>
 *   <li>En el <b>resumen</b> de la rutina: estadísticas de los ejercicios elegidos.</li>
 * </ul>
 *
 * <p>Como ambos casos requieren exactamente los mismos cálculos (total, tiempo
 * total, conteo por tipo y conteo por nivel), una sola clase evita duplicar lógica.</p>
 */
public class Estadisticas {

    private final int totalEjercicios;
    private final int tiempoTotalMin;
    private final Map<TipoEjercicio, Integer> conteoPorTipo;
    private final Map<NivelIntensidad, Integer> conteoPorNivel;

    private Estadisticas(int totalEjercicios, int tiempoTotalMin,
                         Map<TipoEjercicio, Integer> conteoPorTipo,
                         Map<NivelIntensidad, Integer> conteoPorNivel) {
        this.totalEjercicios = totalEjercicios;
        this.tiempoTotalMin = tiempoTotalMin;
        this.conteoPorTipo = conteoPorTipo;
        this.conteoPorNivel = conteoPorNivel;
    }

    /**
     * Calcula las estadísticas a partir de una lista de ejercicios.
     * Recorre la lista una sola vez acumulando los totales y los conteos.
     *
     * @param ejercicios lista de ejercicios (no nula).
     * @return un objeto {@link Estadisticas} inmutable con los resultados.
     */
    public static Estadisticas calcular(List<Ejercicio> ejercicios) {
        // EnumMap es eficiente cuando las claves son valores de un enum.
        Map<TipoEjercicio, Integer> porTipo = new EnumMap<>(TipoEjercicio.class);
        Map<NivelIntensidad, Integer> porNivel = new EnumMap<>(NivelIntensidad.class);
        int tiempo = 0;

        for (Ejercicio e : ejercicios) {
            tiempo += e.getTiempoEstimadoMin();
            // merge: si la clave no existe la inicia en 1; si existe, suma 1.
            porTipo.merge(e.getTipo(), 1, Integer::sum);
            porNivel.merge(e.getNivel(), 1, Integer::sum);
        }
        return new Estadisticas(ejercicios.size(), tiempo, porTipo, porNivel);
    }

    public int getTotalEjercicios() {
        return totalEjercicios;
    }

    public int getTiempoTotalMin() {
        return tiempoTotalMin;
    }

    /** @return cantidad de ejercicios del tipo indicado (0 si no hay). */
    public int getConteoTipo(TipoEjercicio tipo) {
        return conteoPorTipo.getOrDefault(tipo, 0);
    }

    /** @return cantidad de ejercicios del nivel indicado (0 si no hay). */
    public int getConteoNivel(NivelIntensidad nivel) {
        return conteoPorNivel.getOrDefault(nivel, 0);
    }
}
