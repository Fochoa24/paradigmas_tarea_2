package app;

import backend.servicio.GestorEntrenamiento;
import frontend.VentanaPrincipal;

import javax.swing.SwingUtilities;
import javax.swing.UIManager;

/**
 * Punto de entrada de la aplicación. Su única responsabilidad es "cablear" el sistema:
 * crear el backend, configurar cómo se entregan las notificaciones al frontend y abrir
 * la ventana principal.
 *
 * <p>Toda la interfaz de Swing debe construirse y manipularse en el hilo de eventos
 * (EDT); por eso el arranque se hace dentro de {@link SwingUtilities#invokeLater}.</p>
 */
public class Main {

    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> {
            // Apariencia nativa del sistema operativo (opcional, mejora la presentación).
            try {
                UIManager.setLookAndFeel(UIManager.getSystemLookAndFeelClassName());
            } catch (Exception ignorado) {
                // Si falla, se usa la apariencia por defecto de Swing.
            }

            // 1) Crear el backend.
            GestorEntrenamiento gestor = new GestorEntrenamiento();

            // 2) Configurar la entrega ASINCRÓNICA de notificaciones al frontend:
            //    cada notificación se programará en el hilo de eventos de Swing.
            gestor.setDespachador(SwingUtilities::invokeLater);

            // 3) Crear y mostrar la ventana principal, que se suscribe al backend.
            VentanaPrincipal ventana = new VentanaPrincipal(gestor);
            ventana.setVisible(true);
        });
    }
}
