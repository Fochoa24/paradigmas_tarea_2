package backend.excepciones;

/**
 * Se lanza cuando una línea del archivo no respeta el formato esperado: por
 * ejemplo, un tipo o nivel desconocido, un número mal escrito o un código
 * duplicado. Cubre el caso "formato incorrecto" exigido por la rúbrica.
 */
public class FormatoInvalidoException extends CargaException {

    public FormatoInvalidoException(String mensaje) {
        super(mensaje);
    }

    public FormatoInvalidoException(String mensaje, Throwable causa) {
        super(mensaje, causa);
    }
}
