# SPDX-License-Identifier: BSD-3-Clause
"""English and Spanish texts of the AS3K windows and tools.

English is the default. Spanish is used when the locale starts with "es".
Set AS3K_LANG=en or AS3K_LANG=es to force a language.
"""
import os


def _detect():
    for name in ("AS3K_LANG", "LC_ALL", "LC_MESSAGES", "LANG"):
        value = os.environ.get(name, "")
        if value:
            return "es" if value.lower().startswith("es") else "en"
    return "en"


LANG = _detect()

ES = {
    "Could not send to the emulator: {error}": "No se pudo enviar al emulador: {error}",
    "IR: transmission complete — {mode} — {n} bytes":
        "IR: transmisión completa — {mode} — {n} bytes",
    "IR: ready": "IR: listo",
    "Screenshot saved: {path}": "Captura guardada: {path}",
    "Video saved: {path}": "Video guardado: {path}",
    "Original print data kept in {path}": "Datos originales de impresión conservados en {path}",
    "PDF saved: {path}": "PDF guardado: {path}",
    "Send saved: {path}": "Send guardado: {path}",
    "Printer connected; session restarted.": "Impresora conectada; sesión reiniciada.",
    "Emulator closed; exit code {code}": "Emulador cerrado; código de salida {code}",
    "CUPS: job sent": "CUPS: trabajo enviado",
    "ROM: {rom}\nDocuments and settings: {state}\nPrograms: {programs}":
        "ROM: {rom}\nDocumentos y ajustes: {state}\nProgramas: {programs}",
    "F1–F8: files; F9: Print; F10: Spell; F11: Find; F12: Send.\nCommand+Esc: applet menu of the AlphaSmart.":
        "F1–F8: archivos; F9: Print; F10: Spell; F11: Find; F12: Send.\nCommand+Esc: menú de applets de la AlphaSmart.",
    "An emulator of the AlphaSmart 3000, built on MAME with a GTK window and menus.":
        "Un emulador de la AlphaSmart 3000, basado en MAME, con ventana GTK y menús.",
    "Folder: {n} files, {bad} rejected.": "Carpeta: {n} archivos, {bad} rechazados.",
    "Test finished; exit code {code}; temporary files removed: {cleaned}.\nReport: {report}":
        "Prueba finalizada; código de salida {code}; temporales eliminados: {cleaned}.\nInforme: {report}",
    "declared size {size} does not match the file ({actual}), or is odd":
        "el tamaño declarado {size} no coincide con el archivo ({actual}), o es impar",
    "damaged applet list at {pos:#x}": "lista de applets dañada en {pos:#x}",
    "Duplicate APPLET_ID: 0x{id:04X} ({name})": "APPLET_ID duplicado: 0x{id:04X} ({name})",
    "Does not fit in Flash: {n} bytes": "No cabe en Flash: {n} bytes",
    "Does not fit in RAM: {ram} + {buffers} bytes of file buffers":
        "No cabe en la RAM: {ram} + {buffers} bytes de búferes de archivo",
    "The output or its manifest already exists: {path}":
        "Ya existe la salida o su manifiesto: {path}",
    "The applet changed: {name}": "La applet cambió: {name}",
    "The applet changed since the project was saved: {name}":
        "La applet cambió desde que se guardó el proyecto: {name}",
    "invalid SmartApplet header": "cabecera SmartApplet inválida",
    "incompatible header version or install state":
        "versión de cabecera/estado de instalación incompatible",
    "APPLET_ID 0 is reserved for System": "APPLET_ID 0 está reservado a System",
    "missing end marker CAFEFEED": "falta el marcador final CAFEFEED",
    "entry point outside the image": "entrada relativa fuera de la imagen",
    "settings outside the image": "configuración fuera de la imagen",
    "unknown header extension": "extensión de cabecera no reconocida",
    "needs wireless hardware that the AlphaSmart 3000 does not have":
        "requiere hardware inalámbrico ausente en AS3000",
    "empty name": "nombre vacío",
    "a 1 MiB AlphaSmart 3000 System 3 Flash image is needed":
        "se necesita una Flash AS3000 System 3 de 1 MiB",
    "incompatible Flash layout": "mapa Flash AS3000 incompatible",
    "invalid System index": "índice nativo System no válido",
    "unknown System header": "cabecera System no reconocida",
    "invalid System RAM size": "SRAM System inválida",
    "unknown data in the applet area; it will not be erased":
        "arena no reconocida; no se borrarán datos desconocidos",
    "File": "Archivo",
    "Open ROM…": "Abrir ROM…",
    "Open DictROM…": "Abrir DictROM…",
    "Save screenshot…": "Captura de pantalla…",
    "Start recording": "Iniciar grabación",
    "Stop and save…": "Detener y guardar…",
    "Quit": "Salir",
    "Machine": "Máquina",
    "Reset AlphaSmart": "Reiniciar AlphaSmart",
    "PC connected": "PC conectado",
    "Printer connected": "Impresora conectada",
    "Infrared on": "Infrarrojo activo",
    "View": "Ver",
    "Full screen": "Pantalla completa",
    "Settings": "Configuración",
    "Show working folders": "Mostrar rutas de trabajo",
    "Help": "Ayuda",
    "Keyboard shortcuts…": "Atajos de teclado…",
    "About AS3K Emulator": "Acerca de AS3K Emulator",
    "None / normal boot": "Ninguno / arranque normal",
    "Open external payload…": "Abrir payload externo…",
    "Could not read the Send capture": "No se pudo leer la captura Send",
    "Select ROM": "Seleccionar ROM",
    "ROM selected; use Machine → Reset AlphaSmart":
        "ROM seleccionada; use Máquina → Reiniciar AlphaSmart",
    "Select DictROM": "Seleccionar DictROM",
    "DictROM selected; use Machine → Reset AlphaSmart":
        "DictROM seleccionada; use Máquina → Reiniciar AlphaSmart",
    "Select external payload": "Seleccionar payload externo",
    "Save screenshot": "Guardar captura de pantalla",
    "Could not save the screenshot": "No se pudo guardar la captura",
    "FFmpeg is not available": "FFmpeg no está disponible",
    "Install FFmpeg to record MP4/H.264.": "Instale FFmpeg para grabar MP4/H.264.",
    "Could not start FFmpeg": "No se pudo iniciar FFmpeg",
    "MP4 recording started": "Grabación MP4 iniciada",
    "FFmpeg ended unexpectedly": "FFmpeg terminó inesperadamente",
    "FFmpeg could not finish the video": "FFmpeg no pudo finalizar el video",
    "Save video": "Guardar video",
    "Recording discarded": "Grabación descartada",
    "Could not save the video": "No se pudo guardar el video",
    "Could not read the print job": "No se pudo leer el trabajo de impresión",
    "Save print job": "Guardar impresión",
    "Print job discarded": "Impresión descartada",
    "Could not convert the print job to PDF": "No se pudo convertir la impresión a PDF",
    "CUPS rejected the conversion": "Conversión CUPS rechazada",
    "Save Send capture": "Guardar captura Send",
    "Could not save Send": "No se pudo guardar Send",
    "AS3K Emulator folders": "Rutas de AS3K Emulator",
    "A recording is in progress": "Hay una grabación en curso",
    "Do not quit": "Cancelar salida",
    "Discard": "Descartar",
    "Save…": "Guardar…",
    "Starting…": "Iniciando…",
    "Unsupported LCD scale": "Escala LCD no admitida",
    "Tools": "Herramientas",
    "ROM builder…": "Constructor de ROM…",
    "Test applet…": "Probar applet…",
    "The AlphaSmart 3000 has its dictionaries as SmartApplets; it has no external DictROM.":
        "La AlphaSmart 3000 integra sus diccionarios como SmartApplets; no tiene DictROM externa.",
    "Infrared is not finished in this version.": "El infrarrojo no está terminado en esta versión.",
    "Not available in this version.": "No disponible en esta versión.",
    "Unexpected LCD size": "Tamaño LCD nativo inesperado",
    "Open AS3K ROM": "Abrir ROM AS3K",
    "Could not open the ROM": "No se pudo abrir la ROM",
    "Serial port": "Puerto serial",
    "This ROM already has an open session": "Esta ROM ya tiene una sesión abierta",
    "Could not open the tool": "No se pudo abrir la herramienta",
    "Test closed; your ROM and documents are back.":
        "Prueba cerrada; se restauraron su ROM y sus documentos.",
    "Restore session": "Restaurar sesión",
    "AS3K folders": "Rutas AS3K",
    "AS3K shortcuts": "Atajos AS3K",
    "AS3K, an emulator of the AlphaSmart 3000": "AS3K, emulador de la AlphaSmart 3000",
    "The operation could not be completed": "No se pudo completar la operación",
    "ROM builder — AS3K": "Constructor de ROM — AS3K",
    "Applet test — AS3K": "Probar applet — AS3K",
    "Open base ROM…": "Abrir ROM base…",
    "Open project…": "Abrir proyecto…",
    "Save project…": "Guardar proyecto…",
    "Base ROM: select a System 3 image (1 MiB)": "ROM base: seleccione una imagen System 3 (1 MiB)",
    "Applet folder…": "Carpeta de applets…",
    "Add .OS3KApp…": "Añadir .OS3KApp…",
    "Select all": "Seleccionar todas",
    "Select none": "Deseleccionar todas",
    "Include": "Incluir",
    "Version": "Versión",
    "Up": "Subir",
    "Down": "Bajar",
    "Select .OS3KApp…": "Seleccionar .OS3KApp…",
    "One compiled applet per test.": "Una applet compilada por prueba.",
    "The original files are opened read only.": "Los archivos originales se abren en solo lectura.",
    "Build ROM…": "Construir ROM…",
    "Start temporary test": "Iniciar prueba temporal",
    "Open the new ROM": "Abrir ROM generada",
    "Close and discard the test": "Cerrar prueba y descartar",
    "Base ROM: ": "ROM base: ",
    "Base checked: ": "Base validada: ",
    "Open AS3K base ROM": "Abrir ROM base AS3K",
    "Applet checked. Review the selection before you run it.":
        "Applet validada. Revise selección y recursos antes de ejecutar.",
    "Select a compiled SmartApplet": "Seleccionar SmartApplet ya compilada",
    "SmartApplet folder": "Carpeta principal de SmartApplets",
    "Project loaded; all checksums match.": "Proyecto cargado; todas las huellas verificadas.",
    "Open applet selection": "Abrir selección de applets",
    "Select the base ROM first": "Seleccione primero la ROM base",
    "Save selection project": "Guardar proyecto de selección",
    "Project saved: ": "Proyecto guardado: ",
    "ROM built: ": "ROM construida: ",
    "Save new Flash ROM": "Guardar nueva ROM Flash",
    "Close the current test first": "Cierre primero la prueba actual",
    "Select a base ROM and one applet": "Seleccione ROM base y una applet",
    "An input file changed; select it again": "Un archivo de entrada cambió; vuelva a seleccionarlo",
    "Isolated test running. Its ROM and memory are discarded when it closes.":
        "Prueba aislada en ejecución. Al cerrar se descarta ROM y memoria.",
    "AS3K ROM builder": "Constructor de ROM AS3K",
    "AS3K temporary SmartApplet test": "Prueba temporal de SmartApplet AS3K",
    "open the window": "abrir la ventana",
    "System 3 Flash image, 1 MiB, read only": "imagen Flash System 3, 1 MiB, solo lectura",
    "compiled .OS3KApp file": ".OS3KApp ya compilada",
    "new JSON report of the operation": "Nuevo JSON de operación con fecha y opciones",
    "folders with the ROM sets": "Rutas MAME a los conjuntos originales",
    "limit of emulated time": "Límite de tiempo emulado para ensayos",
    "Lua script to run": "Script Lua de observación/prueba",
    "new ROM; never overwrites a file": "ROM nueva; nunca sobrescribe",
    "load a saved selection": "Cargar selección guardada con hashes",
    "save the selection": "Guardar selección reproducible",
    "keep the applets of the base ROM first": "Incluir primero las applets ya presentes",
    "check the ROM and list its applets": "Validar y mostrar inventario",
    "open the new ROM in the emulator": "Abrir la salida con persistencia por SHA-256",
    "parent folder of the temporary session": "Directorio padre para una sesión única",
    "Give --output, --inspect or --save-project; with no options the window opens":
        "Indique --output, --inspect o --save-project; sin opciones se abre la GUI",
    "--open needs --output": "--open requiere --output",
    "The temporary test needs --base and exactly one --applet":
        "La prueba temporal requiere --base y exactamente una --applet",
    "Session interrupted; process and temporary files closed.":
        "Sesión interrumpida; proceso y temporales cerrados.",
    "System 3 accepts 31 applets besides System": "System 3 admite 31 applets además de System",
    "Unknown project version": "Versión de proyecto no reconocida",
    "The base ROM changed since the project was saved":
        "La ROM base cambió desde que se guardó el proyecto",
    "Invalid applet index in the project": "Índice de applet del proyecto no válido",
    "--project cannot be combined with --base/--applet/--retain-base":
        "--project no se combina con --base/--applet/--retain-base",
    "Select a base ROM or a project": "Seleccione una ROM base o un proyecto",
    "Use asma3ksb or asma3ksw": "Use asma3ksb o asma3ksw",
    "Invalid duration": "Duración inválida",
    "Printer disconnected; session restarted.": "Impresora desconectada; sesión reiniciada.",
    "CUPS: error; see {path}": "CUPS: error; revise {path}",
    "yes": "sí",
    "no": "no",
    "ROMs and firmware are not included and must be supplied by the user.":
        "Las ROM y el firmware no se incluyen; los debe aportar el usuario.",
    "AlphaSmart is a trademark of its owner. This project is not affiliated with or endorsed by them.":
        "AlphaSmart es una marca de su propietario. Este proyecto no está afiliado ni respaldado por ellos.",
    "Key not available": "Tecla no disponible",
    "Connected": "Conectado",
}


def tr(text):
    return ES.get(text, text) if LANG == "es" else text
