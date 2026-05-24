package backend.persistencia;

import backend.excepciones.ArchivoNoEncontradoException;
import backend.excepciones.CargaException;
import backend.excepciones.DatosIncompletosException;
import backend.excepciones.FormatoInvalidoException;
import backend.modelo.Ejercicio;
import backend.modelo.EjercicioCardiovascular;
import backend.modelo.EjercicioFuerza;
import backend.modelo.NivelIntensidad;
import backend.modelo.TipoEjercicio;

import java.io.BufferedReader;
import java.io.File;
import java.io.IOException;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

/**
 * Responsable de la PERSISTENCIA de entrada: leer el archivo CSV de ejercicios,
 * validarlo y transformarlo en objetos del dominio.
 *
 * <p><b>Formato del archivo</b> (separado por comas, codificación UTF-8). Una línea
 * por ejercicio, con 7 campos en este orden:</p>
 * <pre>
 *   codigo,nombre,tipo,nivel,tiempoMin,semanaUltimoUso,descripcion
 * </pre>
 * <ul>
 *   <li><b>tipo</b>: CARDIOVASCULAR o FUERZA.</li>
 *   <li><b>nivel</b>: BASICO, INTERMEDIO, AVANZADO o ALTO_RENDIMIENTO
 *       (también se aceptan las etiquetas "Básico", "Alto rendimiento", etc.).</li>
 *   <li><b>tiempoMin</b>: entero positivo (minutos).</li>
 *   <li><b>semanaUltimoUso</b>: entero &gt;= 0 (0 = nunca se ha usado).</li>
 *   <li><b>descripcion</b>: va al final para poder contener comas sin romper el formato.</li>
 * </ul>
 * <p>La primera línea puede ser un encabezado (si empieza con "codigo"); en ese caso
 * se ignora. Las líneas en blanco se saltan.</p>
 *
 * <p><b>Validaciones</b> (todas se reportan mediante excepciones, indicando la línea):
 * archivo inexistente, cantidad de campos insuficiente, campos obligatorios vacíos,
 * tipo/nivel desconocido, números mal escritos o fuera de rango, y códigos duplicados.</p>
 */
public class CargadorEjerciciosCSV {

    private static final int CAMPOS_ESPERADOS = 7;

    /**
     * Carga y valida los ejercicios del archivo indicado.
     *
     * @param archivo archivo CSV a leer.
     * @return lista (arreglo en memoria) de ejercicios válidos.
     * @throws ArchivoNoEncontradoException si el archivo no existe o no se puede leer.
     * @throws FormatoInvalidoException     si alguna línea tiene formato incorrecto.
     * @throws DatosIncompletosException    si a alguna línea le faltan campos o datos.
     * @throws CargaException               para otros errores de lectura.
     */
    public List<Ejercicio> cargar(File archivo) throws CargaException {
        // 1) Validar existencia y legibilidad del archivo.
        if (archivo == null || !archivo.exists()) {
            throw new ArchivoNoEncontradoException(
                    "El archivo no existe: " + (archivo == null ? "(nulo)" : archivo.getAbsolutePath()));
        }
        if (!archivo.isFile() || !archivo.canRead()) {
            throw new ArchivoNoEncontradoException(
                    "No se puede leer el archivo: " + archivo.getAbsolutePath());
        }

        List<Ejercicio> ejercicios = new ArrayList<>();
        Set<String> codigosVistos = new HashSet<>(); // Para detectar duplicados.
        int numeroLinea = 0;

        // try-with-resources: cierra el lector automáticamente aunque haya error.
        try (BufferedReader lector = new BufferedReader(
                new InputStreamReader(Files.newInputStream(archivo.toPath()), StandardCharsets.UTF_8))) {

            String linea;
            while ((linea = lector.readLine()) != null) {
                numeroLinea++;
                String contenido = linea.trim();

                // Saltar líneas en blanco.
                if (contenido.isEmpty()) {
                    continue;
                }
                // Saltar el encabezado, si existe (primera línea que comienza con "codigo").
                if (numeroLinea == 1 && contenido.toLowerCase().startsWith("codigo")) {
                    continue;
                }

                Ejercicio ejercicio = procesarLinea(contenido, numeroLinea);

                // Validar que el código no esté repetido.
                if (!codigosVistos.add(ejercicio.getCodigo().toLowerCase())) {
                    throw new FormatoInvalidoException(
                            "Línea " + numeroLinea + ": código de ejercicio duplicado \""
                                    + ejercicio.getCodigo() + "\".");
                }
                ejercicios.add(ejercicio);
            }
        } catch (IOException e) {
            throw new CargaException("Error de lectura del archivo: " + e.getMessage(), e);
        }

        // Un archivo sin ningún ejercicio válido también se considera un error de formato.
        if (ejercicios.isEmpty()) {
            throw new FormatoInvalidoException(
                    "El archivo no contiene ejercicios. Verifique el formato y los datos.");
        }
        return ejercicios;
    }

    /**
     * Convierte una línea de texto en un objeto {@link Ejercicio}, validando cada campo.
     * Aquí se aplica el "patrón fábrica": según el campo tipo se crea una subclase u otra.
     *
     * @param linea       texto de la línea (sin espacios al inicio/fin).
     * @param numeroLinea número de línea (para mensajes de error claros).
     * @return el ejercicio construido.
     * @throws CargaException si algún campo es inválido o falta.
     */
    private Ejercicio procesarLinea(String linea, int numeroLinea) throws CargaException {
        // limit = 7 -> los primeros 6 campos se separan por coma y el 7º (descripción)
        // conserva cualquier coma interna.
        String[] campos = linea.split(",", CAMPOS_ESPERADOS);

        if (campos.length < CAMPOS_ESPERADOS) {
            throw new DatosIncompletosException(
                    "Línea " + numeroLinea + ": se esperaban " + CAMPOS_ESPERADOS
                            + " campos y se encontraron " + campos.length + ".");
        }

        String codigo = campos[0].trim();
        String nombre = campos[1].trim();
        String tipoTexto = campos[2].trim();
        String nivelTexto = campos[3].trim();
        String tiempoTexto = campos[4].trim();
        String semanaTexto = campos[5].trim();
        String descripcion = campos[6].trim();

        // Campos de texto obligatorios.
        if (codigo.isEmpty() || nombre.isEmpty() || descripcion.isEmpty()) {
            throw new DatosIncompletosException(
                    "Línea " + numeroLinea + ": código, nombre y descripción no pueden estar vacíos.");
        }

        // Tipo y nivel (los enums lanzan IllegalArgumentException si el texto no es válido).
        TipoEjercicio tipo;
        NivelIntensidad nivel;
        try {
            tipo = TipoEjercicio.desde(tipoTexto);
        } catch (IllegalArgumentException e) {
            throw new FormatoInvalidoException("Línea " + numeroLinea + ": " + e.getMessage());
        }
        try {
            nivel = NivelIntensidad.desde(nivelTexto);
        } catch (IllegalArgumentException e) {
            throw new FormatoInvalidoException("Línea " + numeroLinea + ": " + e.getMessage());
        }

        // Campos numéricos.
        int tiempo = parsearEntero(tiempoTexto, "tiempo estimado", numeroLinea);
        int semana = parsearEntero(semanaTexto, "semana de último uso", numeroLinea);

        if (tiempo <= 0) {
            throw new FormatoInvalidoException(
                    "Línea " + numeroLinea + ": el tiempo estimado debe ser mayor que cero.");
        }
        if (semana < 0) {
            throw new FormatoInvalidoException(
                    "Línea " + numeroLinea + ": la semana de último uso no puede ser negativa.");
        }

        // Fábrica: se crea la subclase concreta según el tipo (polimorfismo).
        switch (tipo) {
            case CARDIOVASCULAR:
                return new EjercicioCardiovascular(codigo, nombre, nivel, tiempo, descripcion, semana);
            case FUERZA:
                return new EjercicioFuerza(codigo, nombre, nivel, tiempo, descripcion, semana);
            default:
                // No debería ocurrir, pero se cubre por seguridad.
                throw new FormatoInvalidoException(
                        "Línea " + numeroLinea + ": tipo de ejercicio no soportado.");
        }
    }

    /** Convierte un texto en entero, lanzando una excepción clara si no es un número. */
    private int parsearEntero(String texto, String nombreCampo, int numeroLinea)
            throws FormatoInvalidoException {
        try {
            return Integer.parseInt(texto);
        } catch (NumberFormatException e) {
            throw new FormatoInvalidoException(
                    "Línea " + numeroLinea + ": el campo \"" + nombreCampo
                            + "\" debe ser un número entero (valor recibido: \"" + texto + "\").");
        }
    }
}
