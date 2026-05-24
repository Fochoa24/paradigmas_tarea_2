package frontend;

import backend.eventos.Notificacion;
import backend.eventos.Suscriptor;
import backend.modelo.NivelIntensidad;
import backend.modelo.SolicitudRutina;
import backend.servicio.GestorEntrenamiento;

import javax.swing.BorderFactory;
import javax.swing.JButton;
import javax.swing.JComboBox;
import javax.swing.JDialog;
import javax.swing.JLabel;
import javax.swing.JOptionPane;
import javax.swing.JPanel;
import javax.swing.JSpinner;
import javax.swing.JTextField;
import javax.swing.SpinnerNumberModel;
import java.awt.BorderLayout;
import java.awt.Frame;
import java.awt.GridBagConstraints;
import java.awt.GridBagLayout;
import java.awt.GridLayout;
import java.awt.Insets;
import java.awt.event.WindowAdapter;
import java.awt.event.WindowEvent;

/**
 * Ventana de generación de rutina (FRONTEND), implementada como diálogo modal.
 *
 * <p>Solicita al usuario los parámetros de la rutina: nombre del cliente, semana,
 * cantidad de ejercicios por tipo (cardiovascular y fuerza) y el nivel de intensidad
 * requerido para cada tipo. Con esos datos arma una {@link SolicitudRutina} y se la
 * envía al backend.</p>
 *
 * <p>Se suscribe al gestor para enterarse del resultado: si la rutina se genera, marca
 * éxito y se cierra (la ventana principal abrirá la revisión); si falla, muestra el
 * motivo y permite reintentar.</p>
 */
public class VentanaGeneracion extends JDialog implements Suscriptor {

    private final GestorEntrenamiento gestor;

    /** Indica a la ventana principal si la rutina se generó correctamente. */
    private boolean exito = false;

    private final JTextField campoCliente = new JTextField("Cliente", 16);
    private final JSpinner spinnerSemana = new JSpinner(new SpinnerNumberModel(1, 1, 999, 1));
    private final JSpinner spinnerCantCardio = new JSpinner(new SpinnerNumberModel(2, 0, 99, 1));
    private final JSpinner spinnerCantFuerza = new JSpinner(new SpinnerNumberModel(2, 0, 99, 1));
    private final JComboBox<NivelIntensidad> comboNivelCardio = new JComboBox<>(NivelIntensidad.values());
    private final JComboBox<NivelIntensidad> comboNivelFuerza = new JComboBox<>(NivelIntensidad.values());

    private final JButton botonGenerar = new JButton("Generar rutina");
    private final JButton botonCancelar = new JButton("Cancelar");

    public VentanaGeneracion(Frame propietario, GestorEntrenamiento gestor) {
        super(propietario, "Generación de rutina", true); // true = modal
        this.gestor = gestor;

        construirInterfaz();
        gestor.suscribir(this);

        // Al cerrarse (por éxito o cancelación), cancelar la suscripción.
        addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosed(WindowEvent e) {
                gestor.desuscribir(VentanaGeneracion.this);
            }
        });

        pack();
        setResizable(false);
        setLocationRelativeTo(propietario);
    }

    /** @return true si el usuario generó la rutina con éxito. */
    public boolean isExito() {
        return exito;
    }

    private void construirInterfaz() {
        JPanel raiz = new JPanel(new BorderLayout(10, 10));
        raiz.setBorder(BorderFactory.createEmptyBorder(15, 15, 15, 15));

        JLabel titulo = new JLabel("Defina los parámetros de la rutina");
        titulo.setFont(titulo.getFont().deriveFont(java.awt.Font.BOLD, 15f));
        raiz.add(titulo, BorderLayout.NORTH);

        // Formulario con GridBagLayout (etiqueta + control por fila).
        JPanel formulario = new JPanel(new GridBagLayout());
        GridBagConstraints c = new GridBagConstraints();
        c.insets = new Insets(5, 5, 5, 5);
        c.anchor = GridBagConstraints.WEST;

        int fila = 0;
        agregarFila(formulario, c, fila++, "Cliente:", campoCliente);
        agregarFila(formulario, c, fila++, "Semana actual:", spinnerSemana);
        agregarFila(formulario, c, fila++, "Cantidad de ejercicios CARDIOVASCULARES:", spinnerCantCardio);
        agregarFila(formulario, c, fila++, "Nivel de intensidad (cardiovascular):", comboNivelCardio);
        agregarFila(formulario, c, fila++, "Cantidad de ejercicios de FUERZA:", spinnerCantFuerza);
        agregarFila(formulario, c, fila++, "Nivel de intensidad (fuerza):", comboNivelFuerza);

        raiz.add(formulario, BorderLayout.CENTER);

        JPanel panelBotones = new JPanel(new GridLayout(1, 2, 10, 0));
        panelBotones.add(botonGenerar);
        panelBotones.add(botonCancelar);
        raiz.add(panelBotones, BorderLayout.SOUTH);

        botonGenerar.addActionListener(e -> enviarSolicitud());
        botonCancelar.addActionListener(e -> dispose());

        setContentPane(raiz);
    }

    /** Agrega una fila "etiqueta + control" al formulario. */
    private void agregarFila(JPanel panel, GridBagConstraints c, int fila, String etiqueta, java.awt.Component control) {
        c.gridx = 0;
        c.gridy = fila;
        c.weightx = 0;
        panel.add(new JLabel(etiqueta), c);

        c.gridx = 1;
        c.weightx = 1;
        c.fill = GridBagConstraints.HORIZONTAL;
        panel.add(control, c);
        c.fill = GridBagConstraints.NONE;
    }

    /**
     * Lee los controles, valida lo básico y envía la solicitud al backend.
     * El resultado llega por notificación a {@link #recibirNotificacion}.
     */
    private void enviarSolicitud() {
        String cliente = campoCliente.getText().trim();
        if (cliente.isEmpty()) {
            cliente = "Cliente";
        }
        int semana = (Integer) spinnerSemana.getValue();
        int cantCardio = (Integer) spinnerCantCardio.getValue();
        int cantFuerza = (Integer) spinnerCantFuerza.getValue();

        if (cantCardio + cantFuerza == 0) {
            JOptionPane.showMessageDialog(this,
                    "Debe solicitar al menos un ejercicio (cardiovascular o de fuerza).",
                    "Datos insuficientes", JOptionPane.WARNING_MESSAGE);
            return;
        }

        NivelIntensidad nivelCardio = (NivelIntensidad) comboNivelCardio.getSelectedItem();
        NivelIntensidad nivelFuerza = (NivelIntensidad) comboNivelFuerza.getSelectedItem();

        SolicitudRutina solicitud = new SolicitudRutina(
                cliente, semana, cantCardio, nivelCardio, cantFuerza, nivelFuerza);

        botonGenerar.setEnabled(false);
        botonGenerar.setText("Generando…");
        gestor.generarRutina(solicitud); // mensaje (evento) hacia el backend
    }

    @Override
    public void recibirNotificacion(Notificacion notificacion) {
        switch (notificacion.getTipo()) {
            case RUTINA_GENERADA:
                // Éxito: marcar y cerrar; la ventana principal abrirá la revisión.
                exito = true;
                dispose();
                break;

            case ERROR_GENERACION:
                botonGenerar.setEnabled(true);
                botonGenerar.setText("Generar rutina");
                JOptionPane.showMessageDialog(this, notificacion.getMensaje(),
                        "No se pudo generar la rutina", JOptionPane.WARNING_MESSAGE);
                break;

            default:
                break;
        }
    }
}
