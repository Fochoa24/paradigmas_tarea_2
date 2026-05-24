package frontend;

import backend.eventos.Notificacion;
import backend.eventos.Suscriptor;
import backend.modelo.Ejercicio;
import backend.modelo.Estadisticas;
import backend.modelo.EstadoNavegacion;
import backend.servicio.GestorEntrenamiento;

import javax.swing.BorderFactory;
import javax.swing.JButton;
import javax.swing.JDialog;
import javax.swing.JLabel;
import javax.swing.JPanel;
import javax.swing.JScrollPane;
import javax.swing.JTextArea;
import javax.swing.SwingConstants;
import java.awt.BorderLayout;
import java.awt.Dimension;
import java.awt.Font;
import java.awt.Frame;
import java.awt.GridLayout;
import java.awt.event.WindowAdapter;
import java.awt.event.WindowEvent;

/**
 * Ventana de revisión de la rutina (FRONTEND), implementada como diálogo modal.
 *
 * <p>Muestra UN ejercicio a la vez con todos sus datos y permite navegar con los
 * botones "Volver" y "Siguiente". El estado de navegación (qué ejercicio se ve) lo
 * mantiene el backend; esta ventana sólo pide avanzar/retroceder y dibuja el estado
 * que el backend le notifica.</p>
 *
 * <p>Reglas de la interfaz exigidas por el enunciado:
 * <ul>
 *   <li>en el primer ejercicio, "Volver" se deshabilita;</li>
 *   <li>en el último ejercicio, "Siguiente" cambia su texto a "Resumen de la rutina"
 *       y, al pulsarlo, muestra el resumen.</li>
 * </ul></p>
 */
public class VentanaRevision extends JDialog implements Suscriptor {

    private final GestorEntrenamiento gestor;

    private final JLabel etiquetaPosicion = new JLabel(" ", SwingConstants.CENTER);
    private final JLabel valorNombre = new JLabel();
    private final JLabel valorTipo = new JLabel();
    private final JLabel valorNivel = new JLabel();
    private final JLabel valorTiempo = new JLabel();
    private final JLabel valorFoco = new JLabel();
    private final JTextArea areaDescripcion = new JTextArea(4, 30);

    private final JButton botonVolver = new JButton("‹ Volver");
    private final JButton botonSiguiente = new JButton("Siguiente ›");

    /** Último estado de navegación recibido; se usa para decidir la acción de "Siguiente". */
    private EstadoNavegacion estadoActual;

    public VentanaRevision(Frame propietario, GestorEntrenamiento gestor) {
        super(propietario, "Revisión de la rutina", true); // modal
        this.gestor = gestor;

        construirInterfaz();
        gestor.suscribir(this);

        addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosed(WindowEvent e) {
                gestor.desuscribir(VentanaRevision.this);
            }
        });

        pack();
        setMinimumSize(new Dimension(480, 420));
        setLocationRelativeTo(propietario);

        // Pedir al backend el primer ejercicio. La respuesta llega por notificación
        // y se procesará cuando el diálogo entre en su bucle de eventos modal.
        gestor.iniciarRevision();
    }

    private void construirInterfaz() {
        JPanel raiz = new JPanel(new BorderLayout(10, 10));
        raiz.setBorder(BorderFactory.createEmptyBorder(15, 15, 15, 15));

        etiquetaPosicion.setFont(etiquetaPosicion.getFont().deriveFont(Font.BOLD, 14f));
        raiz.add(etiquetaPosicion, BorderLayout.NORTH);

        // Panel central con los datos del ejercicio.
        JPanel datos = new JPanel(new GridLayout(0, 1, 0, 6));
        datos.add(filaDato("Nombre:", valorNombre));
        datos.add(filaDato("Tipo:", valorTipo));
        datos.add(filaDato("Nivel de intensidad:", valorNivel));
        datos.add(filaDato("Tiempo estimado:", valorTiempo));
        datos.add(filaDato("Foco principal:", valorFoco));

        JLabel etiquetaDescripcion = new JLabel("Descripción de ejecución:");
        datos.add(etiquetaDescripcion);

        areaDescripcion.setEditable(false);
        areaDescripcion.setLineWrap(true);
        areaDescripcion.setWrapStyleWord(true);
        areaDescripcion.setBackground(raiz.getBackground());

        JPanel centro = new JPanel(new BorderLayout(0, 8));
        centro.add(datos, BorderLayout.NORTH);
        centro.add(new JScrollPane(areaDescripcion), BorderLayout.CENTER);
        raiz.add(centro, BorderLayout.CENTER);

        // Botones de navegación.
        JPanel panelBotones = new JPanel(new GridLayout(1, 2, 10, 0));
        panelBotones.add(botonVolver);
        panelBotones.add(botonSiguiente);
        raiz.add(panelBotones, BorderLayout.SOUTH);

        botonVolver.addActionListener(e -> gestor.anteriorEjercicio());
        botonSiguiente.addActionListener(e -> accionSiguiente());

        setContentPane(raiz);
    }

    /** Construye una fila "etiqueta en negrita + valor". */
    private JPanel filaDato(String etiqueta, JLabel valor) {
        JPanel fila = new JPanel(new BorderLayout(8, 0));
        JLabel lbl = new JLabel(etiqueta);
        lbl.setFont(lbl.getFont().deriveFont(Font.BOLD));
        lbl.setPreferredSize(new Dimension(160, 20));
        fila.add(lbl, BorderLayout.WEST);
        fila.add(valor, BorderLayout.CENTER);
        return fila;
    }

    /**
     * Acción del botón derecho: si estamos en el último ejercicio pide el resumen;
     * en caso contrario avanza al siguiente ejercicio.
     */
    private void accionSiguiente() {
        if (estadoActual != null && estadoActual.esUltimo()) {
            gestor.solicitarResumen();
        } else {
            gestor.siguienteEjercicio();
        }
    }

    @Override
    public void recibirNotificacion(Notificacion notificacion) {
        switch (notificacion.getTipo()) {
            case ESTADO_NAVEGACION:
                estadoActual = (EstadoNavegacion) notificacion.getDatos();
                actualizarVista(estadoActual);
                break;

            case RESUMEN_RUTINA:
                // Abrir la ventana de resumen (modal sobre esta).
                Estadisticas resumen = (Estadisticas) notificacion.getDatos();
                VentanaResumen ventanaResumen = new VentanaResumen(this, resumen);
                ventanaResumen.setVisible(true);
                break;

            default:
                break;
        }
    }

    /** Actualiza todos los campos y los botones según el estado de navegación. */
    private void actualizarVista(EstadoNavegacion estado) {
        Ejercicio ej = estado.getEjercicio();

        etiquetaPosicion.setText("Ejercicio " + estado.getNumeroVisible() + " de " + estado.getTotal());
        valorNombre.setText(ej.getNombre());
        valorTipo.setText(ej.getTipo().getEtiqueta());
        valorNivel.setText(ej.getNivel().getEtiqueta());
        valorTiempo.setText(ej.getTiempoEstimadoMin() + " minutos");
        valorFoco.setText(ej.getFocoPrincipal());
        areaDescripcion.setText(ej.getDescripcion());
        areaDescripcion.setCaretPosition(0);

        // Regla: "Volver" deshabilitado en el primer ejercicio.
        botonVolver.setEnabled(!estado.esPrimero());

        // Regla: en el último ejercicio, "Siguiente" pasa a "Resumen de la rutina".
        botonSiguiente.setText(estado.esUltimo() ? "Resumen de la rutina" : "Siguiente ›");
    }
}
