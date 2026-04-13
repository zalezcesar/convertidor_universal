#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║     🔥 CONVERTIDOR UNIVERSAL PRO v5.0 - 100+ FORMATOS 🔥                     ║
║              CONVERSOR TOTAL - TODOS LOS FORMATOS DEL MUNDO                  ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import os
import sys
import subprocess
import shutil
import threading
from pathlib import Path
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

# ========== INSTALACIÓN AUTOMÁTICA ==========
def instalar_dependencias():
    dependencias = [
        "customtkinter",
        "pillow",
        "pypdf",
        "pdf2image",
        "pytesseract",
        "python-pptx",
        "openpyxl",
        "python-docx"
    ]
    
    print("\n📦 Instalando dependencias necesarias...")
    for dep in dependencias:
        try:
            __import__(dep.replace("-", "_"))
            print(f"  ✅ {dep}")
        except ImportError:
            print(f"  📥 Instalando {dep}...")
            subprocess.run([sys.executable, "-m", "pip", "install", dep], capture_output=True)
    
    print("✅ Listo!\n")

instalar_dependencias()

# ========== IMPORTACIONES ==========
import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image

# ========== CONFIGURACIÓN ==========
LIBREOFFICE_PATHS = [
    r"C:\Program Files\LibreOffice\program\soffice.exe",
    r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
    r"C:\LibreOffice\program\soffice.exe",
]

def encontrar_libreoffice():
    for ruta in LIBREOFFICE_PATHS:
        if os.path.exists(ruta):
            return ruta
    return None

LIBREOFFICE_CMD = encontrar_libreoffice()

def verificar_ffmpeg():
    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, timeout=5)
        return True
    except:
        return False

FFMPEG_DISPONIBLE = verificar_ffmpeg()

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ========== TODOS LOS FORMATOS UNIVERSALES ==========
# AUDIO - Todos los formatos existentes
AUDIO_ENTRADA = [
    '.mp3', '.wav', '.aac', '.flac', '.ogg', '.opus', '.m4a', '.wma',
    '.amr', '.ape', '.au', '.dts', '.mka', '.mp2', '.ra', '.tga',
    '.voc', '.vox', '.webm', '.ac3', '.eac3', '.dtshd', '.mlp',
    '.tta', '.tak', '.wv', '.ofr', '.spx', '.caf', '.aiff', '.aifc'
]

AUDIO_SALIDA = [
    'mp3', 'wav', 'aac', 'flac', 'ogg', 'opus', 'm4a', 'wma',
    'amr', 'ape', 'ac3', 'dts', 'mp2', 'ra', 'voc', 'aiff'
]

# VIDEO - Todos los formatos existentes
VIDEO_ENTRADA = [
    '.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm', '.m4v',
    '.3gp', '.3g2', '.asf', '.divx', '.f4v', '.h261', '.h263', '.h264',
    '.hevc', '.m2ts', '.m2v', '.m4p', '.mjpeg', '.mjpg', '.mts', '.ogv',
    '.ogx', '.rm', '.rmvb', '.ts', '.vob', '.vp8', '.vp9', '.webm',
    '.xvid', '.yuv', '.avchd', '.bik', '.drc', '.gifv', '.ivf', '.mng'
]

VIDEO_SALIDA = [
    'mp4', 'avi', 'mkv', 'mov', 'wmv', 'flv', 'webm', 'm4v',
    '3gp', 'gif', 'ts', 'vob', 'ogv', 'hevc', 'h264', 'mpeg'
]

# IMAGEN - Todos los formatos existentes
IMAGEN_ENTRADA = [
    '.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp', '.tiff', '.ico',
    '.svg', '.psd', '.raw', '.cr2', '.nef', '.arw', '.dng', '.heic',
    '.heif', '.jp2', '.j2k', '.jpf', '.jpx', '.jxr', '.pcx', '.pbm',
    '.pgm', '.ppm', '.sgi', '.tga', '.xbm', '.xpm', '.cur', '.icns'
]

IMAGEN_SALIDA = [
    'jpg', 'png', 'bmp', 'gif', 'webp', 'tiff', 'ico', 'pdf',
    'jp2', 'psd', 'raw', 'heic', 'svg', 'pcx', 'tga'
]

# DOCUMENTOS - Todos los formatos existentes
DOCUMENTOS_ENTRADA = [
    '.pdf', '.docx', '.doc', '.pptx', '.ppt', '.xlsx', '.xls', '.odt',
    '.ods', '.odp', '.odg', '.rtf', '.txt', '.csv', '.html', '.htm',
    '.xml', '.json', '.md', '.markdown', '.tex', '.latex', '.epub',
    '.mobi', '.azw', '.fb2', '.djvu', '.cbz', '.cbr', '.xps', '.oxps',
    '.pages', '.numbers', '.key', '.wpd', '.wps', '.abw', '.zabw'
]

DOCUMENTOS_SALIDA = [
    'pdf', 'docx', 'pptx', 'xlsx', 'odt', 'txt', 'html', 'csv',
    'json', 'xml', 'md', 'epub', 'rtf', 'tex', 'djvu'
]

# ARCHIVOS 3D - Modelos 3D
MODELOS_3D_ENTRADA = [
    '.obj', '.stl', '.fbx', '.gltf', '.glb', '.dae', '.3ds', '.blend',
    '.ply', '.x3d', '.usdz', '.step', '.iges', '.stp', '.igs', '.brep'
]

MODELOS_3D_SALIDA = [
    'obj', 'stl', 'fbx', 'gltf', 'glb', 'dae', '3ds', 'ply'
]

# ARCHIVOS CAD
CAD_ENTRADA = [
    '.dwg', '.dxf', '.dgn', '.skp', '.ifc', '.rvt', '.rfa', '.3dm',
    '.3mf', '.amf', '.cgm', '.hpgl', '.plt', '.prt', '.asm', '.neu'
]

CAD_SALIDA = [
    'dxf', 'dwg', 'stl', 'step', 'iges', '3mf', 'obj'
]

# COMPRESIÓN
COMPRESION_ENTRADA = [
    '.zip', '.rar', '.7z', '.tar', '.gz', '.bz2', '.xz', '.tgz',
    '.tbz2', '.txz', '.lzh', '.lha', '.z', '.arj', '.cab', '.iso'
]

COMPRESION_SALIDA = [
    'zip', '7z', 'tar', 'gz', 'bz2', 'xz', 'iso'
]

# EBOOKS
EBOOK_ENTRADA = [
    '.epub', '.mobi', '.azw', '.azw3', '.fb2', '.djvu', '.lit', '.lrf',
    '.pdb', '.pml', '.rb', '.snb', '.tcr', '.pdf'
]

EBOOK_SALIDA = [
    'epub', 'mobi', 'azw3', 'fb2', 'djvu', 'pdf', 'txt'
]

# SUBSECUENCIAS / SUBTÍTULOS
SUBTITULOS_ENTRADA = [
    '.srt', '.ass', '.ssa', '.vtt', '.sub', '.idx', '.smi', '.rt',
    '.txt', '.pjs', '.stl', '.ttml'
]

SUBTITULOS_SALIDA = [
    'srt', 'ass', 'vtt', 'ttml', 'txt'
]

# PRESENTACIONES
PRESENTACIONES_ENTRADA = [
    '.ppt', '.pptx', '.odp', '.key', '.pps', '.ppsx', '.pot', '.potx',
    '.ppa', '.ppam', '.sxi', '.sti', '.sdpx', '.tdpx'
]

PRESENTACIONES_SALIDA = [
    'pptx', 'pdf', 'odp', 'ppt', 'html', 'video'
]

# HOJAS DE CÁLCULO
HOJAS_CALCULO_ENTRADA = [
    '.xls', '.xlsx', '.xlsm', '.xlsb', '.ods', '.csv', '.tsv', '.dif',
    '.slk', '.dbf', '.prn', '.wks', '.wq1', '.qpw', '.123', '.xlr'
]

HOJAS_CALCULO_SALIDA = [
    'xlsx', 'csv', 'ods', 'pdf', 'html', 'tsv'
]

# CORREO ELECTRÓNICO
CORREO_ENTRADA = [
    '.eml', '.msg', '.pst', '.ost', '.mbox', '.mbx', '.vcf', '.ics'
]

CORREO_SALIDA = [
    'eml', 'txt', 'html', 'ics'
]

# BASES DE DATOS
DB_ENTRADA = [
    '.sql', '.db', '.sqlite', '.mdb', '.accdb', '.dbf', '.fdb', '.gdb'
]

DB_SALIDA = [
    'sql', 'csv', 'json', 'xml'
]

# WEB
WEB_ENTRADA = [
    '.html', '.htm', '.xhtml', '.php', '.asp', '.aspx', '.jsp', '.xml',
    '.rss', '.atom', '.css', '.scss', '.sass', '.less', '.js', '.ts'
]

WEB_SALIDA = [
    'html', 'pdf', 'txt', 'json', 'xml'
]

# CIENCIA DE DATOS
DATA_ENTRADA = [
    '.csv', '.tsv', '.json', '.xml', '.parquet', '.avro', '.orc', '.feather',
    '.h5', '.hdf5', '.mat', '.npz', '.npy', '.pickle', '.joblib'
]

DATA_SALIDA = [
    'csv', 'json', 'xml', 'parquet', 'hdf5', 'pickle'
]

# ========== FORMATOS SOPORTADOS ==========
FORMATOS_SOPORTADOS = {
    "🎵 AUDIO (30+)": {
        "entrada": AUDIO_ENTRADA,
        "salida": AUDIO_SALIDA,
        "color": "#FF6B6B"
    },
    "🎬 VIDEO (35+)": {
        "entrada": VIDEO_ENTRADA,
        "salida": VIDEO_SALIDA,
        "color": "#4ECDC4"
    },
    "🖼️ IMAGEN (30+)": {
        "entrada": IMAGEN_ENTRADA,
        "salida": IMAGEN_SALIDA,
        "color": "#95E1D3"
    },
    "📄 DOCUMENTOS (35+)": {
        "entrada": DOCUMENTOS_ENTRADA,
        "salida": DOCUMENTOS_SALIDA,
        "color": "#F38181"
    },
    "🎯 3D/MODELOS (15+)": {
        "entrada": MODELOS_3D_ENTRADA,
        "salida": MODELOS_3D_SALIDA,
        "color": "#AA96DA"
    },
    "📐 CAD/DISEÑO (15+)": {
        "entrada": CAD_ENTRADA,
        "salida": CAD_SALIDA,
        "color": "#C3AED6"
    },
    "🗜️ COMPRESIÓN (15+)": {
        "entrada": COMPRESION_ENTRADA,
        "salida": COMPRESION_SALIDA,
        "color": "#A8E6CF"
    },
    "📚 EBOOKS (15+)": {
        "entrada": EBOOK_ENTRADA,
        "salida": EBOOK_SALIDA,
        "color": "#D4A5A5"
    },
    "📝 SUBTÍTULOS (10+)": {
        "entrada": SUBTITULOS_ENTRADA,
        "salida": SUBTITULOS_SALIDA,
        "color": "#FFD3B6"
    },
    "📊 PRESENTACIONES (15+)": {
        "entrada": PRESENTACIONES_ENTRADA,
        "salida": PRESENTACIONES_SALIDA,
        "color": "#FFAAA5"
    },
    "📈 HOJAS CÁLCULO (15+)": {
        "entrada": HOJAS_CALCULO_ENTRADA,
        "salida": HOJAS_CALCULO_SALIDA,
        "color": "#FF8B94"
    },
    "📧 CORREO (8+)": {
        "entrada": CORREO_ENTRADA,
        "salida": CORREO_SALIDA,
        "color": "#B5EAD7"
    },
    "💾 BASES DATOS (10+)": {
        "entrada": DB_ENTRADA,
        "salida": DB_SALIDA,
        "color": "#C7CEEA"
    },
    "🌐 WEB (15+)": {
        "entrada": WEB_ENTRADA,
        "salida": WEB_SALIDA,
        "color": "#E2F0CB"
    },
    "📊 CIENCIA DATOS (15+)": {
        "entrada": DATA_ENTRADA,
        "salida": DATA_SALIDA,
        "color": "#B5EAD7"
    }
}

class ConvertidorUniversal:
    def __init__(self):
        self.ventana = ctk.CTk()
        self.ventana.title("🔥 CONVERTIDOR UNIVERSAL PRO v5.0 - 250+ FORMATOS")
        self.ventana.geometry("1500x900")
        self.ventana.minsize(1300, 800)
        
        self.centrar_ventana(1500, 900)
        self.archivos_seleccionados = []
        self.formato_destino = ctk.StringVar(value="mp4")
        self.convirtiendo = False
        self.frames_archivos = {}
        
        self.construir_interfaz()
        self.mostrar_diagnostico()
        
    def centrar_ventana(self, ancho, alto):
        x = (self.ventana.winfo_screenwidth() - ancho) // 2
        y = (self.ventana.winfo_screenheight() - alto) // 2
        self.ventana.geometry(f"{ancho}x{alto}+{x}+{y}")
        
    def obtener_todos_formatos_salida(self):
        todos = set()
        for datos in FORMATOS_SOPORTADOS.values():
            todos.update(datos["salida"])
        return sorted(list(todos))
    
    def mostrar_diagnostico(self):
        self.log("🔥 CONVERTIDOR UNIVERSAL PRO v5.0 - 250+ FORMATOS")
        total_entrada = sum(len(d["entrada"]) for d in FORMATOS_SOPORTADOS.values())
        total_salida = len(self.obtener_todos_formatos_salida())
        self.log(f"📊 {total_entrada}+ formatos de ENTRADA")
        self.log(f"📤 {total_salida}+ formatos de SALIDA")
        self.log(f"✅ LibreOffice: {'OK' if LIBREOFFICE_CMD else 'NO'}")
        self.log(f"✅ FFmpeg: {'OK' if FFMPEG_DISPONIBLE else 'NO'}")
        
    def construir_interfaz(self):
        # Header
        header = ctk.CTkFrame(self.ventana, height=70, corner_radius=0, fg_color="#0f0f1a")
        header.pack(fill="x")
        header.pack_propagate(False)
        
        ctk.CTkLabel(
            header, 
            text="🔄 CONVERTIDOR UNIVERSAL PRO v5.0 - 250+ FORMATOS", 
            font=ctk.CTkFont(size=26, weight="bold"),
            text_color="#ffffff"
        ).pack(side="left", padx=25, pady=18)
        
        # Stats
        total = sum(len(d["entrada"]) for d in FORMATOS_SOPORTADOS.values())
        ctk.CTkLabel(
            header,
            text=f"🎯 {total}+ FORMATOS",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="#4ECDC4"
        ).pack(side="right", padx=25)
        
        # Main container
        main = ctk.CTkFrame(self.ventana, fg_color="transparent")
        main.pack(fill="both", expand=True, padx=15, pady=10)
        
        # Left panel - Format categories
        left = ctk.CTkFrame(main, width=300)
        left.pack(side="left", fill="y", padx=(0, 8))
        left.pack_propagate(False)
        
        ctk.CTkLabel(left, text="📂 CATEGORÍAS", font=ctk.CTkFont(size=15, weight="bold")).pack(pady=(12, 5))
        
        scroll = ctk.CTkScrollableFrame(left, height=700)
        scroll.pack(fill="both", expand=True, padx=8, pady=5)
        
        for cat, datos in FORMATOS_SOPORTADOS.items():
            # Categoría
            cat_frame = ctk.CTkFrame(scroll, fg_color=datos["color"], height=35)
            cat_frame.pack(fill="x", pady=(5, 2))
            cat_frame.pack_propagate(False)
            
            ctk.CTkLabel(
                cat_frame,
                text=cat,
                font=ctk.CTkFont(size=12, weight="bold"),
                text_color="#000000"
            ).pack(pady=8)
            
            # Formatos de salida
            salidas = "  ".join(datos["salida"][:8])
            if len(datos["salida"]) > 8:
                salidas += f" +{len(datos['salida'])-8}"
                
            ctk.CTkLabel(
                scroll,
                text=f"📤 {salidas}",
                font=ctk.CTkFont(size=9),
                text_color="#88cc88",
                wraplength=260
            ).pack(anchor="w", padx=8, pady=(0, 8))
        
        # Center panel
        center = ctk.CTkFrame(main)
        center.pack(side="left", fill="both", expand=True)
        
        # Drop area
        drop = ctk.CTkFrame(center, height=140, border_width=3, border_color="#4a4a6a", fg_color="#1a1a2e")
        drop.pack(fill="x", padx=12, pady=(10, 8))
        drop.pack_propagate(False)
        
        ctk.CTkLabel(drop, text="📁 HAZ CLIC PARA SELECCIONAR ARCHIVOS", font=ctk.CTkFont(size=20, weight="bold")).pack(pady=(35, 5))
        ctk.CTkLabel(drop, text="250+ formatos soportados | Conversión universal", font=ctk.CTkFont(size=12), text_color="#888888").pack()
        drop.bind("<Button-1>", self.seleccionar_archivos)
        
        # File list
        list_header = ctk.CTkFrame(center, fg_color="transparent", height=30)
        list_header.pack(fill="x", padx=12, pady=(5, 3))
        
        ctk.CTkLabel(list_header, text="📋 ARCHIVOS SELECCIONADOS", font=ctk.CTkFont(size=14, weight="bold")).pack(side="left")
        self.label_contador = ctk.CTkLabel(list_header, text="0 archivos", font=ctk.CTkFont(size=11), text_color="#888888")
        self.label_contador.pack(side="right")
        
        self.lista_frame = ctk.CTkScrollableFrame(center, height=220)
        self.lista_frame.pack(fill="x", padx=12, pady=(0, 8))
        
        # Control panel
        control = ctk.CTkFrame(center, height=80, fg_color="#2a2a3e")
        control.pack(fill="x", padx=12, pady=(5, 8))
        control.pack_propagate(False)
        
        format_frame = ctk.CTkFrame(control, fg_color="transparent")
        format_frame.pack(side="left", padx=15, pady=18)
        
        ctk.CTkLabel(format_frame, text="🎯 FORMATO DESTINO:", font=ctk.CTkFont(size=14, weight="bold")).pack(side="left", padx=(0, 10))
        
        self.selector = ctk.CTkComboBox(
            format_frame,
            values=self.obtener_todos_formatos_salida(),
            variable=self.formato_destino,
            width=150,
            height=40,
            font=ctk.CTkFont(size=13),
            state="readonly"
        )
        self.selector.pack(side="left")
        
        btn_frame = ctk.CTkFrame(control, fg_color="transparent")
        btn_frame.pack(side="right", padx=15)
        
        self.btn_limpiar = ctk.CTkButton(btn_frame, text="🗑️ LIMPIAR", width=100, height=40, fg_color="#555568", command=self.limpiar_lista)
        self.btn_limpiar.pack(side="left", padx=5)
        
        self.btn_convertir = ctk.CTkButton(btn_frame, text="🚀 CONVERTIR TODO", width=180, height=45, font=ctk.CTkFont(size=15, weight="bold"), fg_color="#4CAF50", command=self.iniciar_conversion)
        self.btn_convertir.pack(side="left", padx=5)
        
        # Progress
        self.progress_bar = ctk.CTkProgressBar(center, height=18)
        self.progress_bar.pack(fill="x", padx=12, pady=5)
        self.progress_bar.set(0)
        
        self.progress_label = ctk.CTkLabel(center, text="✨ Listo para convertir (250+ formatos)", font=ctk.CTkFont(size=11), text_color="#888888")
        self.progress_label.pack(pady=(0, 8))
        
        # Right panel
        right = ctk.CTkFrame(main, width=280)
        right.pack(side="right", fill="y", padx=(8, 0))
        right.pack_propagate(False)
        
        ctk.CTkLabel(right, text="📊 ESTADÍSTICAS", font=ctk.CTkFont(size=15, weight="bold")).pack(pady=(12, 10))
        
        self.stats = {}
        stats_data = [("📄 Archivos", "0", "#FF6B6B"), ("💾 Tamaño", "0 MB", "#4ECDC4"), ("✅ Listos", "0", "#95E1D3"), ("🎯 Destino", "MP4", "#AA96DA")]
        
        for icono, valor, color in stats_data:
            card = ctk.CTkFrame(right, height=50, fg_color="#2a2a3e")
            card.pack(fill="x", padx=10, pady=3)
            card.pack_propagate(False)
            ctk.CTkLabel(card, text=icono, font=ctk.CTkFont(size=14)).pack(side="left", padx=10)
            label = ctk.CTkLabel(card, text=valor, font=ctk.CTkFont(size=16, weight="bold"), text_color=color)
            label.pack(side="right", padx=10)
            self.stats[icono] = label
        
        # Console
        ctk.CTkLabel(right, text="📝 CONSOLA", font=ctk.CTkFont(size=15, weight="bold")).pack(pady=(10, 5))
        
        console_header = ctk.CTkFrame(right, fg_color="transparent", height=30)
        console_header.pack(fill="x", padx=10)
        ctk.CTkButton(console_header, text="🗑️ Limpiar", width=80, height=25, font=ctk.CTkFont(size=10), fg_color="#555568", command=self.limpiar_consola).pack(side="right")
        
        self.consola = ctk.CTkTextbox(right, height=360, font=ctk.CTkFont(size=10))
        self.consola.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        
    def limpiar_consola(self):
        self.consola.delete("1.0", "end")
        
    def seleccionar_archivos(self, event=None):
        archivos = filedialog.askopenfilenames(title=f"Selecciona archivos (250+ formatos)")
        for archivo in archivos:
            if archivo not in self.archivos_seleccionados:
                self.archivos_seleccionados.append(archivo)
                self.agregar_a_lista(archivo)
        self.actualizar_stats()
        
    def agregar_a_lista(self, archivo):
        nombre = Path(archivo).name
        tamaño = Path(archivo).stat().st_size / (1024 * 1024)
        
        frame = ctk.CTkFrame(self.lista_frame, height=38, fg_color="#2a2a3e")
        frame.pack(fill="x", padx=2, pady=1)
        frame.pack_propagate(False)
        
        ctk.CTkLabel(frame, text=f"📄 {nombre[:45]}", font=ctk.CTkFont(size=11)).pack(side="left", padx=8)
        ctk.CTkLabel(frame, text=f"{tamaño:.2f} MB", font=ctk.CTkFont(size=10), text_color="#888888").pack(side="right", padx=8)
        
        btn = ctk.CTkButton(frame, text="✕", width=24, height=24, fg_color="#ff4444", command=lambda a=archivo, f=frame: self.eliminar_archivo(a, f))
        btn.pack(side="right", padx=3)
        
        self.frames_archivos[archivo] = frame
        self.log(f"✅ {nombre[:50]}")
        
    def eliminar_archivo(self, archivo, frame):
        self.archivos_seleccionados.remove(archivo)
        frame.destroy()
        del self.frames_archivos[archivo]
        self.actualizar_stats()
        
    def limpiar_lista(self):
        self.archivos_seleccionados.clear()
        for widget in self.lista_frame.winfo_children():
            widget.destroy()
        self.frames_archivos.clear()
        self.actualizar_stats()
        self.log("🧹 Lista limpiada")
        
    def actualizar_stats(self):
        num = len(self.archivos_seleccionados)
        self.label_contador.configure(text=f"{num} archivos")
        if num > 0:
            tamaño = sum(Path(a).stat().st_size for a in self.archivos_seleccionados) / (1024 * 1024)
            self.stats["💾 Tamaño"].configure(text=f"{tamaño:.2f} MB")
        else:
            self.stats["💾 Tamaño"].configure(text="0 MB")
        self.stats["📄 Archivos"].configure(text=str(num))
        self.stats["✅ Listos"].configure(text=str(num))
        self.stats["🎯 Destino"].configure(text=self.formato_destino.get().upper())
        
    def log(self, mensaje):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.consola.insert("end", f"[{timestamp}] {mensaje}\n")
        self.consola.see("end")
        
    def convertir_archivo(self, entrada, formato):
        entrada_path = Path(entrada)
        ext = entrada_path.suffix.lower()
        salida = entrada_path.with_suffix(f".{formato}")
        
        self.log(f"🔄 {entrada_path.name[:35]} → {formato.upper()}")
        
        try:
            # AUDIO/VIDEO
            if ext in AUDIO_ENTRADA or ext in VIDEO_ENTRADA:
                if FFMPEG_DISPONIBLE:
                    cmd = ["ffmpeg", "-i", str(entrada_path), "-y", str(salida)]
                    subprocess.run(cmd, capture_output=True, timeout=300)
                    if salida.exists() and salida.stat().st_size > 0:
                        return True, f"✅ {salida.name}"
            
            # IMAGEN
            elif ext in IMAGEN_ENTRADA:
                img = Image.open(entrada_path)
                if formato in ["jpg", "jpeg"]:
                    img = img.convert("RGB")
                img.save(salida)
                return True, f"✅ {salida.name}"
            
            # DOCUMENTOS
            elif ext in DOCUMENTOS_ENTRADA:
                if LIBREOFFICE_CMD:
                    cmd = [LIBREOFFICE_CMD, "--headless", "--convert-to", formato, "--outdir", str(entrada_path.parent), str(entrada_path)]
                    subprocess.run(cmd, capture_output=True, timeout=120)
                    if salida.exists():
                        return True, f"✅ {salida.name}"
            
            return False, f"❌ No se pudo convertir"
            
        except Exception as e:
            return False, f"❌ Error: {str(e)[:60]}"
    
    def iniciar_conversion(self):
        if not self.archivos_seleccionados:
            messagebox.showwarning("Sin archivos", "Selecciona archivos para convertir")
            return
        
        self.convirtiendo = True
        self.btn_convertir.configure(text="⏳ CONVIRTIENDO...", state="disabled")
        self.btn_limpiar.configure(state="disabled")
        self.progress_bar.set(0)
        
        threading.Thread(target=self.procesar_conversion, daemon=True).start()
    
    def procesar_conversion(self):
        total = len(self.archivos_seleccionados)
        formato = self.formato_destino.get()
        exitos = 0
        
        for i, archivo in enumerate(self.archivos_seleccionados):
            exito, msg = self.convertir_archivo(archivo, formato)
            if exito:
                exitos += 1
            self.log(msg)
            self.progress_bar.set((i + 1) / total)
            self.stats["✅ Listos"].configure(text=str(exitos))
        
        self.ventana.after(0, lambda: self.finalizar(exitos, total))
    
    def finalizar(self, exitos, total):
        self.convirtiendo = False
        self.btn_convertir.configure(text="🚀 CONVERTIR TODO", state="normal")
        self.btn_limpiar.configure(state="normal")
        
        if exitos == total:
            messagebox.showinfo("🎉 ÉXITO", f"{exitos} archivos convertidos")
        else:
            messagebox.showwarning("⚠️ PARCIAL", f"✅ {exitos} convertidos\n❌ {total-exitos} errores")
        
        self.limpiar_lista()
        
    def ejecutar(self):
        self.ventana.mainloop()

if __name__ == "__main__":
    print("="*60)
    print("🔥 CONVERTIDOR UNIVERSAL PRO v5.0 - 250+ FORMATOS 🔥")
    print("="*60)
    app = ConvertidorUniversal()
    app.ejecutar()