package backend.servicio;

import backend.eventos.Publicador;
import backend.eventos.TipoNotificacion;
import backend.excepciones.CargaException;
import backend.excepciones.GeneracionRutinaException;
import backend.modelo.Ejercicio;
import backend.modelo.Estadisticas;
import backend.modelo.EstadoNavegacion;
import backend.modelo.NivelIntensidad;
import backend.modelo.Rutina;
import backend.modelo.SolicitudRutina;
import backend.modelo.TipoEjercicio;
import backend.persistencia.CargadorEjerciciosCSV;

import java.io.File;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

/**
 * Fachada del BACKEND: concentra toda la lógica de la aplicación y es el único
 * punto de contacto del frontend con la lógica de negocio.
 *
 * <p>Hereda de {@link Publicador}, por lo que ES un sujeto observable: las ventanas
 * se suscriben y reciben las notificaciones que este gestor publica.</p>
 *
 * <p><b>Comunicación frontend → backend:</b> la interfaz invoca los métodos públicos
 * de esta clase (cargar, generar, navegar, resumir). Cada método encola el trabajo
 * en un hilo de fondo ({@link ExecutorService}); así la GUI nunca se congela.</p>
 *
 * <p><b>Comunicación backend → frontend:</b> cuando el trabajo termina, el gestor
 * publica una {@code Notificacion} que el {@link Publicador} entrega de forma
 * asincrónica al hilo de la interfaz. La GUI reacciona a esa notificación.</p>
 *
 * <p><b>Estado en memoria:</b> el gestor mantiene el "vector" de ejercicios cargados,
 * la rutina actual y el índice de navegación. El frontend no guarda estado de negocio;
 * sólo refleja lo que el backend le notifica.</p>
 */
public class GestorEntrenamiento extends Publicador {

    private final CargadorEjerciciosCSV cargador = new CargadorEjerciciosCSV();

    /** Hilo de fondo único: procesa las acciones en orden sin bloquear la GUI. */
    private final ExecutorService ejecutor = Executors.newSingleThreadExecutor(tarea -> {
        Thread hilo = new Thread(tarea, "backend-gestor");
        hilo.setDaemon(true); // No impide cerrar la aplicación.
        return hilo;
    });

    /** Arreglo de ejercicios disponibles, mantenido en memoria durante la ejecución. */
    private List<Ejercicio> ejercicios = new ArrayList<>();

    /** Rutina generada actualmente (null si aún no se genera ninguna). */
    private Rutina rutinaActual;

    /** Índice del ejercicio que se está revisando (estado de navegación). */
    private int indiceNavegacion = 0;

    // ====================================================================
    // 1) CARGA DE EJERCICIOS
    // ====================================================================

    /**
     * Carga los ejercicios desde el archivo indicado (en un hilo de fondo).
     * Al terminar publica {@link TipoNotificacion#EJERCICIOS_CARGADOS} con las
     * estadísticas, o {@link TipoNotificacion#ERROR_CARGA} con el mensaje de error.
     *
     * @param archivo archivo CSV seleccionado por el usuario.
     */
    public void cargarEjercicios(File archivo) {
        ejecutor.execute(() -> {
            try {
                List<Ejercicio> cargados = cargador.cargar(archivo);
                this.ejercicios = cargados;          // Guardar en memoria.
                this.rutinaActual = null;            // Invalida cualquier rutina previa.
                this.indiceNavegacion = 0;
                Estadisticas estadisticas = Estadisticas.calcular(cargados);
                notificar(TipoNotificacion.EJERCICIOS_CARGADOS, estadisticas);
            } catch (CargaException e) {
                // Errores de carga controlados (archivo, formato, datos incompletos).
                notificar(TipoNotificacion.ERROR_CARGA, null, e.getMessage());
            } catch (Exception e) {
                // Cualquier error inesperado también se reporta sin tumbar la app.
                notificar(TipoNotificacion.ERROR_CARGA, null,
                        "Error inesperado al cargar: " + e.getMessage());
            }
        });
    }

    // ====================================================================
    // 2) GENERACIÓN DE RUTINA
    // ====================================================================

    /**
     * Genera una rutina según la solicitud (en un hilo de fondo). Al terminar publica
     * {@link TipoNotificacion#RUTINA_GENERADA} con la rutina, o
     * {@link TipoNotificacion#ERROR_GENERACION} con el mensaje de error.
     *
     * @param solicitud parámetros de generación (cantidades, niveles, semana, cliente).
     */
    public void generarRutina(SolicitudRutina solicitud) {
        ejecutor.execute(() -> {
            try {
                Rutina rutina = construirRutina(solicitud);
                this.rutinaActual = rutina;
                this.indiceNavegacion = 0;
                notificar(TipoNotificacion.RUTINA_GENERADA, rutina);
            } catch (GeneracionRutinaException e) {
                notificar(TipoNotificacion.ERROR_GENERACION, null, e.getMessage());
            }
        });
    }

    /**
     * Lógica central de construcción de la rutina. No publica notificaciones; sólo
     * arma la rutina o lanza una excepción si no es posible.
     *
     * <p>Pasos:
     * <ol>
     *   <li>Validar los parámetros solicitados.</li>
     *   <li>Filtrar los ejercicios disponibles por tipo, nivel y la restricción de
     *       no repetición en semanas consecutivas.</li>
     *   <li>Verificar que haya suficientes candidatos de cada tipo.</li>
     *   <li>Elegir al azar la cantidad pedida y marcar su semana de uso.</li>
     * </ol></p>
     */
    private Rutina construirRutina(SolicitudRutina s) throws GeneracionRutinaException {
        if (ejercicios.isEmpty()) {
            throw new GeneracionRutinaException(
                    "No hay ejercicios cargados. Cargue un archivo antes de generar la rutina.");
        }
        if (s.totalSolicitado() <= 0) {
            throw new GeneracionRutinaException(
                    "Debe solicitar al menos un ejercicio (cardiovascular o de fuerza).");
        }
        if (s.getSemanaActual() < 1) {
            throw new GeneracionRutinaException("La semana actual debe ser un número mayor o igual a 1.");
        }

        // Candidatos disponibles por tipo, nivel y restricción de semana.
        List<Ejercicio> candidatosCardio =
                filtrarDisponibles(TipoEjercicio.CARDIOVASCULAR, s.getNivelCardio(), s.getSemanaActual());
        List<Ejercicio> candidatosFuerza =
                filtrarDisponibles(TipoEjercicio.FUERZA, s.getNivelFuerza(), s.getSemanaActual());

        // Verificar disponibilidad suficiente; si no, error explicativo.
        if (candidatosCardio.size() < s.getCantidadCardio()) {
            throw new GeneracionRutinaException(
                    "No hay suficientes ejercicios CARDIOVASCULARES de nivel " + s.getNivelCardio()
                            + " disponibles. Solicitados: " + s.getCantidadCardio()
                            + ", disponibles: " + candidatosCardio.size()
                            + " (recuerde la restricción de no repetir ejercicios usados la semana anterior).");
        }
        if (candidatosFuerza.size() < s.getCantidadFuerza()) {
            throw new GeneracionRutinaException(
                    "No hay suficientes ejercicios de FUERZA de nivel " + s.getNivelFuerza()
                            + " disponibles. Solicitados: " + s.getCantidadFuerza()
                            + ", disponibles: " + candidatosFuerza.size()
                            + " (recuerde la restricción de no repetir ejercicios usados la semana anterior).");
        }

        // Selección aleatoria sin repetición dentro de la misma rutina.
        Collections.shuffle(candidatosCardio);
        Collections.shuffle(candidatosFuerza);

        List<Ejercicio> seleccionados = new ArrayList<>();
        seleccionados.addAll(candidatosCardio.subList(0, s.getCantidadCardio()));
        seleccionados.addAll(candidatosFuerza.subList(0, s.getCantidadFuerza()));

        // Marcar la semana de uso de los elegidos: así, al generar la rutina de la
        // semana siguiente, estos ejercicios quedarán bloqueados (no repetición).
        for (Ejercicio e : seleccionados) {
            e.setSemanaUltimoUso(s.getSemanaActual());
        }

        return new Rutina(s.getCliente(), s.getSemanaActual(), seleccionados);
    }

    /**
     * Devuelve los ejercicios disponibles que cumplen: el tipo pedido, el nivel pedido
     * y la restricción de no repetición en semanas consecutivas.
     *
     * <p>La restricción se modela así: un ejercicio NO está disponible para la semana
     * {@code S} si su semana de último uso es exactamente {@code S - 1} (es decir, se
     * usó la semana inmediatamente anterior).</p>
     */
    private List<Ejercicio> filtrarDisponibles(TipoEjercicio tipo, NivelIntensidad nivel, int semanaActual) {
        List<Ejercicio> disponibles = new ArrayList<>();
        for (Ejercicio e : ejercicios) {
            boolean tipoOk = e.getTipo() == tipo;
            boolean nivelOk = e.getNivel() == nivel;
            // semanaUltimoUso == 0 significa "nunca se ha usado": siempre disponible.
            // En otro caso, queda bloqueado si se usó la semana inmediatamente anterior.
            boolean usadoSemanaAnterior =
                    e.getSemanaUltimoUso() != 0 && e.getSemanaUltimoUso() == (semanaActual - 1);
            if (tipoOk && nivelOk && !usadoSemanaAnterior) {
                disponibles.add(e);
            }
        }
        return disponibles;
    }

    // ====================================================================
    // 3) NAVEGACIÓN / REVISIÓN DE LA RUTINA
    // ====================================================================

    /** Reinicia la navegación al primer ejercicio y notifica el estado. */
    public void iniciarRevision() {
        ejecutor.execute(() -> {
            this.indiceNavegacion = 0;
            publicarEstadoNavegacion();
        });
    }

    /** Avanza al siguiente ejercicio (si no es el último) y notifica el estado. */
    public void siguienteEjercicio() {
        ejecutor.execute(() -> {
            if (rutinaActual != null && indiceNavegacion < rutinaActual.cantidad() - 1) {
                indiceNavegacion++;
            }
            publicarEstadoNavegacion();
        });
    }

    /** Retrocede al ejercicio anterior (si no es el primero) y notifica el estado. */
    public void anteriorEjercicio() {
        ejecutor.execute(() -> {
            if (rutinaActual != null && indiceNavegacion > 0) {
                indiceNavegacion--;
            }
            publicarEstadoNavegacion();
        });
    }

    /** Construye el estado de navegación actual y lo publica al frontend. */
    private void publicarEstadoNavegacion() {
        if (rutinaActual == null || rutinaActual.cantidad() == 0) {
            return;
        }
        Ejercicio actual = rutinaActual.obtener(indiceNavegacion);
        EstadoNavegacion estado =
                new EstadoNavegacion(actual, indiceNavegacion, rutinaActual.cantidad());
        notificar(TipoNotificacion.ESTADO_NAVEGACION, estado);
    }

    // ====================================================================
    // 4) RESUMEN DE LA RUTINA
    // ====================================================================

    /**
     * Calcula el resumen de la rutina actual y lo notifica
     * ({@link TipoNotificacion#RESUMEN_RUTINA} con las estadísticas).
     */
    public void solicitarResumen() {
        ejecutor.execute(() -> {
            if (rutinaActual == null) {
                notificar(TipoNotificacion.ERROR_GENERACION, null, "Aún no se ha generado una rutina.");
                return;
            }
            Estadisticas resumen = rutinaActual.getEstadisticas();
            notificar(TipoNotificacion.RESUMEN_RUTINA, resumen);
        });
    }

    // ====================================================================
    // Utilidades / acceso de solo lectura (usadas también por las pruebas)
    // ====================================================================

    /** @return cantidad de ejercicios cargados en memoria. */
    public int cantidadEjerciciosCargados() {
        return ejercicios.size();
    }

    /** @return la rutina generada actualmente (puede ser null). */
    public Rutina getRutinaActual() {
        return rutinaActual;
    }

    /** Libera el hilo de fondo. Llamar al cerrar la aplicación. */
    public void apagar() {
        ejecutor.shutdownNow();
    }
}
