package backend.modelo;

/**
 * Objeto de datos (DTO) que agrupa los parámetros pedidos al usuario para generar
 * una rutina. La ventana de generación construye uno de estos objetos a partir de
 * los controles de la interfaz y lo envía al backend.
 *
 * <p>Centralizar los parámetros en una clase mantiene ordenadas las firmas de los
 * métodos (en lugar de pasar seis argumentos sueltos) y permite validar los datos
 * en un solo lugar.</p>
 */
public class SolicitudRutina {

    private final String cliente;
    private final int semanaActual;
    private final int cantidadCardio;
    private final NivelIntensidad nivelCardio;
    private final int cantidadFuerza;
    private final NivelIntensidad nivelFuerza;

    /**
     * @param cliente        nombre del cliente.
     * @param semanaActual   semana para la que se genera la rutina (>= 1).
     * @param cantidadCardio cantidad de ejercicios cardiovasculares deseados (>= 0).
     * @param nivelCardio    nivel de intensidad requerido para los cardiovasculares.
     * @param cantidadFuerza cantidad de ejercicios de fuerza deseados (>= 0).
     * @param nivelFuerza    nivel de intensidad requerido para los de fuerza.
     */
    public SolicitudRutina(String cliente, int semanaActual,
                           int cantidadCardio, NivelIntensidad nivelCardio,
                           int cantidadFuerza, NivelIntensidad nivelFuerza) {
        this.cliente = cliente;
        this.semanaActual = semanaActual;
        this.cantidadCardio = cantidadCardio;
        this.nivelCardio = nivelCardio;
        this.cantidadFuerza = cantidadFuerza;
        this.nivelFuerza = nivelFuerza;
    }

    public String getCliente() {
        return cliente;
    }

    public int getSemanaActual() {
        return semanaActual;
    }

    public int getCantidadCardio() {
        return cantidadCardio;
    }

    public NivelIntensidad getNivelCardio() {
        return nivelCardio;
    }

    public int getCantidadFuerza() {
        return cantidadFuerza;
    }

    public NivelIntensidad getNivelFuerza() {
        return nivelFuerza;
    }

    /** @return total de ejercicios solicitados (cardio + fuerza). */
    public int totalSolicitado() {
        return cantidadCardio + cantidadFuerza;
    }
}
