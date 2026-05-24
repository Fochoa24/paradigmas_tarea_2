package backend.eventos;

/**
 * Tipos de notificación que el backend puede enviar al frontend.
 *
 * <p>Cada vez que el backend termina de procesar una acción, publica una
 * {@link Notificacion} con uno de estos tipos. El frontend, al recibirla, usa el
 * tipo para decidir cómo reaccionar (qué ventana actualizar o abrir).</p>
 */
public enum TipoNotificacion {

    /** Los ejercicios se cargaron correctamente. El dato adjunto son las estadísticas. */
    EJERCICIOS_CARGADOS,

    /** Ocurrió un error al cargar el archivo. El dato adjunto es el mensaje de error. */
    ERROR_CARGA,

    /** La rutina se generó correctamente. El dato adjunto es la rutina creada. */
    RUTINA_GENERADA,

    /** Ocurrió un error al generar la rutina. El dato adjunto es el mensaje de error. */
    ERROR_GENERACION,

    /** Cambió el ejercicio que se está revisando. El dato adjunto es el estado de navegación. */
    ESTADO_NAVEGACION,

    /** Se solicitó el resumen de la rutina. El dato adjunto son las estadísticas de la rutina. */
    RESUMEN_RUTINA
}
