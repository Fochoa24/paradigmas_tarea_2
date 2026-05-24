# -*- coding: utf-8 -*-
"""
Generador del Informe de Diseño - Tarea 2 PTEC102
Sistema de Gestión de Rutinas de Entrenamiento Personalizadas
"""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle,
    HRFlowable, KeepTogether
)
from reportlab.platypus.flowables import Flowable
from reportlab.graphics import renderPDF
from svglib.svglib import svg2rlg

# ─────────────────────────────────────────────
# RUTAS
# ─────────────────────────────────────────────
BASE = os.path.dirname(os.path.abspath(__file__))
SVG_PATH = os.path.join(BASE, "Diagrama", "diagrama_backend.svg")
OUT_PDF  = os.path.join(BASE, "Informe_Diseno_Tarea2.pdf")

# ─────────────────────────────────────────────
# COLORES INSTITUCIONALES
# ─────────────────────────────────────────────
AZUL_OSCURO  = colors.HexColor("#1A2F5A")
AZUL_MEDIO   = colors.HexColor("#2563EB")
AZUL_CLARO   = colors.HexColor("#DBEAFE")
GRIS_OSCURO  = colors.HexColor("#374151")
GRIS_CLARO   = colors.HexColor("#F3F4F6")
VERDE_SUAVE  = colors.HexColor("#ECFDF5")
ROJO_SUAVE   = colors.HexColor("#FEF2F2")
AMARILLO_SUAVE = colors.HexColor("#FFFBEB")
BLANCO       = colors.white
NEGRO        = colors.black

# ─────────────────────────────────────────────
# ESTILOS
# ─────────────────────────────────────────────
styles = getSampleStyleSheet()

# Título de portada
estiloTituloPortada = ParagraphStyle(
    "TituloPortada",
    parent=styles["Title"],
    fontName="Helvetica-Bold",
    fontSize=22,
    leading=28,
    textColor=AZUL_OSCURO,
    alignment=TA_CENTER,
    spaceAfter=6,
)
estiloSubtituloPortada = ParagraphStyle(
    "SubtituloPortada",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=14,
    leading=20,
    textColor=AZUL_MEDIO,
    alignment=TA_CENTER,
    spaceAfter=4,
)
estiloPortadaDato = ParagraphStyle(
    "PortadaDato",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=11,
    leading=16,
    textColor=GRIS_OSCURO,
    alignment=TA_CENTER,
    spaceAfter=2,
)
estiloPortadaLabel = ParagraphStyle(
    "PortadaLabel",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=11,
    leading=16,
    textColor=AZUL_OSCURO,
    alignment=TA_CENTER,
    spaceAfter=1,
)

# Secciones
estiloH1 = ParagraphStyle(
    "H1",
    parent=styles["Heading1"],
    fontName="Helvetica-Bold",
    fontSize=16,
    leading=20,
    textColor=AZUL_OSCURO,
    spaceBefore=18,
    spaceAfter=8,
    borderPad=4,
)
estiloH2 = ParagraphStyle(
    "H2",
    parent=styles["Heading2"],
    fontName="Helvetica-Bold",
    fontSize=13,
    leading=17,
    textColor=AZUL_MEDIO,
    spaceBefore=14,
    spaceAfter=6,
)
estiloH3 = ParagraphStyle(
    "H3",
    parent=styles["Heading3"],
    fontName="Helvetica-Bold",
    fontSize=11,
    leading=15,
    textColor=GRIS_OSCURO,
    spaceBefore=10,
    spaceAfter=4,
)
estiloNormal = ParagraphStyle(
    "Cuerpo",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=10.5,
    leading=15,
    textColor=GRIS_OSCURO,
    alignment=TA_JUSTIFY,
    spaceAfter=6,
)
estiloLista = ParagraphStyle(
    "Lista",
    parent=estiloNormal,
    leftIndent=18,
    spaceAfter=3,
    bulletIndent=6,
)
estiloListaSub = ParagraphStyle(
    "ListaSub",
    parent=estiloNormal,
    leftIndent=34,
    spaceAfter=2,
    bulletIndent=22,
)
estiloCode = ParagraphStyle(
    "Code",
    parent=styles["Code"],
    fontName="Courier",
    fontSize=8.5,
    leading=12,
    backColor=GRIS_CLARO,
    leftIndent=10,
    rightIndent=10,
    spaceAfter=6,
)
estiloTablaTitulo = ParagraphStyle(
    "TablaTitulo",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=9,
    textColor=BLANCO,
    alignment=TA_CENTER,
)
estiloTablaCell = ParagraphStyle(
    "TablaCell",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=8.5,
    leading=12,
    textColor=GRIS_OSCURO,
)
estiloPiePagina = ParagraphStyle(
    "Pie",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=8,
    textColor=colors.grey,
    alignment=TA_CENTER,
)

# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────
def h1(texto):
    return [
        HRFlowable(width="100%", thickness=2, color=AZUL_OSCURO, spaceAfter=4),
        Paragraph(texto, estiloH1),
    ]

def h2(texto):
    return Paragraph(texto, estiloH2)

def h3(texto):
    return Paragraph(texto, estiloH3)

def p(texto):
    return Paragraph(texto, estiloNormal)

def li(texto, sub=False):
    estilo = estiloListaSub if sub else estiloLista
    return Paragraph(f"• {texto}", estilo)

def sep(espacio=6):
    return Spacer(1, espacio)

def caja_info(titulo, contenido_paragraphs, color_fondo=AZUL_CLARO):
    """Cuadro destacado con título y contenido."""
    datos = [[Paragraph(titulo, estiloTablaTitulo)]]
    for c in contenido_paragraphs:
        datos.append([c])
    tabla = Table(datos, colWidths=[16.5*cm])
    tabla.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), AZUL_OSCURO),
        ("BACKGROUND", (0,1), (-1,-1), color_fondo),
        ("BOX",        (0,0), (-1,-1), 1, AZUL_MEDIO),
        ("INNERGRID",  (0,0), (-1,-1), 0.25, colors.lightgrey),
        ("TOPPADDING",  (0,0), (-1,-1), 5),
        ("BOTTOMPADDING",(0,0), (-1,-1), 5),
        ("LEFTPADDING", (0,0), (-1,-1), 8),
        ("RIGHTPADDING",(0,0), (-1,-1), 8),
    ]))
    return tabla

# ─────────────────────────────────────────────
# NUMERACIÓN DE PÁGINAS
# ─────────────────────────────────────────────
def pie_de_pagina(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawCentredString(A4[0]/2, 1.5*cm,
        f"Universidad Andrés Bello — Paradigmas de Programación (PTEC102) — Tarea 2")
    canvas.drawRightString(A4[0] - 2*cm, 1.5*cm, f"Página {doc.page}")
    canvas.restoreState()

def pie_de_pagina_portada(canvas, doc):
    """Sin pie en la portada."""
    pass

# ─────────────────────────────────────────────
# CONTENIDO
# ─────────────────────────────────────────────
def construir_contenido():
    story = []

    # ═══════════════════════════════════════
    # PORTADA
    # ═══════════════════════════════════════
    story.append(Spacer(1, 3*cm))

    # Banda superior decorativa
    tabla_banda = Table([["UNIVERSIDAD ANDRÉS BELLO"]], colWidths=[16.5*cm])
    tabla_banda.setStyle(TableStyle([
        ("BACKGROUND",    (0,0),(-1,-1), AZUL_OSCURO),
        ("TEXTCOLOR",     (0,0),(-1,-1), BLANCO),
        ("FONTNAME",      (0,0),(-1,-1), "Helvetica-Bold"),
        ("FONTSIZE",      (0,0),(-1,-1), 14),
        ("ALIGNMENT",     (0,0),(-1,-1), "CENTER"),
        ("TOPPADDING",    (0,0),(-1,-1), 10),
        ("BOTTOMPADDING", (0,0),(-1,-1), 10),
    ]))
    story.append(tabla_banda)
    story.append(sep(4))

    tabla_fac = Table([["Facultad de Ingeniería"]], colWidths=[16.5*cm])
    tabla_fac.setStyle(TableStyle([
        ("BACKGROUND",    (0,0),(-1,-1), AZUL_MEDIO),
        ("TEXTCOLOR",     (0,0),(-1,-1), BLANCO),
        ("FONTNAME",      (0,0),(-1,-1), "Helvetica"),
        ("FONTSIZE",      (0,0),(-1,-1), 12),
        ("ALIGNMENT",     (0,0),(-1,-1), "CENTER"),
        ("TOPPADDING",    (0,0),(-1,-1), 7),
        ("BOTTOMPADDING", (0,0),(-1,-1), 7),
    ]))
    story.append(tabla_fac)
    story.append(sep(2*cm))

    story.append(Paragraph("INFORME DE DISEÑO", estiloTituloPortada))
    story.append(sep(8))

    story.append(Paragraph(
        "Sistema de Gestión de Rutinas de<br/>Entrenamiento Personalizadas",
        estiloSubtituloPortada
    ))
    story.append(sep(4))
    story.append(Paragraph(
        "Tarea 2 — Paradigmas de Programación (PTEC102)",
        estiloPortadaDato
    ))
    story.append(sep(2.5*cm))

    # Tabla de datos portada
    datos_portada = [
        ["Carrera:", "[Ingeniería Civil en Informática / Nombre de la Carrera]"],
        ["Asignatura:", "Paradigmas de Programación — PTEC102"],
        ["NRC:", "[NRC del curso]"],
        ["Ciudad:", "Santiago, Chile"],
        ["Fecha de entrega:", "Mayo 2026"],
    ]
    tabla_datos = Table(datos_portada, colWidths=[5*cm, 11.5*cm])
    tabla_datos.setStyle(TableStyle([
        ("FONTNAME",      (0,0), (0,-1), "Helvetica-Bold"),
        ("FONTNAME",      (1,0), (1,-1), "Helvetica"),
        ("FONTSIZE",      (0,0), (-1,-1), 10.5),
        ("TEXTCOLOR",     (0,0), (0,-1), AZUL_OSCURO),
        ("TEXTCOLOR",     (1,0), (1,-1), GRIS_OSCURO),
        ("TOPPADDING",    (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("ROWBACKGROUNDS",(0,0), (-1,-1), [BLANCO, GRIS_CLARO]),
        ("BOX",           (0,0), (-1,-1), 0.5, colors.lightgrey),
        ("INNERGRID",     (0,0), (-1,-1), 0.5, colors.lightgrey),
    ]))
    story.append(tabla_datos)
    story.append(sep(1.5*cm))

    # Integrantes
    story.append(Paragraph("Integrantes del Equipo", estiloPortadaLabel))
    story.append(sep(6))
    integrantes = [
        ["N°", "Nombre completo", "RUT"],
        ["1", "[Nombre Integrante 1]", "[RUT 1]"],
        ["2", "[Nombre Integrante 2]", "[RUT 2]"],
        ["3", "[Nombre Integrante 3]", "[RUT 3]"],
        ["4", "[Nombre Integrante 4]", "[RUT 4]"],
    ]
    tabla_int = Table(integrantes, colWidths=[1.5*cm, 10*cm, 5*cm])
    tabla_int.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,0), AZUL_OSCURO),
        ("TEXTCOLOR",     (0,0), (-1,0), BLANCO),
        ("FONTNAME",      (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTNAME",      (0,1), (-1,-1), "Helvetica"),
        ("FONTSIZE",      (0,0), (-1,-1), 10),
        ("ALIGNMENT",     (0,0), (-1,-1), "CENTER"),
        ("ROWBACKGROUNDS",(0,1), (-1,-1), [BLANCO, AZUL_CLARO]),
        ("BOX",           (0,0), (-1,-1), 1, AZUL_MEDIO),
        ("INNERGRID",     (0,0), (-1,-1), 0.5, colors.lightgrey),
        ("TOPPADDING",    (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
    ]))
    story.append(tabla_int)

    story.append(PageBreak())

    # ═══════════════════════════════════════
    # 1. INTRODUCCIÓN
    # ═══════════════════════════════════════
    for e in h1("1. Introducción"):
        story.append(e)

    story.append(h2("1.1 Motivación"))
    story.append(p(
        "En el ámbito del entrenamiento deportivo y el acondicionamiento físico, la "
        "<b>personalización</b> es una variable crítica para el éxito de los usuarios. Los instructores "
        "deben lidiar constantemente con la selección de ejercicios basados en niveles de intensidad "
        "específicos y objetivos personales, cuidando a su vez de no repetir estímulos musculares o "
        "aeróbicos en semanas consecutivas para maximizar los progresos y reducir el riesgo de lesiones."
    ))
    story.append(p(
        "La automatización de este proceso de planificación reduce la carga administrativa de los "
        "entrenadores y minimiza el error humano en las restricciones lógicas del diseño de rutinas. "
        "Este proyecto aborda dicho desafío mediante la construcción de un sistema de software "
        "modular con interfaz gráfica, aplicando los principios de la Programación Orientada a "
        "Objetos (POO) y la Programación Orientada a Eventos."
    ))

    story.append(h2("1.2 Objetivo del Trabajo"))
    story.append(p(
        "El objetivo principal de este trabajo es diseñar e implementar un sistema de software "
        "modular con interfaz gráfica (GUI) utilizando la biblioteca <b>Java Swing</b>. Dicho sistema "
        "debe permitir:"
    ))
    story.append(li(
        "<b>Carga y validación robusta</b> de conjuntos de ejercicios desde archivos externos (CSV), "
        "utilizando un esquema jerárquico de excepciones para el manejo de errores."
    ))
    story.append(li(
        "<b>Generación inteligente de rutinas personalizadas</b>, basada en parámetros específicos "
        "(cantidad de ejercicios por tipo y nivel de intensidad), aplicando la restricción de no "
        "repetición de ejercicios en semanas consecutivas."
    ))
    story.append(li(
        "<b>Revisión secuencial e interactiva</b> de cada ejercicio en la rutina generada, "
        "con navegación hacia adelante y hacia atrás."
    ))
    story.append(li(
        "<b>Despliegue de un resumen estadístico</b> de la rutina generada: totales por tipo, "
        "por nivel de intensidad y tiempo estimado."
    ))
    story.append(p(
        "Adicionalmente, se busca aplicar rigurosamente los principios de la <b>Programación "
        "Orientada a Objetos (POO)</b> —herencia, polimorfismo, encapsulamiento— y la "
        "<b>Programación Orientada a Eventos</b> mediante el patrón Observer para garantizar la "
        "separación de responsabilidades y la reactividad de la interfaz."
    ))

    story.append(h2("1.3 Estructura del Documento"))
    story.append(p("Este informe se divide en las siguientes secciones:"))
    story.append(li("<b>Sección 1 – Introducción:</b> Contextualización del problema, motivación y objetivos."))
    story.append(li(
        "<b>Sección 2 – Descripción de la Solución:</b> Explicación del modelo de clases diseñado, "
        "la justificación de las decisiones de arquitectura adoptadas y la comunicación asíncrona "
        "mediante el patrón Observer."
    ))
    story.append(li("<b>Sección 3 – Diagrama de Clases UML:</b> Diagrama completo con todas las relaciones estructurales del sistema."))
    story.append(li("<b>Sección 4 – Conclusión:</b> Reflexión académica sobre los paradigmas utilizados y aprendizajes obtenidos."))

    story.append(PageBreak())

    # ═══════════════════════════════════════
    # 2. DESCRIPCIÓN DE LA SOLUCIÓN
    # ═══════════════════════════════════════
    for e in h1("2. Descripción de la Solución"):
        story.append(e)

    story.append(p(
        "El diseño de software propuesto implementa una arquitectura basada en la separación estricta "
        "de responsabilidades entre la lógica del negocio (<b>backend</b>) y la visualización interactiva "
        "(<b>frontend</b>), adhiriéndose al patrón arquitectónico <b>Modelo-Vista-Controlador (MVC)</b> "
        "adaptado para programación orientada a eventos. La comunicación entre ambas capas se realiza "
        "de forma completamente asíncrona mediante el <b>patrón Observer (notificación-suscripción)</b>."
    ))

    story.append(h2("2.1 Arquitectura General del Sistema"))

    # Cuadro resumen de paquetes
    resumen_paquetes = [
        [Paragraph("<b>Paquete</b>", estiloTablaTitulo),
         Paragraph("<b>Subpaquetes</b>", estiloTablaTitulo),
         Paragraph("<b>Responsabilidad</b>", estiloTablaTitulo)],
        [Paragraph("backend", estiloTablaCell),
         Paragraph("modelo, eventos, persistencia, excepciones, servicio", estiloTablaCell),
         Paragraph("Lógica de negocio, entidades, carga de datos y manejo de errores", estiloTablaCell)],
        [Paragraph("frontend", estiloTablaCell),
         Paragraph("(raíz)", estiloTablaCell),
         Paragraph("Ventanas Swing que presentan la GUI y reaccionan a notificaciones", estiloTablaCell)],
        [Paragraph("app", estiloTablaCell),
         Paragraph("(raíz)", estiloTablaCell),
         Paragraph("Punto de entrada: cablea el backend con el frontend y arranca la GUI", estiloTablaCell)],
    ]
    tabla_paq = Table(resumen_paquetes, colWidths=[3*cm, 6.5*cm, 7*cm])
    tabla_paq.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,0), AZUL_OSCURO),
        ("ROWBACKGROUNDS",(0,1), (-1,-1), [BLANCO, AZUL_CLARO]),
        ("BOX",           (0,0), (-1,-1), 1, AZUL_MEDIO),
        ("INNERGRID",     (0,0), (-1,-1), 0.5, colors.lightgrey),
        ("TOPPADDING",    (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING",   (0,0), (-1,-1), 6),
        ("RIGHTPADDING",  (0,0), (-1,-1), 6),
        ("VALIGN",        (0,0), (-1,-1), "MIDDLE"),
    ]))
    story.append(tabla_paq)
    story.append(sep(10))

    story.append(h2("2.2 Capa de Lógica de Negocio (Backend)"))

    story.append(h3("2.2.1 GestorEntrenamiento — Fachada y Controlador"))
    story.append(p(
        "Clase central del backend. Hereda de <b>Publicador</b>, comportándose como el sujeto "
        "observable en el patrón Observer. Concentra toda la lógica de negocio y es el único "
        "punto de contacto del frontend con el sistema."
    ))
    story.append(p(
        "Mantiene en memoria: (1) el listado completo de ejercicios cargados "
        "(<code>List&lt;Ejercicio&gt;</code>), (2) la rutina actualmente generada "
        "(<code>Rutina rutinaActual</code>) y (3) el índice de navegación "
        "(<code>int indiceNavegacion</code>)."
    ))
    story.append(p(
        "Todas las operaciones que consumen tiempo (carga, generación, navegación) se delegan a "
        "un <b>hilo de ejecución secundario único</b> (<code>ExecutorService</code>), garantizando "
        "que el hilo principal de la interfaz (EDT) nunca se bloquee. Al completar cada tarea, "
        "publica una <code>Notificacion</code> a través del despachador configurado con "
        "<code>SwingUtilities::invokeLater</code>, asegurando que las actualizaciones lleguen "
        "siempre al hilo correcto de Swing."
    ))

    story.append(h3("2.2.2 CargadorEjerciciosCSV — Persistencia"))
    story.append(p(
        "Clase de acceso a datos exclusivamente responsable de leer, parsear y validar el archivo "
        "CSV de ejercicios. Implementa un parser robusto línea a línea con las siguientes "
        "validaciones encadenadas:"
    ))
    story.append(li("Existencia y legibilidad del archivo (<code>ArchivoNoEncontradoException</code>)."))
    story.append(li("Exactitud de columnas: se esperan exactamente 7 campos por línea (<code>DatosIncompletosException</code>)."))
    story.append(li("Campos obligatorios no vacíos: código, nombre y descripción (<code>DatosIncompletosException</code>)."))
    story.append(li("Tipo y nivel válidos mediante métodos de conversión tolerantes en los enums (<code>FormatoInvalidoException</code>)."))
    story.append(li("Valores numéricos correctos: tiempo &gt; 0 y semana ≥ 0 (<code>FormatoInvalidoException</code>)."))
    story.append(li("Unicidad de códigos mediante un <code>HashSet&lt;String&gt;</code> auxiliar (<code>FormatoInvalidoException</code>)."))
    story.append(p(
        "El campo <b>descripción</b> se ubica al final intencionalmente para permitir comas "
        "internas sin corromper el formato. El método <code>split(\",\", 7)</code> con límite "
        "garantiza que los primeros 6 campos se separen y el séptimo conserve su contenido completo."
    ))
    story.append(p(
        "La <b>decisión de diseño clave</b> en este componente es el uso de un <b>patrón fábrica "
        "simple</b>: el método <code>procesarLinea()</code> determina el tipo del ejercicio "
        "e instancia la subclase concreta apropiada (<code>EjercicioCardiovascular</code> o "
        "<code>EjercicioFuerza</code>), sin que el resto del sistema conozca los detalles de construcción."
    ))

    story.append(h3("2.2.3 Modelo de Dominio"))
    story.append(p(
        "Las clases del modelo representan las entidades del mundo real del problema:"
    ))

    modelo_datos = [
        [Paragraph("<b>Clase</b>", estiloTablaTitulo),
         Paragraph("<b>Tipo</b>", estiloTablaTitulo),
         Paragraph("<b>Descripción y Justificación</b>", estiloTablaTitulo)],
        [Paragraph("Ejercicio", estiloTablaCell),
         Paragraph("Abstracta", estiloTablaCell),
         Paragraph("Clase base con todos los atributos comunes. Abstracta para forzar la especialización y prevenir instanciación sin categoría física.", estiloTablaCell)],
        [Paragraph("EjercicioCardiovascular", estiloTablaCell),
         Paragraph("Concreta", estiloTablaCell),
         Paragraph("Extiende Ejercicio. Implementa getTipo()=CARDIOVASCULAR y getFocoPrincipal() con su descripción aeróbica.", estiloTablaCell)],
        [Paragraph("EjercicioFuerza", estiloTablaCell),
         Paragraph("Concreta", estiloTablaCell),
         Paragraph("Extiende Ejercicio. Implementa getTipo()=FUERZA y getFocoPrincipal() con foco muscular.", estiloTablaCell)],
        [Paragraph("Rutina", estiloTablaCell),
         Paragraph("Concreta", estiloTablaCell),
         Paragraph("Agrupa la lista de ejercicios seleccionados para un cliente y semana. Lista inmutable (unmodifiableList).", estiloTablaCell)],
        [Paragraph("SolicitudRutina", estiloTablaCell),
         Paragraph("DTO", estiloTablaCell),
         Paragraph("Encapsula los 6 parámetros del formulario de generación en un solo objeto, limpiando las firmas de los métodos.", estiloTablaCell)],
        [Paragraph("Estadisticas", estiloTablaCell),
         Paragraph("Inmutable / Util", estiloTablaCell),
         Paragraph("Calcula en un solo recorrido el total, tiempo, conteo por tipo y por nivel usando EnumMap eficiente.", estiloTablaCell)],
        [Paragraph("EstadoNavegacion", estiloTablaCell),
         Paragraph("DTO", estiloTablaCell),
         Paragraph("Describe el estado exacto de navegación: índice actual, total, esPrimero(), esUltimo(). Evita que el frontend calcule lógica de negocio.", estiloTablaCell)],
        [Paragraph("NivelIntensidad", estiloTablaCell),
         Paragraph("Enum", estiloTablaCell),
         Paragraph("4 valores: BASICO, INTERMEDIO, AVANZADO, ALTO_RENDIMIENTO. Método estático desde() para parsing tolerante desde CSV.", estiloTablaCell)],
        [Paragraph("TipoEjercicio", estiloTablaCell),
         Paragraph("Enum", estiloTablaCell),
         Paragraph("2 valores: CARDIOVASCULAR, FUERZA. Mismo patrón de parsing tolerante.", estiloTablaCell)],
    ]
    tabla_modelo = Table(modelo_datos, colWidths=[4*cm, 2.5*cm, 10*cm])
    tabla_modelo.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,0), AZUL_OSCURO),
        ("ROWBACKGROUNDS",(0,1), (-1,-1), [BLANCO, VERDE_SUAVE]),
        ("BOX",           (0,0), (-1,-1), 1, AZUL_MEDIO),
        ("INNERGRID",     (0,0), (-1,-1), 0.5, colors.lightgrey),
        ("TOPPADDING",    (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING",   (0,0), (-1,-1), 6),
        ("RIGHTPADDING",  (0,0), (-1,-1), 6),
        ("VALIGN",        (0,0), (-1,-1), "TOP"),
    ]))
    story.append(tabla_modelo)

    story.append(h3("2.2.4 Jerarquía de Excepciones"))
    story.append(p(
        "Se diseñó una jerarquía de <b>excepciones comprobadas (<i>checked exceptions</i>)</b> para "
        "garantizar que el compilador obligue al programador a tratar cada tipo de fallo:"
    ))
    story.append(li("<b>CargaException</b> (base): agrupa todos los errores de carga del archivo de datos."))
    story.append(li("<b>ArchivoNoEncontradoException</b>: archivo faltante, inexistente o sin permisos de lectura.", sub=True))
    story.append(li("<b>DatosIncompletosException</b>: campos vacíos o insuficientes columnas en una línea.", sub=True))
    story.append(li("<b>FormatoInvalidoException</b>: tipo/nivel desconocido, número inválido, código duplicado.", sub=True))
    story.append(li("<b>GeneracionRutinaException</b>: imposibilidad de cumplir la solicitud de rutina (sin ejercicios disponibles, parámetros inválidos)."))
    story.append(p(
        "Esta taxonomía permite capturar el error a bajo nivel en el backend, propagarlo como una "
        "notificación al frontend, y mostrar al usuario un mensaje contextualizado y preciso sobre "
        "la causa del fallo."
    ))

    story.append(PageBreak())

    story.append(h2("2.3 Capa de Presentación (Frontend)"))
    story.append(p(
        "Todas las ventanas del frontend implementan la interfaz <code>Suscriptor</code> del patrón "
        "Observer, lo que les permite recibir notificaciones asíncronas del backend sin que este "
        "conozca los tipos concretos de las ventanas. El frontend es completamente <b>reactivo</b>: "
        "no contiene lógica de negocio ni calcula resultados por sí mismo."
    ))

    ventanas_datos = [
        [Paragraph("<b>Ventana</b>", estiloTablaTitulo),
         Paragraph("<b>Tipo Swing</b>", estiloTablaTitulo),
         Paragraph("<b>Responsabilidad</b>", estiloTablaTitulo),
         Paragraph("<b>Notificaciones que maneja</b>", estiloTablaTitulo)],
        [Paragraph("VentanaPrincipal", estiloTablaCell),
         Paragraph("JFrame", estiloTablaCell),
         Paragraph("Ventana inicial. Permite cargar el archivo y muestra estadísticas de los ejercicios disponibles.", estiloTablaCell),
         Paragraph("EJERCICIOS_CARGADOS, ERROR_CARGA", estiloTablaCell)],
        [Paragraph("VentanaGeneracion", estiloTablaCell),
         Paragraph("JDialog Modal", estiloTablaCell),
         Paragraph("Formulario para ingresar cliente, semana, cantidades y niveles. Envía SolicitudRutina al backend.", estiloTablaCell),
         Paragraph("RUTINA_GENERADA, ERROR_GENERACION", estiloTablaCell)],
        [Paragraph("VentanaRevision", estiloTablaCell),
         Paragraph("JDialog Modal", estiloTablaCell),
         Paragraph("Muestra un ejercicio a la vez con navegación. Deshabilita 'Volver' en primer ejercicio; cambia 'Siguiente' a 'Resumen de la rutina' en el último.", estiloTablaCell),
         Paragraph("ESTADO_NAVEGACION, RESUMEN_RUTINA", estiloTablaCell)],
        [Paragraph("VentanaResumen", estiloTablaCell),
         Paragraph("JDialog Modal", estiloTablaCell),
         Paragraph("Muestra el consolidado final: ejercicios por tipo, por nivel y tiempo total. Solo presenta datos; no implementa Suscriptor.", estiloTablaCell),
         Paragraph("(Recibe Estadisticas directamente)", estiloTablaCell)],
    ]
    tabla_vent = Table(ventanas_datos, colWidths=[3.8*cm, 2.8*cm, 6.5*cm, 3.4*cm])
    tabla_vent.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,0), AZUL_OSCURO),
        ("ROWBACKGROUNDS",(0,1), (-1,-1), [BLANCO, AMARILLO_SUAVE]),
        ("BOX",           (0,0), (-1,-1), 1, AZUL_MEDIO),
        ("INNERGRID",     (0,0), (-1,-1), 0.5, colors.lightgrey),
        ("TOPPADDING",    (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING",   (0,0), (-1,-1), 6),
        ("RIGHTPADDING",  (0,0), (-1,-1), 6),
        ("VALIGN",        (0,0), (-1,-1), "TOP"),
    ]))
    story.append(tabla_vent)

    story.append(sep(12))
    story.append(h2("2.4 Patrón Observer: Notificación-Suscripción"))
    story.append(p(
        "La comunicación entre backend y frontend se implementa íntegramente mediante el "
        "<b>patrón Observer</b>, utilizando las clases <code>Publicador</code> (sujeto) y "
        "la interfaz <code>Suscriptor</code> (observador). Este mecanismo garantiza el "
        "<b>Principio de Inversión de Dependencias (DIP)</b>: el backend nunca importa ni "
        "conoce las clases de Swing; solo conoce la interfaz <code>Suscriptor</code>."
    ))

    flujo = [
        ["Paso", "Actor", "Acción"],
        ["1", "Frontend (EDT)", "El usuario interactúa con un botón. La ventana invoca un método del GestorEntrenamiento (ej. cargarEjercicios(File))."],
        ["2", "GestorEntrenamiento", "Encola la tarea en el ExecutorService (hilo de fondo). El EDT queda libre inmediatamente → la GUI no se congela."],
        ["3", "Hilo de fondo", "Ejecuta la operación (carga CSV, construye rutina, etc.). Al terminar, llama a notificar(TipoNotificacion, datos)."],
        ["4", "Publicador", "Itera la lista de Suscriptores y, para cada uno, ejecuta a través del despachador (SwingUtilities::invokeLater)."],
        ["5", "Frontend (EDT)", "recibirNotificacion() se invoca en el hilo correcto de Swing. La ventana actualiza sus componentes gráficos de forma segura."],
    ]
    tabla_flujo = Table(flujo, colWidths=[1.2*cm, 4*cm, 11.3*cm])
    tabla_flujo.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,0), AZUL_OSCURO),
        ("TEXTCOLOR",     (0,0), (-1,0), BLANCO),
        ("FONTNAME",      (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTNAME",      (0,1), (-1,-1), "Helvetica"),
        ("FONTSIZE",      (0,0), (-1,-1), 9),
        ("ROWBACKGROUNDS",(0,1), (-1,-1), [BLANCO, AZUL_CLARO]),
        ("BOX",           (0,0), (-1,-1), 1, AZUL_MEDIO),
        ("INNERGRID",     (0,0), (-1,-1), 0.5, colors.lightgrey),
        ("TOPPADDING",    (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING",   (0,0), (-1,-1), 6),
        ("RIGHTPADDING",  (0,0), (-1,-1), 6),
        ("VALIGN",        (0,0), (-1,-1), "TOP"),
        ("ALIGNMENT",     (0,0), (0,-1), "CENTER"),
    ]))
    story.append(tabla_flujo)

    story.append(PageBreak())

    story.append(h2("2.5 Justificación de las Relaciones del Diagrama de Clases"))

    story.append(h3("1. Herencia — Ejercicio → EjercicioCardiovascular / EjercicioFuerza"))
    story.append(p(
        "<b>Relación:</b> Herencia (extiende). Representa la relación semántica <i>\"es un\"</i> (is-a). "
        "Dado que ambos tipos de ejercicio comparten atributos de base (código, nombre, tiempo, descripción) "
        "pero difieren en su comportamiento funcional y foco de entrenamiento físico, <code>Ejercicio</code> "
        "se define como <b>abstracta</b>. Esto obliga a delegar a las subclases la implementación concreta "
        "de <code>getTipo()</code> y <code>getFocoPrincipal()</code>, y previene la instanciación de un "
        "ejercicio genérico sin categoría física real — aplicando polimorfismo."
    ))

    story.append(h3("2. Herencia — Jerarquía de Excepciones"))
    story.append(p(
        "<b>Relación:</b> Herencia (extiende) de <code>Exception</code>. Se utiliza una taxonomía de "
        "excepciones comprobadas. <code>CargaException</code> agrupa cualquier falla en la persistencia; "
        "sus tres subclases concretas permiten diagnosticar con precisión el origen del fallo. Esto "
        "permite al frontend capturar el error y proporcionar retroalimentación detallada al usuario."
    ))

    story.append(h3("3. Realización — Suscriptor ← Ventanas del Frontend"))
    story.append(p(
        "<b>Relación:</b> Realización (implementa). Aplica el <b>Principio de Inversión de Dependencias</b>: "
        "el backend no conoce las clases concretas de Swing. Solo mantiene referencias del tipo "
        "<code>Suscriptor</code>. Esto permite cambiar el frontend completamente (consola, web) "
        "sin modificar ninguna línea de lógica de negocio."
    ))

    story.append(h3("4. Agregación — GestorEntrenamiento / Rutina → Ejercicio"))
    story.append(p(
        "<b>Relación:</b> Agregación. Los objetos <code>Ejercicio</code> existen de forma "
        "independiente al gestor y a las rutinas: si se destruye una <code>Rutina</code> o se "
        "recarga el archivo, los ejercicios del catálogo pueden subsistir y ser reutilizados. "
        "No es composición porque la vida de los ejercicios no depende de quién los contiene."
    ))

    story.append(h3("5. Asociación — Relaciones de Colaboración"))
    story.append(li("<b>GestorEntrenamiento → CargadorEjerciciosCSV:</b> El gestor delega la lectura del archivo al cargador (SRP)."))
    story.append(li("<b>GestorEntrenamiento → Rutina:</b> El gestor almacena la rutina activa para gestionar su navegación y estadísticas."))
    story.append(li("<b>Ventanas → GestorEntrenamiento:</b> Las ventanas referencian al gestor para invocar operaciones y suscribirse."))
    story.append(li("<b>EstadoNavegacion → Ejercicio:</b> DTO temporal que encapsula el ejercicio a mostrar, evitando acceso directo a la lista interna."))
    story.append(li("<b>Notificacion → TipoNotificacion:</b> El mensaje lleva un enum que le indica al frontend cómo interpretar el dato adjunto."))

    story.append(PageBreak())

    story.append(h2("2.6 Algoritmo de Generación de Rutinas"))
    story.append(p(
        "El método <code>construirRutina(SolicitudRutina)</code> implementa las restricciones lógicas "
        "del enunciado en cuatro pasos ordenados:"
    ))

    pasos_alg = [
        ["Paso", "Descripción"],
        ["1. Validación\nde parámetros",
         "Se verifica que existan ejercicios cargados, que la cantidad total solicitada sea > 0 "
         "y que la semana sea ≥ 1. Si no, se lanza GeneracionRutinaException con mensaje descriptivo."],
        ["2. Filtrado\nde candidatos",
         "Para cada tipo (CARDIOVASCULAR, FUERZA) se filtra el catálogo en memoria: solo se aceptan "
         "ejercicios cuyo tipo y nivel coincidan con lo solicitado, Y cuya semanaUltimoUso ≠ semanaActual - 1 "
         "(restricción de no repetición en semanas consecutivas). semanaUltimoUso = 0 significa nunca usado "
         "→ siempre disponible."],
        ["3. Verificación\nde disponibilidad",
         "Si los candidatos filtrados son insuficientes para cubrir la cantidad pedida de algún tipo, "
         "se lanza GeneracionRutinaException indicando el tipo y cuántos hay disponibles vs. cuántos se pidieron."],
        ["4. Selección\naleatoria y cierre",
         "Se aplica Collections.shuffle() a cada lista de candidatos para variabilidad. Se seleccionan "
         "los primeros N elementos de cada tipo. A los seleccionados se les actualiza semanaUltimoUso = semanaActual "
         "en memoria, inhibiéndolos para la semana S+1. Se construye y retorna el objeto Rutina."],
    ]
    tabla_alg = Table(pasos_alg, colWidths=[3.2*cm, 13.3*cm])
    tabla_alg.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,0), AZUL_OSCURO),
        ("TEXTCOLOR",     (0,0), (-1,0), BLANCO),
        ("FONTNAME",      (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTNAME",      (0,1), (-1,-1), "Helvetica"),
        ("FONTSIZE",      (0,0), (-1,-1), 9.5),
        ("FONTNAME",      (0,1), (0,-1), "Helvetica-Bold"),
        ("TEXTCOLOR",     (0,1), (0,-1), AZUL_MEDIO),
        ("ROWBACKGROUNDS",(0,1), (-1,-1), [BLANCO, VERDE_SUAVE]),
        ("BOX",           (0,0), (-1,-1), 1, AZUL_MEDIO),
        ("INNERGRID",     (0,0), (-1,-1), 0.5, colors.lightgrey),
        ("TOPPADDING",    (0,0), (-1,-1), 7),
        ("BOTTOMPADDING", (0,0), (-1,-1), 7),
        ("LEFTPADDING",   (0,0), (-1,-1), 8),
        ("RIGHTPADDING",  (0,0), (-1,-1), 8),
        ("VALIGN",        (0,0), (-1,-1), "TOP"),
    ]))
    story.append(tabla_alg)

    story.append(sep(12))
    story.append(h2("2.7 Validaciones en Carga de Datos"))

    val_datos = [
        [Paragraph("<b>Situación de Error</b>", estiloTablaTitulo),
         Paragraph("<b>Excepción</b>", estiloTablaTitulo),
         Paragraph("<b>Criterio de Validación</b>", estiloTablaTitulo)],
        [Paragraph("Archivo inexistente o sin permisos", estiloTablaCell),
         Paragraph("ArchivoNoEncontradoException", estiloTablaCell),
         Paragraph("archivo.exists() && archivo.canRead()", estiloTablaCell)],
        [Paragraph("Menos de 7 columnas o campos vacíos", estiloTablaCell),
         Paragraph("DatosIncompletosException", estiloTablaCell),
         Paragraph("campos.length < 7 o código/nombre/descripción en blanco", estiloTablaCell)],
        [Paragraph("Tipo de ejercicio desconocido", estiloTablaCell),
         Paragraph("FormatoInvalidoException", estiloTablaCell),
         Paragraph("TipoEjercicio.desde() lanza IllegalArgumentException", estiloTablaCell)],
        [Paragraph("Nivel de intensidad desconocido", estiloTablaCell),
         Paragraph("FormatoInvalidoException", estiloTablaCell),
         Paragraph("NivelIntensidad.desde() lanza IllegalArgumentException", estiloTablaCell)],
        [Paragraph("Tiempo ≤ 0 o semana < 0", estiloTablaCell),
         Paragraph("FormatoInvalidoException", estiloTablaCell),
         Paragraph("Validación numérica post-Integer.parseInt()", estiloTablaCell)],
        [Paragraph("Código duplicado en el archivo", estiloTablaCell),
         Paragraph("FormatoInvalidoException", estiloTablaCell),
         Paragraph("HashSet.add() retorna false si ya existía", estiloTablaCell)],
        [Paragraph("Archivo sin ningún ejercicio válido", estiloTablaCell),
         Paragraph("FormatoInvalidoException", estiloTablaCell),
         Paragraph("ejercicios.isEmpty() al finalizar la lectura", estiloTablaCell)],
    ]
    tabla_val = Table(val_datos, colWidths=[5*cm, 5.5*cm, 6*cm])
    tabla_val.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,0), AZUL_OSCURO),
        ("ROWBACKGROUNDS",(0,1), (-1,-1), [BLANCO, ROJO_SUAVE]),
        ("BOX",           (0,0), (-1,-1), 1, AZUL_MEDIO),
        ("INNERGRID",     (0,0), (-1,-1), 0.5, colors.lightgrey),
        ("TOPPADDING",    (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING",   (0,0), (-1,-1), 6),
        ("RIGHTPADDING",  (0,0), (-1,-1), 6),
        ("VALIGN",        (0,0), (-1,-1), "MIDDLE"),
    ]))
    story.append(tabla_val)

    story.append(PageBreak())

    story.append(h2("2.8 Navegación y Control de Estado"))
    story.append(p(
        "La revisión interactiva se diseñó bajo un esquema de <b>máquina de estados controlada "
        "desde el backend</b>. El estado lo posee exclusivamente el gestor; el frontend lo refleja "
        "sin calcular nada:"
    ))
    story.append(li(
        "<b>Primer ejercicio (índice == 0):</b> <code>EstadoNavegacion.esPrimero() = true</code>. "
        "La <code>VentanaRevision</code> deshabilita el botón 'Volver'."
    ))
    story.append(li(
        "<b>Ejercicios intermedios:</b> Ambos botones habilitados con sus textos normales."
    ))
    story.append(li(
        "<b>Último ejercicio (índice == total-1):</b> <code>EstadoNavegacion.esUltimo() = true</code>. "
        "El texto del botón 'Siguiente' cambia dinámicamente a 'Resumen de la rutina'. "
        "Al presionarlo, se invoca <code>gestor.solicitarResumen()</code>, que notifica con "
        "<code>RESUMEN_RUTINA</code>, y la <code>VentanaRevision</code> abre la "
        "<code>VentanaResumen</code> de forma modal."
    ))

    # ═══════════════════════════════════════
    # 3. DIAGRAMA DE CLASES
    # ═══════════════════════════════════════
    story.append(PageBreak())
    for e in h1("3. Diagrama de Clases UML"):
        story.append(e)

    story.append(p(
        "El siguiente diagrama UML representa la arquitectura completa del sistema, incluyendo "
        "la separación por paquetes, la jerarquía de herencia y las relaciones estructurales "
        "que garantizan el desacoplamiento entre el backend y el frontend."
    ))
    story.append(sep(8))

    # Incrustar el diagrama como imagen PNG (pre-renderizado desde el SVG)
    PNG_PATH = os.path.join(BASE, "Diagrama", "diagrama_uml.png")
    diagrama_incluido = False

    # Intento 1: PNG ya generado desde el SVG (vía renderPM)
    if os.path.exists(PNG_PATH):
        try:
            from reportlab.platypus import Image as RLImage
            from PIL import Image as PILImage
            PAGE_W = A4[0] - 4*cm   # ancho disponible
            PAGE_H = A4[1] - 6*cm   # alto disponible (descontando márgenes y pie)
            with PILImage.open(PNG_PATH) as pil_img:
                img_w, img_h = pil_img.size
            aspect = img_h / img_w
            # Ajustar para que quepa en la página respetando aspecto
            w = PAGE_W
            h = w * aspect
            if h > PAGE_H:
                h = PAGE_H
                w = h / aspect
            img = RLImage(PNG_PATH, width=w, height=h)
            story.append(img)
            diagrama_incluido = True
        except Exception:
            pass

    # Intento 2: renderizar SVG -> PNG en el momento (vía svglib + renderPM)
    if not diagrama_incluido:
        try:
            import warnings
            from svglib.svglib import svg2rlg as _svg2rlg
            from reportlab.graphics import renderPM as _renderPM
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                _drawing = _svg2rlg(SVG_PATH)
            if _drawing is not None:
                def _fix(node):
                    if hasattr(node, 'strokeDashArray') and node.strokeDashArray is not None:
                        if all(v == 0 for v in node.strokeDashArray):
                            node.strokeDashArray = None
                    if hasattr(node, 'contents'):
                        for c in node.contents:
                            _fix(c)
                _fix(_drawing)
                _renderPM.drawToFile(_drawing, PNG_PATH, fmt='PNG', dpi=150)
                from reportlab.platypus import Image as RLImage
                PAGE_W = A4[0] - 4*cm
                story.append(RLImage(PNG_PATH, width=PAGE_W))
                diagrama_incluido = True
        except Exception:
            pass

    if not diagrama_incluido:
        story.append(p(
            "<i>El diagrama de clases UML se encuentra en el archivo "
            "<b>Diagrama/diagrama_backend.svg</b> del repositorio. "
            "Ábralo en un navegador web o en VS Code, expórtelo como imagen PNG "
            "e insértelo aquí antes de la entrega final.</i>"
        ))

    story.append(PageBreak())

    # ═══════════════════════════════════════
    # 4. CONCLUSIÓN
    # ═══════════════════════════════════════
    for e in h1("4. Conclusión"):
        story.append(e)

    story.append(h2("4.1 Reflexión sobre el Trabajo Realizado"))
    story.append(p(
        "La resolución de esta tarea permitió experimentar de forma práctica con las complejidades "
        "del diseño de sistemas interactivos multitarea. Mantener la lógica separada del entorno "
        "gráfico exige establecer protocolos de comunicación bien definidos —el patrón Observer "
        "en este caso— que desacoplen completamente ambas capas. La modularidad obtenida hace que "
        "el backend sea testeable de forma completamente independiente (sin interfaz gráfica) y "
        "facilita el mantenimiento y el escalamiento del sistema: por ejemplo, reemplazar el parser "
        "de archivos CSV por una conexión real a base de datos no requeriría modificar ninguna línea "
        "de las ventanas del frontend."
    ))
    story.append(p(
        "La decisión de usar un <b>ExecutorService de un solo hilo</b> para el backend garantiza "
        "que las operaciones se ejecuten en orden y sin condiciones de carrera, mientras que el "
        "despachador configurado con <code>SwingUtilities::invokeLater</code> asegura que las "
        "actualizaciones de la interfaz ocurran siempre en el hilo correcto de Swing (EDT), "
        "cumpliendo el requisito de notificación asíncrona sin comprometer la estabilidad gráfica."
    ))

    story.append(h2("4.2 Cumplimiento de Objetivos"))
    story.append(p(
        "Se cumplieron con éxito la totalidad de los objetivos establecidos en el enunciado y "
        "evaluados en la rúbrica de corrección:"
    ))

    cumplimiento = [
        ["Criterio de la Rúbrica", "Estado", "Detalle de Implementación"],
        ["Diagrama de clases", "Cumplido", "Diagrama UML completo con herencia, realización, agregación y asociaciones justificadas."],
        ["Carga desde archivo", "Cumplido", "Validación exhaustiva (7 tipos de error) con jerarquía de excepciones checked."],
        ["Generación de rutina", "Cumplido", "Filtrado por tipo, nivel e inhabilitación temporal (S-1). Selección aleatoria con shuffle."],
        ["Navegación y revisión", "Cumplido", "Estado controlado por el backend. Botones adaptativos según posición (primero/último)."],
        ["Resumen de la rutina", "Cumplido", "VentanaResumen con estadísticas por tipo, nivel y tiempo total."],
        ["Requerimientos arquitectónicos", "Cumplido", "Paquetes backend/frontend, Observer asíncrono, excepciones, persistencia en memoria, LEAME."],
        ["Funcionalidades de la GUI", "Cumplido", "5 ventanas Swing, flujo completo desde carga hasta resumen, sin bloqueo del EDT."],
    ]
    tabla_cum = Table(cumplimiento, colWidths=[4.5*cm, 2.3*cm, 9.7*cm])
    tabla_cum.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,0), AZUL_OSCURO),
        ("TEXTCOLOR",     (0,0), (-1,0), BLANCO),
        ("FONTNAME",      (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTNAME",      (0,1), (-1,-1), "Helvetica"),
        ("FONTSIZE",      (0,0), (-1,-1), 9.5),
        ("BACKGROUND",    (1,1), (1,-1), colors.HexColor("#D1FAE5")),
        ("TEXTCOLOR",     (1,1), (1,-1), colors.HexColor("#065F46")),
        ("FONTNAME",      (1,1), (1,-1), "Helvetica-Bold"),
        ("ALIGNMENT",     (1,0), (1,-1), "CENTER"),
        ("ROWBACKGROUNDS",(0,1), (0,-1), [BLANCO, GRIS_CLARO]),
        ("ROWBACKGROUNDS",(2,1), (2,-1), [BLANCO, GRIS_CLARO]),
        ("BOX",           (0,0), (-1,-1), 1, AZUL_MEDIO),
        ("INNERGRID",     (0,0), (-1,-1), 0.5, colors.lightgrey),
        ("TOPPADDING",    (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("LEFTPADDING",   (0,0), (-1,-1), 6),
        ("RIGHTPADDING",  (0,0), (-1,-1), 6),
        ("VALIGN",        (0,0), (-1,-1), "TOP"),
    ]))
    story.append(tabla_cum)

    story.append(h2("4.3 Aprendizajes Obtenidos"))
    story.append(p(
        "El desarrollo de este sistema consolidó los siguientes aprendizajes fundamentales en "
        "el área de los Paradigmas de Programación:"
    ))
    story.append(li(
        "<b>Programación Orientada a Eventos:</b> comprensión profunda del hilo EDT de Swing y la "
        "importancia de despachar operaciones de I/O en hilos secundarios para mantener interfaces "
        "fluidas. El patrón de comunicación con <code>invokeLater</code> es un modelo aplicable "
        "a cualquier framework de UI moderno (JavaFX, Android, Qt)."
    ))
    story.append(li(
        "<b>Polimorfismo y Herencia:</b> aplicación práctica de clases abstractas y métodos "
        "polimórficos que permiten construir objetos concretos sin acoplar la capa de persistencia "
        "a los tipos específicos. La extensión de nuevos tipos de ejercicio sería trivial."
    ))
    story.append(li(
        "<b>Control de flujo por excepciones:</b> diseño de una taxonomía jerárquica de errores "
        "basada en la herencia que permite capturar fallos a bajo nivel y notificarlos al usuario "
        "con lenguaje comprensible, sin interrumpir la ejecución del programa."
    ))
    story.append(li(
        "<b>Patrón Observer:</b> implementación concreta del patrón en un contexto real de "
        "interfaz gráfica, entendiendo el rol del sujeto (<code>Publicador</code>) y los "
        "observadores (<code>Suscriptor</code>), y cómo el uso de un ejecutor inyectable "
        "permite desacoplar la entrega de notificaciones del framework gráfico."
    ))
    story.append(li(
        "<b>Principios de diseño SOLID:</b> aplicación práctica del Principio de Responsabilidad "
        "Única (SRP) en clases como <code>CargadorEjerciciosCSV</code>, y del Principio de "
        "Inversión de Dependencias (DIP) mediante la interfaz <code>Suscriptor</code>."
    ))

    return story


# ─────────────────────────────────────────────
# MAIN — Construir el PDF
# ─────────────────────────────────────────────
def main():
    doc = SimpleDocTemplate(
        OUT_PDF,
        pagesize=A4,
        leftMargin=2*cm,
        rightMargin=2*cm,
        topMargin=2.5*cm,
        bottomMargin=2.5*cm,
        title="Informe de Diseño - Tarea 2 PTEC102",
        author="Grupo PTEC102",
        subject="Sistema de Gestión de Rutinas de Entrenamiento Personalizadas",
    )

    story = construir_contenido()

    doc.build(
        story,
        onFirstPage=pie_de_pagina_portada,
        onLaterPages=pie_de_pagina,
    )
    print(f"PDF generado exitosamente: {OUT_PDF}")


if __name__ == "__main__":
    main()
