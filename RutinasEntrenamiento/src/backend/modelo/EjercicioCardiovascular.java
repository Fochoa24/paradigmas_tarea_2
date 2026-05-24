package backend.modelo;

/**
 * Ejercicio cardiovascular: subclase concreta de {@link Ejercicio}.
 *
 * <p>Hereda todos los atributos comunes y sólo define su comportamiento propio:
 * el tipo es {@link TipoEjercicio#CARDIOVASCULAR} y su foco principal es la
 * resistencia aeróbica. Demuestra herencia + polimorfismo.</p>
 */
public class EjercicioCardiovascular extends Ejercicio {

    public EjercicioCardiovascular(String codigo, String nombre, NivelIntensidad nivel,
                                   int tiempoEstimadoMin, String descripcion, int semanaUltimoUso) {
        // Reutiliza el constructor de la clase base.
        super(codigo, nombre, nivel, tiempoEstimadoMin, descripcion, semanaUltimoUso);
    }

    @Override
    public TipoEjercicio getTipo() {
        return TipoEjercicio.CARDIOVASCULAR;
    }

    @Override
    public String getFocoPrincipal() {
        return "Sistema cardiorrespiratorio y resistencia aeróbica";
    }
}
