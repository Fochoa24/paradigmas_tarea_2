package backend.excepciones;

/**
 * Excepción base para todos los errores que pueden ocurrir al cargar ejercicios
 * desde el archivo de datos.
 *
 * <p><b>Decisión de diseño:</b> el enunciado exige manejar los errores "mediante
 * excepciones". Se define una jerarquía propia (excepciones <i>checked</i>, es decir
 * que el compilador obliga a tratarlas) para distinguir con claridad las tres causas
 * que pide la rúbrica: archivo inexistente, formato incorrecto e información
 * incompleta. Las subclases concretas son
 * {@link ArchivoNoEncontradoException}, {@link FormatoInvalidoException} y
 * {@link DatosIncompletosException}.</p>
 */
public class CargaException extends Exception {

    public CargaException(String mensaje) {
        super(mensaje);
    }

    public CargaException(String mensaje, Throwable causa) {
        super(mensaje, causa);
    }
}
