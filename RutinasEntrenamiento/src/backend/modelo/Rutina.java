package backend.modelo;

import java.util.Collections;
import java.util.List;

/**
 * Representa una rutina de entrenamiento generada para un cliente y una semana.
 *
 * <p>Una rutina agrupa (composición) un conjunto de {@link Ejercicio} seleccionados.
 * Conoce a qué cliente pertenece y en qué semana se generó, datos necesarios para
 * la restricción de no repetición en semanas consecutivas.</p>
 */
public class Rutina {

    private final String cliente;
    private final int semana;
    private final List<Ejercicio> ejercicios;

    /**
     * @param cliente    nombre del cliente al que pertenece la rutina.
     * @param semana     semana para la cual se genera la rutina.
     * @param ejercicios ejercicios que componen la rutina (en orden de presentación).
     */
    public Rutina(String cliente, int semana, List<Ejercicio> ejercicios) {
        this.cliente = cliente;
        this.semana = semana;
        this.ejercicios = ejercicios;
    }

    public String getCliente() {
        return cliente;
    }

    public int getSemana() {
        return semana;
    }

    /** @return la lista de ejercicios en modo solo lectura (no se puede modificar desde fuera). */
    public List<Ejercicio> getEjercicios() {
        return Collections.unmodifiableList(ejercicios);
    }

    /** @return cantidad de ejercicios de la rutina. */
    public int cantidad() {
        return ejercicios.size();
    }

    /** @return el ejercicio en la posición indicada (0-based). */
    public Ejercicio obtener(int indice) {
        return ejercicios.get(indice);
    }

    /**
     * @return las estadísticas (conteos y tiempo total) de los ejercicios de la
     *         rutina, reutilizando la misma lógica que la pantalla de carga.
     */
    public Estadisticas getEstadisticas() {
        return Estadisticas.calcular(ejercicios);
    }
}
