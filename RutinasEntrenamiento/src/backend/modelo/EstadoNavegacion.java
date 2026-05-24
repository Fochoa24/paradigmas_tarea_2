package backend.modelo;

/**
 * Objeto de datos (DTO) que describe el estado de navegación dentro de la rutina
 * mientras el usuario la revisa ejercicio por ejercicio.
 *
 * <p>El backend es el dueño del estado de navegación (qué ejercicio se está viendo);
 * cada vez que cambia, envía uno de estos objetos al frontend para que la ventana
 * de revisión se actualice. Incluye los datos derivados que la interfaz necesita
 * para habilitar/deshabilitar botones, evitando que el frontend tenga que calcularlos.</p>
 */
public class EstadoNavegacion {

    private final Ejercicio ejercicio; // Ejercicio que se está mostrando.
    private final int indice;          // Posición actual (0-based).
    private final int total;           // Cantidad total de ejercicios en la rutina.

    public EstadoNavegacion(Ejercicio ejercicio, int indice, int total) {
        this.ejercicio = ejercicio;
        this.indice = indice;
        this.total = total;
    }

    public Ejercicio getEjercicio() {
        return ejercicio;
    }

    public int getIndice() {
        return indice;
    }

    public int getTotal() {
        return total;
    }

    /** @return número del ejercicio en base 1, para mostrar "Ejercicio X de Y". */
    public int getNumeroVisible() {
        return indice + 1;
    }

    /** @return true si es el primer ejercicio (el botón "Volver" debe deshabilitarse). */
    public boolean esPrimero() {
        return indice == 0;
    }

    /** @return true si es el último ejercicio (el botón "Siguiente" pasa a "Resumen de la rutina"). */
    public boolean esUltimo() {
        return indice == total - 1;
    }
}
