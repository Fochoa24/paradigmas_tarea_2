package backend.excepciones;

/**
 * Se lanza cuando una línea del archivo no trae todos los campos requeridos o
 * trae campos obligatorios vacíos (por ejemplo, falta el nombre o el código).
 * Cubre el caso "información incompleta" exigido por la rúbrica.
 */
public class DatosIncompletosException extends CargaException {

    public DatosIncompletosException(String mensaje) {
        super(mensaje);
    }

    public DatosIncompletosException(String mensaje, Throwable causa) {
        super(mensaje, causa);
    }
}
