package backend.eventos;

import java.util.List;
import java.util.concurrent.CopyOnWriteArrayList;
import java.util.concurrent.Executor;

/**
 * Clase base del patrón Observer (notificación-suscripción). Representa el rol
 * "Sujeto"/"Publicador": mantiene la lista de {@link Suscriptor} y les envía
 * {@link Notificacion}es. El backend ({@code GestorEntrenamiento}) hereda de aquí.
 *
 * <p><b>Desacople backend/frontend:</b> esta clase NO conoce Swing. La entrega de
 * notificaciones se hace a través de un {@link Executor} ("despachador") que la
 * aplicación configura. En producción se le pasa {@code SwingUtilities::invokeLater}
 * para que las notificaciones lleguen al frontend de forma <i>asincrónica</i> y en
 * el hilo de eventos de Swing (EDT). En pruebas se usa el despachador por defecto,
 * que ejecuta en el mismo hilo. Así se cumple "actualizaciones notificadas de manera
 * asincrónica al frontend" sin acoplar la lógica a la biblioteca gráfica.</p>
 *
 * <p>Se usa {@link CopyOnWriteArrayList} para que suscribir/desuscribir mientras se
 * notifica no provoque errores de concurrencia (el backend trabaja en un hilo aparte).</p>
 */
public abstract class Publicador {

    /** Lista de suscriptores, segura para acceso concurrente. */
    private final List<Suscriptor> suscriptores = new CopyOnWriteArrayList<>();

    /**
     * Despachador que decide en qué hilo se entrega cada notificación.
     * Por defecto la ejecuta de inmediato (mismo hilo); la aplicación lo cambia
     * por el hilo de la interfaz gráfica.
     */
    private Executor despachador = Runnable::run;

    /**
     * Registra un suscriptor para que reciba notificaciones.
     * @param suscriptor observador a registrar (se ignora null o duplicados).
     */
    public void suscribir(Suscriptor suscriptor) {
        if (suscriptor != null && !suscriptores.contains(suscriptor)) {
            suscriptores.add(suscriptor);
        }
    }

    /**
     * Cancela la suscripción de un observador (deja de recibir notificaciones).
     * @param suscriptor observador a quitar.
     */
    public void desuscribir(Suscriptor suscriptor) {
        suscriptores.remove(suscriptor);
    }

    /**
     * Define el despachador usado para entregar las notificaciones. La aplicación
     * suele pasar {@code SwingUtilities::invokeLater}.
     * @param despachador ejecutor de entrega (se ignora si es null).
     */
    public void setDespachador(Executor despachador) {
        if (despachador != null) {
            this.despachador = despachador;
        }
    }

    /**
     * Publica una notificación a todos los suscriptores, a través del despachador.
     * Es {@code protected} porque sólo las subclases (el backend) deben emitir eventos.
     * @param notificacion mensaje a enviar.
     */
    protected void notificar(Notificacion notificacion) {
        for (Suscriptor suscriptor : suscriptores) {
            // Cada entrega se programa en el despachador -> asincrónica respecto al frontend.
            despachador.execute(() -> suscriptor.recibirNotificacion(notificacion));
        }
    }

    /** Atajo para publicar una notificación con tipo y datos. */
    protected void notificar(TipoNotificacion tipo, Object datos) {
        notificar(new Notificacion(tipo, datos));
    }

    /** Atajo para publicar una notificación con tipo, datos y mensaje de texto. */
    protected void notificar(TipoNotificacion tipo, Object datos, String mensaje) {
        notificar(new Notificacion(tipo, datos, mensaje));
    }
}
