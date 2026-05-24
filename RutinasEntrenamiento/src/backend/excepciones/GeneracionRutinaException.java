package backend.excepciones;

/**
 * Se lanza cuando no es posible construir la rutina solicitada; por ejemplo,
 * cuando no hay suficientes ejercicios disponibles del tipo y nivel pedidos
 * (considerando la restricción de no repetición en semanas consecutivas), o
 * cuando los parámetros solicitados no son válidos.
 */
public class GeneracionRutinaException extends Exception {

    public GeneracionRutinaException(String mensaje) {
        super(mensaje);
    }
}
