package backend.modelo;

/**
 * Ejercicio de fuerza: subclase concreta de {@link Ejercicio}.
 *
 * <p>Hereda los atributos comunes y define su tipo como {@link TipoEjercicio#FUERZA}
 * y su foco en el desarrollo muscular.</p>
 */
public class EjercicioFuerza extends Ejercicio {

    public EjercicioFuerza(String codigo, String nombre, NivelIntensidad nivel,
                           int tiempoEstimadoMin, String descripcion, int semanaUltimoUso) {
        super(codigo, nombre, nivel, tiempoEstimadoMin, descripcion, semanaUltimoUso);
    }

    @Override
    public TipoEjercicio getTipo() {
        return TipoEjercicio.FUERZA;
    }

    @Override
    public String getFocoPrincipal() {
        return "Desarrollo de fuerza y masa muscular";
    }
}
