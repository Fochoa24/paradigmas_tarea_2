package backend.eventos;

/**
 * Mensaje que viaja del backend al frontend a través del mecanismo de
 * notificación-suscripción.
 *
 * <p>Una notificación lleva tres cosas:
 * <ul>
 *   <li>un {@link TipoNotificacion} que indica QUÉ ocurrió;</li>
 *   <li>un objeto {@code datos} (la "carga útil") con la información asociada
 *       —por ejemplo unas {@code Estadisticas}, una {@code Rutina} o un
 *       {@code EstadoNavegacion}—; y</li>
 *   <li>un {@code mensaje} de texto, usado sobre todo para describir errores.</li>
 * </ul>
 * El frontend usa el tipo para saber cómo interpretar {@code datos}.</p>
 */
public class Notificacion {

    private final TipoNotificacion tipo;
    private final Object datos;
    private final String mensaje;

    /** Crea una notificación con datos adjuntos (caso normal de éxito). */
    public Notificacion(TipoNotificacion tipo, Object datos) {
        this(tipo, datos, null);
    }

    /** Crea una notificación con datos y un mensaje de texto (p. ej. errores). */
    public Notificacion(TipoNotificacion tipo, Object datos, String mensaje) {
        this.tipo = tipo;
        this.datos = datos;
        this.mensaje = mensaje;
    }

    public TipoNotificacion getTipo() {
        return tipo;
    }

    /** @return la carga útil; el frontend la convierte al tipo esperado según {@link #getTipo()}. */
    public Object getDatos() {
        return datos;
    }

    public String getMensaje() {
        return mensaje;
    }
}
