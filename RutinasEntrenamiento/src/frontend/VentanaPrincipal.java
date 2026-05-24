package frontend;

import backend.eventos.Notificacion;
import backend.eventos.Suscriptor;
import backend.modelo.Estadisticas;
import backend.modelo.NivelIntensidad;
import backend.modelo.TipoEjercicio;
import backend.servicio.GestorEntrenamiento;

import javax.swing.BorderFactory;
import javax.swing.JButton;
import javax.swing.JFileChooser;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JOptionPane;
import javax.swing.JPanel;
import javax.swing.JScrollPane;
import javax.swing.JTextArea;
import javax.swing.SwingConstants;
import javax.swing.filechooser.FileNameExtensionFilter;
import java.awt.BorderLayout;
import java.awt.Dimension;
import java.awt.Font;
import java.awt.GridLayout;
import java.awt.event.WindowAdapter;
import java.awt.event.WindowEvent;
import java.io.File;

/**
 * Ventana principal de la aplicación (FRONTEND).
 *
 * <p>Es el punto de partida de la interfaz: permite cargar el archivo de ejercicios,
 * muestra las estadísticas de la carga (total, tiempo disponible, conteo por tipo y
 * por nivel) y habilita el botón para generar la rutina.</p>
 *
 * <p>Implementa {@link Suscriptor}: se registra en el {@link GestorEntrenamiento} y
 * reacciona a las notificaciones del backend. No contiene lógica de negocio; sólo
 * envía solicitudes al gestor y dibuja lo que el gestor le notifica.</p>
 */
public class VentanaPrincipal extends JFrame implements Suscriptor {

    private final GestorEntrenamiento gestor;

    private final JButton botonCargar = new JButton("Cargar ejercicios desde archivo…");
    private final JButton botonGenerar = new JButton("Generar rutina de entrenamiento");
    private final JTextArea areaEstadisticas = new JTextArea(10, 40);
    private final JLabel etiquetaEstado = new JLabel("Cargue un archivo de ejercicios para comenzar.");

    /** Recuerda la última carpeta usada en el selector de archivos. */
    private File ultimaCarpeta = new File(System.getProperty("user.dir"));

    public VentanaPrincipal(GestorEntrenamiento gestor) {
        super("Sistema de gestión de rutinas de entrenamiento");
        this.gestor = gestor;

        construirInterfaz();

        // Suscripción al backend (patrón notificación-suscripción).
        gestor.suscribir(this);

        // Al cerrar la ventana principal, apagar el backend y terminar la aplicación.
        setDefaultCloseOperation(JFrame.DO_NOTHING_ON_CLOSE);
        addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosing(WindowEvent e) {
                gestor.desuscribir(VentanaPrincipal.this);
                gestor.apagar();
                dispose();
                System.exit(0);
            }
        });

        pack();
        setMinimumSize(new Dimension(560, 480));
        setLocationRelativeTo(null); // Centrar en pantalla.
    }

    /** Arma todos los componentes gráficos de la ventana. */
    private void construirInterfaz() {
        JPanel raiz = new JPanel(new BorderLayout(10, 10));
        raiz.setBorder(BorderFactory.createEmptyBorder(15, 15, 15, 15));

        // --- Encabezado ---
        JLabel titulo = new JLabel("Centro de Entrenamiento — Rutinas Personalizadas", SwingConstants.CENTER);
        titulo.setFont(titulo.getFont().deriveFont(Font.BOLD, 18f));
        raiz.add(titulo, BorderLayout.NORTH);

        // --- Centro: área de estadísticas ---
        areaEstadisticas.setEditable(false);
        areaEstadisticas.setFont(new Font(Font.MONOSPACED, Font.PLAIN, 13));
        areaEstadisticas.setText(textoInicial());
        JScrollPane scroll = new JScrollPane(areaEstadisticas);
        scroll.setBorder(BorderFactory.createTitledBorder("Resumen de ejercicios cargados"));
        raiz.add(scroll, BorderLayout.CENTER);

        // --- Sur: estado + botones ---
        JPanel panelInferior = new JPanel(new BorderLayout(8, 8));

        etiquetaEstado.setBorder(BorderFactory.createEmptyBorder(4, 2, 4, 2));
        panelInferior.add(etiquetaEstado, BorderLayout.NORTH);

        JPanel panelBotones = new JPanel(new GridLayout(1, 2, 10, 0));
        botonGenerar.setEnabled(false); // Se habilita sólo tras una carga correcta.
        panelBotones.add(botonCargar);
        panelBotones.add(botonGenerar);
        panelInferior.add(panelBotones, BorderLayout.SOUTH);

        raiz.add(panelInferior, BorderLayout.SOUTH);

        // --- Acciones (programación orientada a eventos de Swing) ---
        botonCargar.addActionListener(e -> seleccionarYCargarArchivo());
        botonGenerar.addActionListener(e -> abrirFlujoGeneracion());

        setContentPane(raiz);
    }

    /** Texto que se muestra antes de cargar nada. */
    private String textoInicial() {
        return "Aún no hay ejercicios cargados.\n\n"
                + "Pulse \"Cargar ejercicios desde archivo…\" y seleccione el archivo CSV\n"
                + "(por ejemplo, datos/ejercicios.csv).";
    }

    /**
     * Abre el selector de archivos y, si el usuario elige uno, pide al backend que
     * lo cargue. La carga ocurre en segundo plano; el resultado llega por notificación.
     */
    private void seleccionarYCargarArchivo() {
        JFileChooser selector = new JFileChooser(ultimaCarpeta);
        selector.setDialogTitle("Seleccionar archivo de ejercicios");
        selector.setFileFilter(new FileNameExtensionFilter(
                "Archivos de ejercicios (*.csv, *.txt)", "csv", "txt"));

        int resultado = selector.showOpenDialog(this);
        if (resultado == JFileChooser.APPROVE_OPTION) {
            File archivo = selector.getSelectedFile();
            ultimaCarpeta = archivo.getParentFile();
            etiquetaEstado.setText("Cargando \"" + archivo.getName() + "\"…");
            botonGenerar.setEnabled(false);
            // Mensaje (evento) hacia el backend.
            gestor.cargarEjercicios(archivo);
        }
    }

    /**
     * Abre la ventana de generación (modal). Si la rutina se generó con éxito, abre
     * a continuación la ventana de revisión (modal). Así la ventana principal dirige
     * el flujo del asistente.
     */
    private void abrirFlujoGeneracion() {
        VentanaGeneracion ventanaGeneracion = new VentanaGeneracion(this, gestor);
        ventanaGeneracion.setVisible(true); // Bloquea hasta que se cierre.

        if (ventanaGeneracion.isExito()) {
            VentanaRevision ventanaRevision = new VentanaRevision(this, gestor);
            ventanaRevision.setVisible(true); // Bloquea hasta que se cierre.
        }
    }

    // ------------------------------------------------------------------
    // Recepción de notificaciones del backend (siempre en el hilo de Swing).
    // ------------------------------------------------------------------
    @Override
    public void recibirNotificacion(Notificacion notificacion) {
        switch (notificacion.getTipo()) {
            case EJERCICIOS_CARGADOS:
                Estadisticas estadisticas = (Estadisticas) notificacion.getDatos();
                mostrarEstadisticas(estadisticas);
                etiquetaEstado.setText("Carga exitosa: " + estadisticas.getTotalEjercicios()
                        + " ejercicios disponibles.");
                botonGenerar.setEnabled(true);
                break;

            case ERROR_CARGA:
                areaEstadisticas.setText(textoInicial());
                etiquetaEstado.setText("No se pudo cargar el archivo.");
                botonGenerar.setEnabled(false);
                JOptionPane.showMessageDialog(this, notificacion.getMensaje(),
                        "Error al cargar ejercicios", JOptionPane.ERROR_MESSAGE);
                break;

            default:
                // Otros tipos de notificación no le incumben a esta ventana.
                break;
        }
    }

    /** Vuelca las estadísticas de carga en el área de texto. */
    private void mostrarEstadisticas(Estadisticas e) {
        StringBuilder sb = new StringBuilder();
        sb.append("Cantidad total de ejercicios cargados : ").append(e.getTotalEjercicios()).append("\n");
        sb.append("Tiempo estimado total disponible      : ").append(e.getTiempoTotalMin()).append(" min\n");
        sb.append("\n-- Cantidad de ejercicios por tipo --\n");
        for (TipoEjercicio tipo : TipoEjercicio.values()) {
            sb.append("  ").append(pad(tipo.getEtiqueta(), 16)).append(": ")
              .append(e.getConteoTipo(tipo)).append("\n");
        }
        sb.append("\n-- Cantidad de ejercicios por nivel de intensidad --\n");
        for (NivelIntensidad nivel : NivelIntensidad.values()) {
            sb.append("  ").append(pad(nivel.getEtiqueta(), 16)).append(": ")
              .append(e.getConteoNivel(nivel)).append("\n");
        }
        areaEstadisticas.setText(sb.toString());
        areaEstadisticas.setCaretPosition(0);
    }

    /** Rellena un texto con espacios a la derecha para alinear columnas. */
    private String pad(String texto, int ancho) {
        StringBuilder sb = new StringBuilder(texto);
        while (sb.length() < ancho) {
            sb.append(' ');
        }
        return sb.toString();
    }
}
