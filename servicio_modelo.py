import joblib
import pandas as pd
import os

class CultivoPredictor:
    def __init__(self):
        # 1. Obtener la ruta absoluta donde está este script
        base_path = os.path.dirname(os.path.abspath(__file__))
        
        print(f"--- CARGANDO MODELOS ---")
        print(f"Ubicación: {base_path}")

        try:
            # Cargar los 5 archivos usando los nombres exactos que tienes en la imagen
            self.model = joblib.load(os.path.join(base_path, 'modelo_cultivos.joblib'))
            self.scaler = joblib.load(os.path.join(base_path, 'escalador.joblib'))
            self.encoder = joblib.load(os.path.join(base_path, 'codificador.joblib'))
            self.imputer = joblib.load(os.path.join(base_path, 'imputador.joblib'))
            self.columns = joblib.load(os.path.join(base_path, 'columnas.joblib'))
            
            print("✅ ¡Archivos .joblib cargados correctamente!")
            
        except FileNotFoundError as e:
            print(f"❌ ERROR CRÍTICO: No encuentro uno de los archivos.")
            print(f"Asegúrate de que los 5 archivos .joblib estén en la misma carpeta que este script.")
            print(f"Detalle del error: {e}")
            raise e

    def obtener_columnas(self):
        return self.columns

    def predecir(self, datos_diccionario):
        # 1. Convertir diccionario a DataFrame
        df = pd.DataFrame([datos_diccionario])
        
        # 2. Asegurar el orden de columnas correcto
        # (Si falta alguna columna, esto lanzará error, lo cual es bueno para detectar bugs)
        df = df[self.columns]

        # 3. Preprocesamiento (Imputar -> Escalar)
        # Usamos los objetos entrenados para transformar los datos nuevos
        datos_imputados = self.imputer.transform(df)
        datos_escalados = self.scaler.transform(datos_imputados)

        # 4. Predicción (Devuelve un número)
        prediccion_numerica = self.model.predict(datos_escalados)

        # 5. Decodificación (Convierte el número a texto, ej: 0 -> "rice")
        nombre_cultivo = self.encoder.inverse_transform(prediccion_numerica)

        return nombre_cultivo[0]