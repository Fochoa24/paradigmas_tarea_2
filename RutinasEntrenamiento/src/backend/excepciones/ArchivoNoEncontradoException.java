package backend.excepciones;

/**
 * Se lanza cuando el archivo de ejercicios indicado no existe o no se puede leer.
 * Cubre el caso "archivo inexistente" exigido por la rúbrica.
 */
public class ArchivoNoEncontradoException extends CargaException {

    public ArchivoNoEncontradoException(String mensaje) {
        super(mensaje);
    }

    public ArchivoNoEncontradoException(String mensaje, Throwable causa) {
        super(mensaje, causa);
    }
}
