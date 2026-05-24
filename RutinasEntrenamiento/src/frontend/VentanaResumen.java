package frontend;

import backend.modelo.Estadisticas;
import backend.modelo.NivelIntensidad;
import backend.modelo.TipoEjercicio;

import javax.swing.BorderFactory;
import javax.swing.JButton;
import javax.swing.JDialog;
import javax.swing.JLabel;
import javax.swing.JPanel;
import javax.swing.SwingConstants;
import java.awt.BorderLayout;
import java.awt.Font;
import java.awt.GridLayout;
import java.awt.Window;

/**
 * Ventana de resumen de la rutina (FRONTEND), implementada como diálogo modal.
 *
 * <p>Muestra los datos finales calculados por el backend: cantidad de ejercicios por
 * tipo, cantidad por nivel de intensidad y tiempo total estimado de la rutina. Recibe
 * las {@link Estadisticas} ya calculadas; sólo se encarga de presentarlas.</p>
 */
public class VentanaResumen extends JDialog {

    public VentanaResumen(Window propietario, Estadisticas resumen) {
        super(propietario, "Resumen de la rutina", ModalityType.APPLICATION_MODAL);

        construirInterfaz(resumen);

        pack();
        setResizable(false);
        setLocationRelativeTo(propietario);
    }

    private void construirInterfaz(Estadisticas e) {
        JPanel raiz = new JPanel(new BorderLayout(10, 10));
        raiz.setBorder(BorderFactory.createEmptyBorder(15, 15, 15, 15));

        JLabel titulo = new JLabel("Resumen de la rutina generada", SwingConstants.CENTER);
        titulo.setFont(titulo.getFont().deriveFont(Font.BOLD, 16f));
        raiz.add(titulo, BorderLayout.NORTH);

        // Cuerpo con todas las cifras, una por fila.
        JPanel cuerpo = new JPanel(new GridLayout(0, 1, 0, 4));

        cuerpo.add(seccion("Cantidad de ejercicios por tipo"));
        for (TipoEjercicio tipo : TipoEjercicio.values()) {
            cuerpo.add(linea("   " + tipo.getEtiqueta(), String.valueOf(e.getConteoTipo(tipo))));
        }

        cuerpo.add(seccion("Cantidad de ejercicios por nivel de intensidad"));
        for (NivelIntensidad nivel : NivelIntensidad.values()) {
            cuerpo.add(linea("   " + nivel.getEtiqueta(), String.valueOf(e.getConteoNivel(nivel))));
        }

        cuerpo.add(seccion("Totales"));
        cuerpo.add(linea("   Total de ejercicios", String.valueOf(e.getTotalEjercicios())));
        cuerpo.add(linea("   Tiempo total estimado", e.getTiempoTotalMin() + " minutos"));

        raiz.add(cuerpo, BorderLayout.CENTER);

        JButton botonCerrar = new JButton("Cerrar");
        botonCerrar.addActionListener(ev -> dispose());
        JPanel panelBoton = new JPanel();
        panelBoton.add(botonCerrar);
        raiz.add(panelBoton, BorderLayout.SOUTH);

        setContentPane(raiz);
    }

    /** Título de sección en negrita. */
    private JLabel seccion(String texto) {
        JLabel lbl = new JLabel(texto);
        lbl.setFont(lbl.getFont().deriveFont(Font.BOLD));
        return lbl;
    }

    /** Fila "concepto ........ valor". */
    private JPanel linea(String concepto, String valor) {
        JPanel fila = new JPanel(new BorderLayout());
        fila.add(new JLabel(concepto), BorderLayout.WEST);
        JLabel lblValor = new JLabel(valor);
        lblValor.setHorizontalAlignment(SwingConstants.RIGHT);
        fila.add(lblValor, BorderLayout.EAST);
        return fila;
    }
}
