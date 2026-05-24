"""
Script para generar el informe académico Word de la Tarea 2 - Paradigmas de Programación
"""

from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

# Colores
AZUL_OSCURO  = RGBColor(0x1A, 0x37, 0x5E)   # encabezados principales
AZUL_MEDIO   = RGBColor(0x2E, 0x74, 0xB5)   # sub-encabezados
GRIS_TEXTO   = RGBColor(0x40, 0x40, 0x40)
BLANCO       = RGBColor(0xFF, 0xFF, 0xFF)
AZUL_TABLA   = RGBColor(0x2E, 0x74, 0xB5)
GRIS_TABLA   = RGBColor(0xF2, 0xF2, 0xF2)

OUTPUT_PATH = os.path.join(os.path.dirname(__file__), "Informe_Academico_Tarea2_Paradigmas.docx")

# ──────────────────────────────────────────────────────────────────────────────
# Helpers
# ──────────────────────────────────────────────────────────────────────────────

def set_cell_bg(cell, hex_color: str):
    """Establece color de fondo de una celda (hex sin #)."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)


def set_cell_borders(cell, border_color="BFBFBF"):
    """Establece bordes suaves en una celda."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    for side in ("top", "left", "bottom", "right"):
        b = OxmlElement(f"w:{side}")
        b.set(qn("w:val"), "single")
        b.set(qn("w:sz"), "4")
        b.set(qn("w:space"), "0")
        b.set(qn("w:color"), border_color)
        borders.append(b)
    tcPr.append(borders)


def add_heading(doc, text: str, level: int = 1, color: RGBColor = AZUL_OSCURO):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    run.font.color.rgb = color
    if level == 1:
        run.font.size = Pt(18)
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(6)
        # Línea inferior decorativa
        pPr = p._p.get_or_add_pPr()
        pBdr = OxmlElement("w:pBdr")
        bottom = OxmlElement("w:bottom")
        bottom.set(qn("w:val"), "single")
        bottom.set(qn("w:sz"), "8")
        bottom.set(qn("w:space"), "1")
        bottom.set(qn("w:color"), "2E74B5")
        pBdr.append(bottom)
        pPr.append(pBdr)
    elif level == 2:
        run.font.size = Pt(14)
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
    elif level == 3:
        run.font.size = Pt(12)
        run.font.color.rgb = AZUL_MEDIO
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(2)
    return p


def add_body(doc, text: str, bold_parts: list = None):
    """Agrega párrafo de cuerpo, con soporte para partes en negrita (lista de strings)."""
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    if bold_parts:
        remaining = text
        for bp in bold_parts:
            idx = remaining.find(bp)
            if idx >= 0:
                if idx > 0:
                    r = p.add_run(remaining[:idx])
                    r.font.size = Pt(11)
                    r.font.color.rgb = GRIS_TEXTO
                r = p.add_run(bp)
                r.bold = True
                r.font.size = Pt(11)
                r.font.color.rgb = GRIS_TEXTO
                remaining = remaining[idx + len(bp):]
        if remaining:
            r = p.add_run(remaining)
            r.font.size = Pt(11)
            r.font.color.rgb = GRIS_TEXTO
    else:
        run = p.add_run(text)
        run.font.size = Pt(11)
        run.font.color.rgb = GRIS_TEXTO
    return p


def add_bullet(doc, text: str, level: int = 0):
    p = doc.add_paragraph(style="List Bullet")
    run = p.add_run(text)
    run.font.size = Pt(11)
    run.font.color.rgb = GRIS_TEXTO
    p.paragraph_format.left_indent = Inches(0.25 * (level + 1))
    p.paragraph_format.space_after = Pt(3)
    return p


def add_code_block(doc, text: str):
    """Agrega bloque de código con fondo gris."""
    for line in text.strip().split("\n"):
        p = doc.add_paragraph()
        run = p.add_run(line if line.strip() else " ")
        run.font.name = "Courier New"
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(0x1F, 0x1F, 0x1F)
        pPr = p._p.get_or_add_pPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), "F0F0F0")
        pPr.append(shd)
        p.paragraph_format.left_indent = Inches(0.4)
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.space_before = Pt(1)


def add_separator(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "4")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "CCCCCC")
    pBdr.append(bottom)
    pPr.append(pBdr)


def add_info_box(doc, label: str, content: str, color_hex="EBF3FB"):
    """Agrega un cuadro de información con fondo de color."""
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.rows[0].cells[0]
    set_cell_bg(cell, color_hex)
    set_cell_borders(cell, "2E74B5")
    p = cell.paragraphs[0]
    r_label = p.add_run(f"{label}: ")
    r_label.bold = True
    r_label.font.size = Pt(10)
    r_label.font.color.rgb = AZUL_OSCURO
    r_content = p.add_run(content)
    r_content.font.size = Pt(10)
    r_content.font.color.rgb = GRIS_TEXTO
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.left_indent = Inches(0.1)
    doc.add_paragraph()


# ──────────────────────────────────────────────────────────────────────────────
# Documento principal
# ──────────────────────────────────────────────────────────────────────────────

def build_document():
    doc = Document()

    # Márgenes del documento
    for section in doc.sections:
        section.top_margin    = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin   = Cm(3.0)
        section.right_margin  = Cm(2.5)

    # ──────────────────────────── PORTADA ─────────────────────────────────────
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(40)
    r = p.add_run("UNIVERSIDAD")
    r.bold = True
    r.font.size = Pt(14)
    r.font.color.rgb = AZUL_OSCURO

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = p2.add_run("Facultad de Ingeniería")
    r2.font.size = Pt(12)
    r2.font.color.rgb = GRIS_TEXTO

    p3 = doc.add_paragraph()
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r3 = p3.add_run("Ingeniería Civil en Informática (u otra carrera)")
    r3.font.size = Pt(11)
    r3.font.color.rgb = GRIS_TEXTO

    doc.add_paragraph()
    doc.add_paragraph()

    titulo = doc.add_paragraph()
    titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    t_run = titulo.add_run("TAREA 2")
    t_run.bold = True
    t_run.font.size = Pt(28)
    t_run.font.color.rgb = AZUL_OSCURO

    subtitulo = doc.add_paragraph()
    subtitulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    s_run = subtitulo.add_run("Sistema de Gestión de Rutinas de Entrenamiento Personalizadas")
    s_run.bold = True
    s_run.font.size = Pt(16)
    s_run.font.color.rgb = AZUL_MEDIO

    asig = doc.add_paragraph()
    asig.alignment = WD_ALIGN_PARAGRAPH.CENTER
    a_run = asig.add_run("Paradigmas de Programación — PTEC102")
    a_run.font.size = Pt(13)
    a_run.font.color.rgb = GRIS_TEXTO

    doc.add_paragraph()
    doc.add_paragraph()

    # Tabla de datos de portada
    tbl = doc.add_table(rows=6, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.style = "Table Grid"
    width_label = Inches(2.0)
    width_value = Inches(4.0)
    filas = [
        ("Integrantes",    "[Nombre 1] — RUT: XXXXXXXX-X\n[Nombre 2] — RUT: XXXXXXXX-X\n[Nombre 3] — RUT: XXXXXXXX-X"),
        ("NRC del Curso",  "[NRC]"),
        ("Sección",        "[Sección]"),
        ("Docente",        "[Nombre del Docente]"),
        ("Ciudad",         "[Ciudad]"),
        ("Fecha",          "Mayo de 2026"),
    ]
    for i, (lbl, val) in enumerate(filas):
        row = tbl.rows[i]
        row.cells[0].width = width_label
        row.cells[1].width = width_value
        set_cell_bg(row.cells[0], "2E74B5")
        set_cell_bg(row.cells[1], "FFFFFF")
        p_lbl = row.cells[0].paragraphs[0]
        r_lbl = p_lbl.add_run(lbl)
        r_lbl.bold = True
        r_lbl.font.size = Pt(10)
        r_lbl.font.color.rgb = BLANCO
        p_val = row.cells[1].paragraphs[0]
        r_val = p_val.add_run(val)
        r_val.font.size = Pt(10)
        r_val.font.color.rgb = GRIS_TEXTO

    doc.add_page_break()

    # ─────────────────────────── ÍNDICE ───────────────────────────────────────
    add_heading(doc, "ÍNDICE DE CONTENIDOS", level=1)
    items_indice = [
        ("1.", "Introducción"),
        ("   1.1.", "Motivación del Problema"),
        ("   1.2.", "Objetivos del Trabajo"),
        ("   1.3.", "Estructura del Documento"),
        ("2.", "Descripción de la Solución"),
        ("   2.1.", "Arquitectura General del Sistema"),
        ("   2.2.", "Capa Backend — Lógica de Negocio"),
        ("   2.3.", "Capa Frontend — Interfaz Gráfica"),
        ("   2.4.", "Patrón Observer y Comunicación Asíncrona"),
        ("   2.5.", "Manejo de Excepciones"),
        ("3.", "Diagrama de Clases UML"),
        ("   3.1.", "Justificación de Relaciones"),
        ("4.", "Diagramas de Comportamiento"),
        ("   4.1.", "Diagrama de Secuencia — Carga de Ejercicios"),
        ("   4.2.", "Diagrama de Flujo — Algoritmo de Generación"),
        ("5.", "Validaciones del Sistema"),
        ("6.", "Especificación del Formato CSV"),
        ("7.", "Guía de Instalación y Ejecución"),
        ("8.", "Conclusiones"),
    ]
    for num, title in items_indice:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        r_num = p.add_run(num.ljust(8))
        r_num.font.name = "Courier New"
        r_num.font.size = Pt(11)
        r_num.font.color.rgb = AZUL_MEDIO
        r_title = p.add_run(title)
        r_title.font.size = Pt(11)
        r_title.font.color.rgb = GRIS_TEXTO

    doc.add_page_break()

    # ──────────────────────── 1. INTRODUCCIÓN ──────────────────────────────────
    add_heading(doc, "1. INTRODUCCIÓN", level=1)

    add_heading(doc, "1.1 Motivación del Problema", level=2, color=AZUL_MEDIO)
    add_body(doc,
        "En el ámbito del entrenamiento deportivo y el acondicionamiento físico, la personalización es "
        "una variable crítica para el éxito de los usuarios. Los instructores deben gestionar la selección "
        "de ejercicios según niveles de intensidad específicos y objetivos personales, cuidando de no repetir "
        "estímulos musculares o aeróbicos en semanas consecutivas para maximizar los progresos y reducir el "
        "riesgo de lesiones. La automatización de este proceso de planificación reduce la carga administrativa "
        "de los entrenadores y minimiza el error humano en las restricciones lógicas del diseño de rutinas."
    )

    add_heading(doc, "1.2 Objetivos del Trabajo", level=2, color=AZUL_MEDIO)
    add_body(doc, "El objetivo principal de este trabajo es diseñar e implementar un sistema de software modular con interfaz gráfica (GUI) utilizando la biblioteca Java Swing. Específicamente, el sistema debe:")
    add_bullet(doc, "Cargar y validar robustamente conjuntos de ejercicios desde archivos externos (CSV) mediante un esquema jerárquico de excepciones.")
    add_bullet(doc, "Generar inteligentemente rutinas personalizadas de entrenamiento basadas en parámetros del cliente (cantidad de ejercicios por tipo y nivel de intensidad), respetando la restricción de no repetición de ejercicios en semanas consecutivas.")
    add_bullet(doc, "Permitir la revisión secuencial e interactiva de cada ejercicio en la rutina generada.")
    add_bullet(doc, "Desplegar un resumen estadístico con totales y tiempos estimados.")
    add_bullet(doc, "Aplicar rigurosamente los principios de la Programación Orientada a Objetos (POO) y la Programación Orientada a Eventos (Patrón Observer).")

    add_heading(doc, "1.3 Estructura del Documento", level=2, color=AZUL_MEDIO)
    add_body(doc, "Este informe se organiza de la siguiente manera:")
    items_estructura = [
        ("Sección 2", "Descripción de la Solución — arquitectura, clases diseñadas y decisiones de diseño."),
        ("Sección 3", "Diagrama de Clases UML — relaciones estáticas del sistema."),
        ("Sección 4", "Diagramas de Comportamiento — flujos de secuencia y algoritmos."),
        ("Sección 5", "Validaciones del Sistema — tabla de errores y excepciones."),
        ("Sección 6", "Especificación del Formato CSV."),
        ("Sección 7", "Guía de Instalación y Ejecución."),
        ("Sección 8", "Conclusiones y Aprendizajes."),
    ]
    for sec, desc in items_estructura:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.3)
        p.paragraph_format.space_after = Pt(3)
        r1 = p.add_run(f"{sec}: ")
        r1.bold = True
        r1.font.size = Pt(11)
        r1.font.color.rgb = AZUL_MEDIO
        r2 = p.add_run(desc)
        r2.font.size = Pt(11)
        r2.font.color.rgb = GRIS_TEXTO

    doc.add_page_break()

    # ──────────────────── 2. DESCRIPCIÓN DE LA SOLUCIÓN ───────────────────────
    add_heading(doc, "2. DESCRIPCIÓN DE LA SOLUCIÓN", level=1)

    add_heading(doc, "2.1 Arquitectura General del Sistema", level=2, color=AZUL_MEDIO)
    add_body(doc,
        "El sistema implementa una arquitectura basada en la separación estricta de responsabilidades entre "
        "la lógica del negocio (backend) y la visualización interactiva (frontend), adhiriéndose al patrón "
        "arquitectónico Modelo-Vista-Controlador (MVC) adaptado para programación orientada a eventos. "
        "La comunicación entre ambas capas se realiza de forma asíncrona mediante el Patrón Observer, "
        "garantizando que la interfaz gráfica permanezca siempre responsiva."
    )

    # Tabla de capas
    add_heading(doc, "Resumen de Capas del Sistema", level=3)
    tbl2 = doc.add_table(rows=4, cols=3)
    tbl2.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl2.style = "Table Grid"
    headers2 = ["Capa", "Paquete Java", "Responsabilidad Principal"]
    for j, h in enumerate(headers2):
        cell = tbl2.rows[0].cells[j]
        set_cell_bg(cell, "2E74B5")
        r = cell.paragraphs[0].add_run(h)
        r.bold = True
        r.font.size = Pt(10)
        r.font.color.rgb = BLANCO
        cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    rows2 = [
        ("Modelo / Entidades", "backend.modelo", "Clases de dominio: Ejercicio, Rutina, DTOs y enumeraciones."),
        ("Lógica de Negocio",  "backend.servicio + persistencia", "GestorEntrenamiento (fachada), CargadorEjerciciosCSV, excepciones."),
        ("Presentación",       "frontend", "VentanaPrincipal, VentanaGeneracion, VentanaRevision, VentanaResumen."),
    ]
    for i, (capa, paquete, resp) in enumerate(rows2, start=1):
        row = tbl2.rows[i]
        bg = "F2F2F2" if i % 2 == 0 else "FFFFFF"
        for j, txt in enumerate([capa, paquete, resp]):
            cell = row.cells[j]
            set_cell_bg(cell, bg)
            r = cell.paragraphs[0].add_run(txt)
            r.font.size = Pt(10)
            r.font.color.rgb = GRIS_TEXTO
    doc.add_paragraph()

    # ─── 2.2 Backend
    add_heading(doc, "2.2 Capa Backend — Lógica de Negocio", level=2, color=AZUL_MEDIO)

    add_heading(doc, "GestorEntrenamiento (Fachada / Controlador)", level=3)
    add_body(doc,
        "Clase central del sistema. Concentra toda la lógica de negocio y mantiene en memoria el listado "
        "completo de ejercicios cargados, la rutina actualmente generada y el estado de navegación. "
        "Hereda de Publicador, adoptando el rol de sujeto observable en el patrón Observer. "
        "Delega todo trabajo pesado (I/O, cálculos) a un hilo secundario gestionado por ExecutorService, "
        "evitando el congelamiento de la interfaz gráfica."
    )
    metodos_gestor = [
        ("cargarEjercicios(File f)", "Encola la lectura y validación del archivo CSV en el hilo de fondo."),
        ("generarRutina(SolicitudRutina s)", "Aplica el algoritmo de filtrado, restricción y selección aleatoria."),
        ("iniciarRevision()", "Posiciona el índice de navegación en el primer ejercicio y notifica."),
        ("siguienteEjercicio()", "Avanza al siguiente ejercicio y actualiza el estado de navegación."),
        ("anteriorEjercicio()", "Retrocede al ejercicio anterior."),
        ("solicitarResumen()", "Calcula y notifica las estadísticas finales de la rutina."),
        ("apagar()", "Cierra el ExecutorService de forma ordenada al finalizar la aplicación."),
    ]
    tbl3 = doc.add_table(rows=len(metodos_gestor)+1, cols=2)
    tbl3.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl3.style = "Table Grid"
    set_cell_bg(tbl3.rows[0].cells[0], "2E74B5")
    set_cell_bg(tbl3.rows[0].cells[1], "2E74B5")
    for h, txt in [("Método", "Descripción")]:
        for j2, t2 in enumerate([h, txt]):
            r = tbl3.rows[0].cells[j2].paragraphs[0].add_run(t2)
            r.bold = True
            r.font.size = Pt(10)
            r.font.color.rgb = BLANCO
    for i, (m, d) in enumerate(metodos_gestor, start=1):
        bg = "F9F9F9" if i % 2 == 0 else "FFFFFF"
        set_cell_bg(tbl3.rows[i].cells[0], bg)
        set_cell_bg(tbl3.rows[i].cells[1], bg)
        rm = tbl3.rows[i].cells[0].paragraphs[0].add_run(m)
        rm.font.name = "Courier New"
        rm.font.size = Pt(9)
        rm.font.color.rgb = RGBColor(0x1F, 0x1F, 0x1F)
        rd = tbl3.rows[i].cells[1].paragraphs[0].add_run(d)
        rd.font.size = Pt(10)
        rd.font.color.rgb = GRIS_TEXTO
    doc.add_paragraph()

    add_heading(doc, "CargadorEjerciciosCSV (Persistencia / Parser)", level=3)
    add_body(doc,
        "Clase responsable de la lectura física del archivo CSV. Implementa un parser robusto que valida "
        "línea a línea el formato y los datos del archivo. Utiliza un HashSet auxiliar para garantizar la "
        "unicidad de los códigos. Aplica el Patrón Fábrica para instanciar la subclase concreta correcta "
        "(EjercicioCardiovascular o EjercicioFuerza) según el campo 'tipo' de cada registro."
    )

    add_heading(doc, "Modelo de Datos (backend.modelo)", level=3)
    clases_modelo = [
        ("Ejercicio", "Clase abstracta base. Define código, nombre, nivel, tiempo, descripción y semanaUltimoUso. Declara métodos abstractos getTipo() y getFocoPrincipal()."),
        ("EjercicioCardiovascular", "Subclase concreta. Implementa getTipo() → CARDIOVASCULAR y getFocoPrincipal() con descripción de foco aeróbico."),
        ("EjercicioFuerza", "Subclase concreta. Implementa getTipo() → FUERZA y getFocoPrincipal() con descripción de foco muscular."),
        ("Rutina", "Agrupa (composición) la lista inmutable de ejercicios seleccionados para un cliente en una semana específica."),
        ("SolicitudRutina", "DTO que encapsula los parámetros de entrada del formulario: cliente, semana, cantidad y nivel por tipo."),
        ("Estadisticas", "Clase inmutable de utilidad. Calcula totales, tiempo acumulado y distribución por tipo y nivel usando EnumMap."),
        ("EstadoNavegacion", "DTO que describe la posición actual en la revisión: ejercicio, índice, total, esPrimero, esUltimo."),
        ("NivelIntensidad", "Enumeración: BASICO, INTERMEDIO, AVANZADO, ALTO_RENDIMIENTO."),
        ("TipoEjercicio", "Enumeración: CARDIOVASCULAR, FUERZA."),
    ]
    for cls, desc in clases_modelo:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.3)
        p.paragraph_format.space_after = Pt(4)
        r1 = p.add_run(f"{cls}: ")
        r1.bold = True
        r1.font.size = Pt(11)
        r1.font.color.rgb = AZUL_MEDIO
        r2 = p.add_run(desc)
        r2.font.size = Pt(11)
        r2.font.color.rgb = GRIS_TEXTO

    # ─── 2.3 Frontend
    add_heading(doc, "2.3 Capa Frontend — Interfaz Gráfica", level=2, color=AZUL_MEDIO)
    add_body(doc,
        "Todas las ventanas implementan la interfaz Suscriptor para recibir notificaciones asíncronas "
        "desde el backend. Esto aplica el Principio de Inversión de Dependencias (DIP): el backend solo "
        "conoce la abstracción Suscriptor, sin depender de ninguna clase específica de Swing."
    )
    ventanas = [
        ("VentanaPrincipal (JFrame)",
         "Ventana inicial. Contiene el selector de archivo (JFileChooser), el área de estadísticas globales y el botón para iniciar la generación de rutinas. Responde a notificaciones EJERCICIOS_CARGADOS y ERROR_CARGA."),
        ("VentanaGeneracion (JDialog Modal)",
         "Formulario interactivo que captura: nombre del cliente, semana actual, cantidad y nivel de ejercicios cardiovasculares y de fuerza. Responde a RUTINA_GENERADA y ERROR_GENERACION."),
        ("VentanaRevision (JDialog Modal)",
         "Muestra un ejercicio a la vez con sus atributos completos. Controla el estado de los botones 'Volver' (deshabilitado en índice 0) y 'Siguiente' (cambia a 'Resumen de la rutina' en el último elemento). Responde a ESTADO_NAVEGACION y RESUMEN_RUTINA."),
        ("VentanaResumen (JDialog Modal)",
         "Presenta la tabla final de estadísticas: distribución por tipo, por nivel, total de ejercicios y tiempo acumulado."),
    ]
    for nombre, desc in ventanas:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.3)
        p.paragraph_format.space_after = Pt(5)
        r1 = p.add_run(f"{nombre}  ")
        r1.bold = True
        r1.font.size = Pt(11)
        r1.font.color.rgb = AZUL_OSCURO
        r2 = p.add_run(desc)
        r2.font.size = Pt(11)
        r2.font.color.rgb = GRIS_TEXTO

    # ─── 2.4 Patrón Observer
    add_heading(doc, "2.4 Patrón Observer y Comunicación Asíncrona", level=2, color=AZUL_MEDIO)
    add_body(doc,
        "La comunicación entre el backend y el frontend se realiza mediante el Patrón Observer (Notificación-Suscripción), "
        "complementado con la gestión del Event Dispatch Thread (EDT) de Swing para garantizar la seguridad ante concurrencia."
    )

    componentes_observer = [
        ("Publicador (clase abstracta)", "Base del sujeto observable. Mantiene una CopyOnWriteArrayList de suscriptores (thread-safe). Usa un Executor configurable (SwingUtilities::invokeLater) para despachar notificaciones en el EDT."),
        ("Suscriptor (interfaz)", "Contrato que implementan todas las ventanas. Declara recibirNotificacion(Notificacion n)."),
        ("Notificacion (record/clase)", "Mensaje inmutable que transporta: tipo (TipoNotificacion), datos (Object) y mensaje de texto (String)."),
        ("TipoNotificacion (enum)", "Define los 6 eventos posibles: EJERCICIOS_CARGADOS, ERROR_CARGA, RUTINA_GENERADA, ERROR_GENERACION, ESTADO_NAVEGACION, RESUMEN_RUTINA."),
    ]
    for comp, desc in componentes_observer:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.3)
        p.paragraph_format.space_after = Pt(4)
        r1 = p.add_run(f"• {comp}: ")
        r1.bold = True
        r1.font.size = Pt(11)
        r1.font.color.rgb = AZUL_MEDIO
        r2 = p.add_run(desc)
        r2.font.size = Pt(11)
        r2.font.color.rgb = GRIS_TEXTO

    add_body(doc,
        "El flujo de concurrencia funciona así: el GestorEntrenamiento encola la tarea en el ExecutorService "
        "y retorna inmediatamente al EDT (sin bloquear la GUI). Cuando el hilo de fondo termina, invoca "
        "notificar(), y el despachador fuerza la ejecución del callback de la vista dentro del EDT, "
        "garantizando la consistencia gráfica de Swing."
    )

    # ─── 2.5 Manejo de Excepciones
    add_heading(doc, "2.5 Manejo de Excepciones", level=2, color=AZUL_MEDIO)
    add_body(doc,
        "Se diseñó una jerarquía de excepciones comprobadas (checked exceptions) que permite al sistema "
        "diagnosticar con precisión el origen de cada fallo y comunicarlo al usuario con lenguaje comprensible."
    )
    add_code_block(doc,
        "Exception\n"
        "├── CargaException\n"
        "│   ├── ArchivoNoEncontradoException   (archivo faltante o sin permisos)\n"
        "│   ├── DatosIncompletosException       (campos vacíos o columnas faltantes)\n"
        "│   └── FormatoInvalidoException        (tipos/niveles inválidos, números negativos, duplicados)\n"
        "└── GeneracionRutinaException           (parámetros inválidos o ejercicios insuficientes)"
    )
    doc.add_paragraph()

    doc.add_page_break()

    # ──────────────────── 3. DIAGRAMA UML ─────────────────────────────────────
    add_heading(doc, "3. DIAGRAMA DE CLASES UML", level=1)
    add_body(doc,
        "El diagrama de clases a continuación (disponible en el archivo Diagrama/diagrama_uml.png del repositorio) "
        "modela la arquitectura implementada, con separación por paquetes y todas las relaciones estructurales."
    )
    add_info_box(doc, "Nota",
        "El diagrama UML completo se encuentra en: Diagrama/diagrama_uml.png\n"
        "La versión vectorial de la arquitectura backend está en: Diagrama/diagrama_backend.svg",
        color_hex="EBF3FB"
    )

    add_heading(doc, "3.1 Justificación de las Relaciones del Diagrama", level=2, color=AZUL_MEDIO)

    justificaciones = [
        (
            "Herencia: Ejercicio → EjercicioCardiovascular / EjercicioFuerza",
            "Relación semántica 'es-un' (is-a). La clase Ejercicio se define como abstracta porque un ejercicio "
            "genérico sin categoría física real no tiene sentido en el dominio del problema. Las subclases aportan "
            "comportamiento polimórfico concreto (getTipo(), getFocoPrincipal()) y permiten que el CargadorCSV "
            "aplique el Patrón Fábrica para instanciar el tipo correcto sin lógica condicional en el gestor."
        ),
        (
            "Herencia: Jerarquía de Excepciones",
            "CargaException agrupa genéricamente cualquier fallo en la persistencia. Sus subclases especializadas "
            "permiten capturar errores a distintos niveles de granularidad, entregando retroalimentación precisa "
            "al usuario. Esta jerarquía respeta el Principio de Responsabilidad Única."
        ),
        (
            "Realización: Suscriptor ← Ventanas",
            "Aplica el Principio de Inversión de Dependencias (DIP). El backend no conoce ninguna clase "
            "específica de Swing; solo trabaja con la abstracción Suscriptor. Esto permite reemplazar el "
            "frontend (por ejemplo, por una versión de consola) sin modificar ninguna línea del backend."
        ),
        (
            "Agregación: GestorEntrenamiento / Rutina → Ejercicio",
            "Los objetos Ejercicio tienen vida independiente. Si se destruye una Rutina o se recarga "
            "el GestorEntrenamiento, los ejercicios del catálogo persisten en memoria y pueden ser "
            "reutilizados en nuevas rutinas sin necesidad de releer el archivo CSV."
        ),
        (
            "Asociación: GestorEntrenamiento → CargadorEjerciciosCSV",
            "El gestor delega la responsabilidad exclusiva del parsing al cargador, respetando el "
            "Principio de Responsabilidad Única (SRP). El gestor no sabe nada sobre el formato CSV."
        ),
    ]
    for titulo_j, desc_j in justificaciones:
        add_heading(doc, titulo_j, level=3)
        add_body(doc, desc_j)

    doc.add_page_break()

    # ──────────────────── 4. DIAGRAMAS DE COMPORTAMIENTO ──────────────────────
    add_heading(doc, "4. DIAGRAMAS DE COMPORTAMIENTO", level=1)

    add_heading(doc, "4.1 Diagrama de Secuencia — Carga de Ejercicios (Flujo Asíncrono)", level=2, color=AZUL_MEDIO)
    add_body(doc,
        "El siguiente diagrama describe cómo se coordina el frontend y el backend mediante el patrón Observer "
        "y la ejecución en un hilo de fondo al cargar un archivo de ejercicios. Los números indican el orden cronológico de mensajes."
    )
    seq_steps = [
        ("1", "Usuario",            "VentanaPrincipal", "Presiona el botón 'Cargar ejercicios desde archivo...'"),
        ("2", "VentanaPrincipal",   "VentanaPrincipal", "Abre JFileChooser y obtiene el objeto File seleccionado"),
        ("3", "VentanaPrincipal",   "GestorEntrenamiento", "Invoca cargarEjercicios(File)"),
        ("4", "GestorEntrenamiento","ExecutorService",  "Encola la tarea en el hilo de fondo y retorna inmediatamente"),
        ("5", "Hilo de Fondo",      "CargadorEjerciciosCSV", "Invoca cargar(File) — lee y valida línea a línea"),
        ("6", "CargadorEjerciciosCSV","Hilo de Fondo", "Retorna List<Ejercicio> (Fábrica polimórfica)"),
        ("7", "Hilo de Fondo",      "Estadisticas",     "Calcula Estadisticas.calcular(List)"),
        ("8", "Hilo de Fondo",      "Publicador",       "Notifica EJERCICIOS_CARGADOS con estadísticas"),
        ("9", "Publicador",         "VentanaPrincipal", "Despacha recibirNotificacion() en el EDT (invokeLater)"),
        ("10","VentanaPrincipal",   "VentanaPrincipal", "Actualiza área de texto y habilita botón 'Generar rutina'"),
        ("11","VentanaPrincipal",   "Usuario",          "Muestra mensaje de carga exitosa en pantalla"),
    ]
    tbl_seq = doc.add_table(rows=len(seq_steps)+1, cols=4)
    tbl_seq.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_seq.style = "Table Grid"
    seq_headers = ["#", "Origen", "Destino", "Mensaje / Acción"]
    for j, h in enumerate(seq_headers):
        cell = tbl_seq.rows[0].cells[j]
        set_cell_bg(cell, "1A375E")
        r = cell.paragraphs[0].add_run(h)
        r.bold = True
        r.font.size = Pt(10)
        r.font.color.rgb = BLANCO
    for i, (num, orig, dest, msg) in enumerate(seq_steps, start=1):
        bg = "F0F4FA" if i % 2 == 0 else "FFFFFF"
        for j, txt in enumerate([num, orig, dest, msg]):
            cell = tbl_seq.rows[i].cells[j]
            set_cell_bg(cell, bg)
            r = cell.paragraphs[0].add_run(txt)
            r.font.size = Pt(10)
            r.font.color.rgb = GRIS_TEXTO
            if j == 0:
                r.bold = True
                r.font.color.rgb = AZUL_MEDIO
    doc.add_paragraph()

    add_heading(doc, "Manejo de Errores en la Carga", level=3)
    add_body(doc,
        "Si el CargadorEjerciciosCSV detecta un error (archivo inexistente, datos incompletos, formato inválido), "
        "lanza la excepción correspondiente. El hilo de fondo la captura y, en lugar de notificar "
        "EJERCICIOS_CARGADOS, notifica ERROR_CARGA con el mensaje descriptivo del problema. La VentanaPrincipal "
        "muestra entonces un cuadro de diálogo JOptionPane con el detalle del error (incluyendo número de línea "
        "cuando aplica), sin cerrar la aplicación."
    )

    add_heading(doc, "4.2 Diagrama de Flujo — Algoritmo de Generación de Rutinas", level=2, color=AZUL_MEDIO)
    add_body(doc,
        "El siguiente diagrama describe el flujo de decisiones del método construirRutina() dentro del GestorEntrenamiento, "
        "mostrando cada validación y el proceso de selección aleatoria con restricción de no repetición."
    )
    flujo_steps = [
        ("Inicio", "Se recibe un objeto SolicitudRutina con todos los parámetros del formulario."),
        ("Validación 1", "¿Hay ejercicios cargados en memoria? Si NO → lanzar GeneracionRutinaException('Sin ejercicios cargados')."),
        ("Validación 2", "¿La cantidad total solicitada > 0? Si NO → lanzar GeneracionRutinaException('Cantidad cero solicitada')."),
        ("Validación 3", "¿La semana solicitada >= 1? Si NO → lanzar GeneracionRutinaException('Semana inválida')."),
        ("Filtrado Cardio", "Filtrar ejercicios tipo CARDIOVASCULAR con nivel == nivelCardio Y semanaUltimoUso ≠ (semanaActual − 1)."),
        ("Filtrado Fuerza", "Filtrar ejercicios tipo FUERZA con nivel == nivelFuerza Y semanaUltimoUso ≠ (semanaActual − 1)."),
        ("Verificación Cardio", "¿disponiblesCardio.size() >= cantidadCardio? Si NO → lanzar GeneracionRutinaException('Insuficientes cardiovasculares disponibles')."),
        ("Verificación Fuerza", "¿disponiblesFuerza.size() >= cantidadFuerza? Si NO → lanzar GeneracionRutinaException('Insuficientes ejercicios de fuerza disponibles')."),
        ("Aleatorización", "Aplicar Collections.shuffle() a ambas listas de disponibles para garantizar variabilidad."),
        ("Selección", "Tomar los primeros cantidadCardio elementos de disponiblesCardio y los primeros cantidadFuerza de disponiblesFuerza."),
        ("Actualización", "Para cada ejercicio seleccionado: setSemanaUltimoUso(semanaActual) — quedan bloqueados para semana S+1."),
        ("Fin", "Instanciar objeto Rutina con la lista combinada y retornar. Notificar RUTINA_GENERADA."),
    ]
    for paso, desc in flujo_steps:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.2)
        p.paragraph_format.space_after = Pt(4)
        bg_color = "FCE8E6" if "lanzar" in desc or "NO" in desc else ("EBF3FB" if "Validación" in paso else "FFFFFF")
        r1 = p.add_run(f"[{paso}]  ")
        r1.bold = True
        r1.font.size = Pt(10)
        r1.font.color.rgb = AZUL_OSCURO if "Fin" in paso or "Inicio" in paso else (
            RGBColor(0xC5, 0x22, 0x1F) if "Verificación" in paso or "Validación" in paso else AZUL_MEDIO)
        r2 = p.add_run(desc)
        r2.font.size = Pt(10.5)
        r2.font.color.rgb = GRIS_TEXTO

    doc.add_page_break()

    # ─────────────────────── 5. VALIDACIONES ──────────────────────────────────
    add_heading(doc, "5. VALIDACIONES DEL SISTEMA", level=1)
    add_body(doc,
        "La clase CargadorEjerciciosCSV implementa un motor de validación exhaustivo que garantiza "
        "la integridad de los datos antes de cargarlos en memoria. La siguiente tabla resume todas "
        "las situaciones de error gestionadas:"
    )
    doc.add_paragraph()

    validaciones = [
        ("Archivo inexistente o sin permisos",
         "ArchivoNoEncontradoException",
         "Captura FileNotFoundException al abrir el flujo de lectura.",
         "Diálogo de error: 'El archivo no fue encontrado o no tiene permisos de lectura.'"),
        ("Fila con menos de 7 columnas o campos en blanco",
         "DatosIncompletosException",
         "tokens.length != 7 o campos clave solo con espacios.",
         "Diálogo con número de línea: 'Línea [N]: Datos incompletos en el registro.'"),
        ("Tipo de ejercicio inválido (no CARDIOVASCULAR ni FUERZA)",
         "FormatoInvalidoException",
         "TipoEjercicio.desde() lanza excepción al no encontrar coincidencia.",
         "Diálogo indicando el tipo desconocido encontrado."),
        ("Nivel de intensidad inválido",
         "FormatoInvalidoException",
         "NivelIntensidad.desde() no reconoce la cadena (insensible a tildes/mayúsculas).",
         "Diálogo alertando el nivel no oficial."),
        ("tiempoMin no es entero positivo (< 1) o semanaUltimoUso < 0",
         "FormatoInvalidoException",
         "Integer.parseInt() falla o valor fuera de rango.",
         "Diálogo alertando campos numéricos inválidos en la línea."),
        ("Código de ejercicio duplicado",
         "FormatoInvalidoException",
         "HashSet ya contiene el código procesado.",
         "Diálogo: 'Línea [N]: Código [C] ya fue registrado previamente.'"),
        ("Archivo vacío (sin ejercicios válidos después del encabezado)",
         "FormatoInvalidoException",
         "Lista resultante vacía al terminar el parsing.",
         "Diálogo indicando que el archivo no contiene ejercicios válidos."),
    ]
    tbl_val = doc.add_table(rows=len(validaciones)+1, cols=4)
    tbl_val.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_val.style = "Table Grid"
    val_headers = ["Situación de Error", "Excepción Lanzada", "Criterio de Validación", "Respuesta en GUI"]
    for j, h in enumerate(val_headers):
        cell = tbl_val.rows[0].cells[j]
        set_cell_bg(cell, "1A375E")
        r = cell.paragraphs[0].add_run(h)
        r.bold = True
        r.font.size = Pt(9)
        r.font.color.rgb = BLANCO
    for i, (sit, exc, crit, gui) in enumerate(validaciones, start=1):
        bg = "FFF8F0" if i % 2 == 0 else "FFFFFF"
        for j, txt in enumerate([sit, exc, crit, gui]):
            cell = tbl_val.rows[i].cells[j]
            set_cell_bg(cell, bg)
            r = cell.paragraphs[0].add_run(txt)
            r.font.size = Pt(9)
            r.font.color.rgb = GRIS_TEXTO
            if j == 1:
                r.font.name = "Courier New"
                r.font.color.rgb = RGBColor(0xC5, 0x22, 0x1F)

    doc.add_page_break()

    # ──────────────── 6. FORMATO CSV ──────────────────────────────────────────
    add_heading(doc, "6. ESPECIFICACIÓN DEL FORMATO CSV", level=1)
    add_body(doc,
        "El sistema acepta archivos con extensión .csv o .txt en codificación UTF-8. "
        "Cada línea representa un ejercicio con exactamente 7 campos separados por coma. "
        "La primera línea puede contener encabezados (se detecta automáticamente por la palabra 'codigo'). "
        "Las líneas en blanco se ignoran."
    )

    add_heading(doc, "Estructura de Columnas", level=2, color=AZUL_MEDIO)
    add_code_block(doc, "codigo,nombre,tipo,nivel,tiempoMin,semanaUltimoUso,descripcion")
    doc.add_paragraph()

    cols_csv = [
        ("1", "codigo",           "Código identificador único (ej. C01, F01). Sin mayúsculas forzadas."),
        ("2", "nombre",           "Nombre descriptivo del ejercicio."),
        ("3", "tipo",             "CARDIOVASCULAR o FUERZA (insensible a mayúsculas)."),
        ("4", "nivel",            "BASICO | INTERMEDIO | AVANZADO | ALTO_RENDIMIENTO (o con tildes/espacios)."),
        ("5", "tiempoMin",        "Tiempo estimado en minutos. Entero positivo >= 1."),
        ("6", "semanaUltimoUso",  "Semana en que fue usado por última vez. Entero >= 0. Valor 0 = nunca usado."),
        ("7", "descripcion",      "Instrucciones de ejecución. Va al final para admitir comas internas."),
    ]
    tbl_csv = doc.add_table(rows=len(cols_csv)+1, cols=3)
    tbl_csv.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_csv.style = "Table Grid"
    for j, h in enumerate(["#", "Campo", "Descripción y Restricciones"]):
        cell = tbl_csv.rows[0].cells[j]
        set_cell_bg(cell, "2E74B5")
        r = cell.paragraphs[0].add_run(h)
        r.bold = True
        r.font.size = Pt(10)
        r.font.color.rgb = BLANCO
    for i, (num, campo, desc) in enumerate(cols_csv, start=1):
        bg = "F0F8FF" if i % 2 == 0 else "FFFFFF"
        for j, txt in enumerate([num, campo, desc]):
            cell = tbl_csv.rows[i].cells[j]
            set_cell_bg(cell, bg)
            r = cell.paragraphs[0].add_run(txt)
            r.font.size = Pt(10)
            r.font.color.rgb = GRIS_TEXTO
            if j == 1:
                r.font.name = "Courier New"
                r.bold = True

    add_heading(doc, "Ejemplo de Línea CSV", level=2, color=AZUL_MEDIO)
    add_code_block(doc, "C01,Caminata en cinta,CARDIOVASCULAR,BASICO,20,0,Caminar a ritmo moderado en la cinta, manteniendo postura erguida y respiración constante.")
    doc.add_paragraph()

    add_heading(doc, "Catálogo de Ejercicios Incluido (datos/ejercicios.csv)", level=2, color=AZUL_MEDIO)
    add_body(doc, "El proyecto incluye un archivo de muestra con 24 ejercicios distribuidos de forma equilibrada:")
    ejercicios_tabla = [
        ("Cardiovasculares", "BASICO",            "3", "Caminata en cinta, Bicicleta suave, Elíptica nivel 1"),
        ("Cardiovasculares", "INTERMEDIO",        "2", "Trote exterior, Remo ergómetro"),
        ("Cardiovasculares", "AVANZADO",          "3", "Intervalos en cinta, Carrera en pendiente, Burpees"),
        ("Cardiovasculares", "ALTO_RENDIMIENTO",  "4", "HIIT 20-10, Circuito metabólico, Battle Ropes, Carrera 400m"),
        ("Fuerza",           "BASICO",            "3", "Sentadilla con peso corporal, Flexiones asistidas, Plancha"),
        ("Fuerza",           "INTERMEDIO",        "3", "Prensa de piernas, Press de banca, Remo con barra"),
        ("Fuerza",           "AVANZADO",          "3", "Peso muerto, Dominadas, Sentadilla con barra"),
        ("Fuerza",           "ALTO_RENDIMIENTO",  "3", "Cargada olímpica, Sentadilla overhead, Arranque olímpico"),
    ]
    tbl_ej = doc.add_table(rows=len(ejercicios_tabla)+1, cols=4)
    tbl_ej.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_ej.style = "Table Grid"
    for j, h in enumerate(["Tipo", "Nivel", "Cantidad", "Ejercicios"]):
        cell = tbl_ej.rows[0].cells[j]
        set_cell_bg(cell, "137333")
        r = cell.paragraphs[0].add_run(h)
        r.bold = True
        r.font.size = Pt(10)
        r.font.color.rgb = BLANCO
    for i, (tipo, nivel, cant, ejs) in enumerate(ejercicios_tabla, start=1):
        bg = "F0FFF4" if i % 2 == 0 else "FFFFFF"
        for j, txt in enumerate([tipo, nivel, cant, ejs]):
            cell = tbl_ej.rows[i].cells[j]
            set_cell_bg(cell, bg)
            r = cell.paragraphs[0].add_run(txt)
            r.font.size = Pt(9.5)
            r.font.color.rgb = GRIS_TEXTO
            if j == 0:
                r.bold = True
    doc.add_paragraph()

    doc.add_page_break()

    # ─────────────── 7. GUÍA DE INSTALACIÓN Y EJECUCIÓN ───────────────────────
    add_heading(doc, "7. GUÍA DE INSTALACIÓN Y EJECUCIÓN", level=1)

    add_heading(doc, "Requisitos del Sistema", level=2, color=AZUL_MEDIO)
    add_bullet(doc, "Java Development Kit (JDK): Versión 17 o superior.")
    add_bullet(doc, "Sistema Operativo: Multiplataforma — Windows, macOS o Linux.")
    add_bullet(doc, "No se requieren dependencias externas ni frameworks adicionales.")

    add_heading(doc, "Compilación desde Consola", level=2, color=AZUL_MEDIO)
    add_body(doc, "Abrir una terminal en la carpeta raíz del proyecto (RutinasEntrenamiento/) y ejecutar:")
    pasos_compilacion = [
        ("Paso 1", "Crear el directorio de salida (si no existe):", "mkdir out"),
        ("Paso 2", "Compilar el código fuente (todas las dependencias se resuelven automáticamente):", "javac -d out -sourcepath src src/app/Main.java"),
        ("Paso 3", "Ejecutar la aplicación:", "java -cp out app.Main"),
    ]
    for paso, desc, cmd in pasos_compilacion:
        add_heading(doc, paso, level=3)
        add_body(doc, desc)
        add_code_block(doc, cmd)
        doc.add_paragraph()

    add_heading(doc, "Uso de la Aplicación", level=2, color=AZUL_MEDIO)
    pasos_uso = [
        "Al iniciar, se muestra la VentanaPrincipal con el botón 'Cargar ejercicios desde archivo...'.",
        "Seleccionar el archivo ejercicios.csv (ubicado en la carpeta datos/ del proyecto) mediante el explorador de archivos.",
        "El sistema validará el archivo y, si es correcto, mostrará las estadísticas globales (totales por tipo y nivel).",
        "Hacer clic en 'Generar rutina de entrenamiento' para abrir el formulario de parámetros.",
        "Completar: nombre del cliente, semana, cantidad y nivel de ejercicios cardiovasculares y de fuerza.",
        "Hacer clic en 'Generar rutina'. Si hay ejercicios disponibles, se abrirá la ventana de revisión.",
        "Navegar por los ejercicios con los botones 'Volver' y 'Siguiente'.",
        "Al llegar al último ejercicio, el botón cambia a 'Resumen de la rutina'. Al pulsarlo se muestra la tabla final.",
    ]
    for i, paso in enumerate(pasos_uso, start=1):
        add_bullet(doc, f"{i}. {paso}")

    doc.add_page_break()

    # ─────────────────────── 8. CONCLUSIONES ──────────────────────────────────
    add_heading(doc, "8. CONCLUSIONES", level=1)

    add_heading(doc, "Reflexión sobre el Trabajo Realizado", level=2, color=AZUL_MEDIO)
    add_body(doc,
        "La resolución de esta tarea permitió experimentar de forma práctica con las complejidades del diseño "
        "de sistemas interactivos multitarea. Mantener la lógica separada del entorno gráfico obliga a establecer "
        "protocolos de comunicación bien definidos —el patrón Observer en este caso—. La modularidad obtenida no "
        "solo hace que el código sea testeable de forma independiente (backend sin interfaz), sino que facilita la "
        "mantención y el escalamiento del sistema. Por ejemplo, reemplazar el parser CSV por una conexión a base "
        "de datos real no requeriría modificar ninguna línea de las ventanas del frontend."
    )

    add_heading(doc, "Cumplimiento de Objetivos", level=2, color=AZUL_MEDIO)
    objetivos_cumplidos = [
        ("Carga de archivos CSV",
         "Implementada con validaciones exhaustivas ante archivos corruptos, inexistentes, con "
         "identificadores duplicados o campos malformados."),
        ("Algoritmo de generación de rutinas",
         "Respeta estrictamente los filtros de tipo, nivel e inhabilitación temporal de ejercicios "
         "consecutivos (semana S−1)."),
        ("Interfaz gráfica Swing",
         "Cumple la lógica secuencial requerida con comportamientos reactivos acordes al estado "
         "de navegación y estados de botones."),
        ("Concurrencia — Event Dispatch Thread",
         "Garantizada la separación de hilos para mantener la responsividad de la GUI en todo momento."),
        ("Patrón Observer",
         "Comunicación asíncrona y desacoplada entre backend y frontend, con despacho seguro en el EDT."),
        ("Jerarquía de excepciones",
         "Taxonomía de excepciones comprobadas que permite diagnóstico preciso y retroalimentación "
         "comprensible al usuario."),
    ]
    tbl_obj = doc.add_table(rows=len(objetivos_cumplidos)+1, cols=2)
    tbl_obj.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_obj.style = "Table Grid"
    for j, h in enumerate(["Objetivo", "Estado y Descripción"]):
        cell = tbl_obj.rows[0].cells[j]
        set_cell_bg(cell, "137333")
        r = cell.paragraphs[0].add_run(h)
        r.bold = True
        r.font.size = Pt(10)
        r.font.color.rgb = BLANCO
    for i, (obj, desc) in enumerate(objetivos_cumplidos, start=1):
        bg = "F0FFF4" if i % 2 == 0 else "FFFFFF"
        set_cell_bg(tbl_obj.rows[i].cells[0], bg)
        set_cell_bg(tbl_obj.rows[i].cells[1], bg)
        r1 = tbl_obj.rows[i].cells[0].paragraphs[0].add_run("✓  " + obj)
        r1.bold = True
        r1.font.size = Pt(10)
        r1.font.color.rgb = RGBColor(0x13, 0x73, 0x33)
        r2 = tbl_obj.rows[i].cells[1].paragraphs[0].add_run(desc)
        r2.font.size = Pt(10)
        r2.font.color.rgb = GRIS_TEXTO
    doc.add_paragraph()

    add_heading(doc, "Aprendizajes Obtenidos", level=2, color=AZUL_MEDIO)
    aprendizajes = [
        ("Programación Orientada a Eventos",
         "Comprensión profunda del hilo EDT de Swing y la importancia crítica de despachar "
         "las operaciones de I/O en hilos de fondo para mantener interfaces fluidas y responsivas."),
        ("Polimorfismo y Abstracción",
         "Aplicación práctica de la herencia y métodos abstractos para construir objetos específicos "
         "sin acoplar la capa de persistencia a los tipos concretos del dominio."),
        ("Control de flujo por excepciones",
         "Diseño de una taxonomía de errores basada en una jerarquía orientada a objetos que permite "
         "capturar fallos a bajo nivel y notificarlos al usuario con lenguaje comprensible."),
        ("Patrón Observer",
         "Comprensión de cómo este patrón resuelve el problema de la comunicación reactiva entre "
         "componentes desacoplados, aplicable a cualquier sistema con interfaz gráfica o eventos."),
        ("Inmutabilidad y Thread-Safety",
         "Uso de listas inmutables, CopyOnWriteArrayList y DTOs sin setters para garantizar la "
         "consistencia de datos en entornos concurrentes."),
    ]
    for ap, desc in aprendizajes:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.3)
        p.paragraph_format.space_after = Pt(6)
        r1 = p.add_run(f"• {ap}: ")
        r1.bold = True
        r1.font.size = Pt(11)
        r1.font.color.rgb = AZUL_MEDIO
        r2 = p.add_run(desc)
        r2.font.size = Pt(11)
        r2.font.color.rgb = GRIS_TEXTO

    # ──────────────────────────── GUARDAR ─────────────────────────────────────
    doc.save(OUTPUT_PATH)
    print(f"Documento generado: {OUTPUT_PATH}")


if __name__ == "__main__":
    build_document()
