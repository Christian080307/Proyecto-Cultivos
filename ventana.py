import tkinter as tk
from tkinter import ttk, messagebox
from modelo_ml.servicio_modelo import CultivoPredictor

class AplicacionCultivos:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Predicción de Cultivos - Smart Farming 2024")
        self.root.geometry("500x700")

        # Instanciar el servicio de IA
        try:
            self.predictor = CultivoPredictor()
            self.columnas = self.predictor.obtener_columnas()
        except Exception as e:
            messagebox.showerror("Error", str(e))
            self.root.destroy()
            return

        # Título
        lbl_titulo = tk.Label(root, text="Ingrese Datos del Suelo y Clima", font=("Arial", 14, "bold"))
        lbl_titulo.pack(pady=10)

        # --- Crear zona con Scroll (porque son muchos campos) ---
        container = ttk.Frame(root)
        canvas = tk.Canvas(container)
        scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
        self.scrollable_frame = ttk.Frame(canvas)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        container.pack(fill="both", expand=True, padx=10)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # --- Generar campos dinámicamente basados en el modelo ---
        self.entradas = {}
        
        for col in self.columnas:
            frame_campo = tk.Frame(self.scrollable_frame)
            frame_campo.pack(fill="x", pady=2)
            
            lbl = tk.Label(frame_campo, text=col.replace("_", " ").title() + ":", width=25, anchor="w")
            lbl.pack(side="left", padx=5)
            
            entry = tk.Entry(frame_campo)
            entry.pack(side="right", expand=True, fill="x", padx=5)
            # Valor por defecto para facilitar pruebas (0)
            entry.insert(0, "0")
            
            self.entradas[col] = entry

        # Botón Predecir
        btn_frame = tk.Frame(root)
        btn_frame.pack(fill="x", pady=10)
        btn_predict = tk.Button(btn_frame, text="PREDECIR CULTIVO", bg="#4CAF50", fg="white", font=("Arial", 12), command=self.realizar_prediccion)
        btn_predict.pack(pady=5, ipadx=10)

        # Etiqueta de Resultado
        self.lbl_resultado = tk.Label(root, text="Esperando datos...", font=("Arial", 16, "bold"), fg="blue")
        self.lbl_resultado.pack(pady=10)

    def realizar_prediccion(self):
        datos = {}
        try:
            # Recolectar datos
            for col, entry in self.entradas.items():
                valor_str = entry.get()
                if not valor_str:
                    raise ValueError(f"El campo {col} está vacío")
                datos[col] = float(valor_str)
            
            # Llamar al módulo de ML
            resultado = self.predictor.predecir(datos)
            
            # Mostrar resultado
            self.lbl_resultado.config(text=f"Cultivo Recomendado:\n{resultado.upper()}", fg="green")
            messagebox.showinfo("Éxito", f"El modelo recomienda cultivar: {resultado}")

        except ValueError as ve:
            messagebox.showwarning("Datos Inválidos", "Por favor ingrese solo números en todos los campos.")
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error: {str(e)}")