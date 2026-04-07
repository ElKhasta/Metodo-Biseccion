#Programa de metodo de biseccion
#Programador Diego Castañeda Rivera
#Objetivo, encontrar la raiz de una funcion dada, utilizando el metodo de biseccion

import customtkinter as ctk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

#Configuracion del tema
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class BisectionApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Metodo de Biseccion")
        self.geometry("1100x650")
        #Colores personalizados
        self.color_primario="#A85CF9" #Morado neon
        self.color_secundario="#33fbd9" #Turquesa/Esmeralda
        self.color_error="#ff4d4d" #Rojo intenso

        #layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        #Panel lateral
        self.sidebar=ctk.CTkFrame(self, width=320, corner_radius=20, fg_color="#1A1A1B")
        self.sidebar.grid(row=0, column=0, sticky="nswe", padx=20, pady=20)
        ctk.CTkLabel(self.sidebar, text="MATH ANALYZER", font=("Orbitron",22,"bold"), text_color=self.color_primario).pack(pady=(20))

        #Entradas
        self.entry_func=self.crear_entrada("Funcion f(x): x**3-x-x")
        self.entry_a=self.crear_entrada("Intervalo A: Ej: 1")
        self.entry_b=self.crear_entrada("Intervalo B: Ej: 2")

        #Boton
        self.btn_run=ctk.CTkButton(self.sidebar, text="Calcular Raiz", fg_color=self.color_primario, hover_color="#8a39e1", font=("Roboto", 14, "bold"), height=45, command=self.analizar)
        self.btn_run.pack(pady=25, fill="x", padx=20)

        #Resultados
        self.res_frame=ctk.CTkFrame(self.sidebar, fg_color="transparent")
        self.res_frame.pack(fill="x", padx=20)
        self.label_status=ctk.CTkLabel(self.res_frame, text="Esperando datos...", font=("Roboto", 13))
        self.label_status.pack(pady=5)
        self.label_raiz=ctk.CTkLabel(self.res_frame, text="", font=("Roboto", 18, "bold"), text_color=self.color_secundario)
        self.label_raiz.pack(pady=5)

        #Grafica
        self.graph_frame=ctk.CTkFrame(self, corner_radius=20)
        self.graph_frame.grid(row=0, column=1, sticky="nswe", padx=(0, 20), pady=20)
    def crear_entrada(self, placeholder):
            e=ctk.CTkEntry(self.sidebar, placeholder_text=placeholder, height=35, border_color=self.color_primario)
            e.pack(pady=10, fill="x", padx=20)
            return e
    def f(self, x, expr):
            try:
                contexto={
                            "x": x,
                            "np": np,
                            "sin": np.sin,
                            "cos": np.cos,
                            "tan": np.tan,
                            "exp": np.exp,
                            "log": np.log,
                            "sqrt": np.sqrt
                          }
                resultado=eval(expr, {"__builtins__": None}, contexto)
                if isinstance(resultado, (np.ndarray, list)):
                    return float(resultado[0])
                else:
                    return float(resultado)
            except Exception as e:
                raise ValueError(f"Error al evaluar la funcion: {e}")
        
    
    def biseccion(self, a, b, expr, tol=0.0001):
            itera=0
            while (b-a)/2>tol:
                punto_medio=(a+b)/2
                if self.f(punto_medio, expr)==0:
                    return punto_medio
                elif self.f(a, expr)*self.f(punto_medio, expr)<0:
                    b=punto_medio
                else:
                    a=punto_medio
                itera+=1
            return (a+b)/2, itera
    def analizar(self):
            try:
                raw_func= self.entry_func.get().replace(" ", "")
                a_val=float(self.entry_a.get())
                b_val=float(self.entry_b.get())
                #expr=self.entry_func.get()
                fa=float(self.f(a_val, raw_func))
                fb=float(self.f(b_val, raw_func))
                if fa*fb<0:
                    raiz_val= self.biseccion(a_val, b_val, raw_func)
                    self.label_status.configure(text=f"Teorema Cumplido")
                    self.label_raiz.configure(text=f"Raiz aprox: {raiz_val:.5f}")
                    self.graficar(a_val,b_val,raw_func, raiz_val)
                else:
                    self.label_status.configure(text=f"No hay cambio de signo", text_color=self.color_error)
                    self.label_raiz.configure(text="")
                    self.graficar(a_val,b_val,raw_func, None)
            except Exception as e:
                messagebox.showerror("Error", f"Verificar la funcion: {e}")
    def graficar(self, a, b, expr, raiz):
            for w in self.graph_frame.winfo_children():
                w.destroy()
            #Estilo de grafica
            plt.style.use("dark_background")
            fig, ax=plt.subplots(figsize=(7,5), dpi=100)
            fig.patch.set_facecolor("#242424")
            ax.set_facecolor("#1a1a1b")
            x=np.linspace(a-1, b+1, 500)
            y=[]
            for val in x:
                try:
                    y.append(self.f(val, expr))
                except:
                    y.append(np.nan)
            ax.plot(x, y, color=self.color_primario, linewidth=2.5, label="f(x)")
            ax.axhline(0, color="white", linewidth=0.8, alpha=0.5) #eje x

            #Marcar intervalo
            ax.axvline(a, color=self.color_error, linestyle="--",alpha=0.6, label="A")
            ax.axvline(b, color=self.color_error, linestyle="--",alpha=0.6, label="B")
            
            #Si hay raiz se hace un punto
            if raiz is not None:
                r_plot=float(raiz)
                ax.scatter(r_plot,[0], color=self.color_secundario,s=100, zorder=5, label="Raiz")
                ax.annotate(f"R: {raiz:.3f}", (raiz,0), color="white", fontname="Roboto")
                ax.legend()
                ax.grid(alpha=0.1)
            canvas=FigureCanvasTkAgg(fig, master=self.graph_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)
if __name__=="__main__":
    app=BisectionApp()
    app.mainloop()
