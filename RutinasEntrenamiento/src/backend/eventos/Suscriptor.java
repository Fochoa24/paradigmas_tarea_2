package backend.eventos;

/**
 * Interfaz que debe implementar todo componente del frontend que quiera recibir
 * notificaciones del backend. Es el rol "Observador" del patrón Observer
 * (notificación-suscripción).
 *
 * <p>Cada ventana de la interfaz implementa esta interfaz y se registra en el
 * {@link Publicador} (el backend). Cuando el backend publica una notificación, se
 * invoca {@link #recibirNotificacion(Notificacion)} en cada suscriptor.</p>
 *
 * <p><b>Garantía de hilo:</b> el {@link Publicador} entrega siempre las
 * notificaciones dentro del hilo de eventos de Swing (EDT), por lo que dentro de
 * este método es seguro modificar componentes gráficos.</p>
 */
public interface Suscriptor {

    /**
     * Se invoca cuando el backend publica una notificación.
     * @param notificacion el mensaje publicado por el backend.
     */
    void recibirNotificacion(Notificacion notificacion);
}
