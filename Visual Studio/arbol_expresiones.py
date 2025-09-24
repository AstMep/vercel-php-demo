import tkinter as tk
from tkinter import ttk, messagebox
import re
from typing import List, Optional
import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import matplotlib.patches as patches

class Nodo:
    """Clase que representa un nodo en el árbol de expresión (ahora con soporte para múltiples hijos)"""
    def __init__(self, valor: str, tipo: str = "operando"):
        self.valor = valor
        self.tipo = tipo
        # Cambiamos 'izquierdo' y 'derecho' a una lista de 'hijos'
        self.hijos = []
        self.id = None

    def __str__(self) -> str:
        return self.valor

    def es_hoja(self) -> bool:
        return not self.hijos

class ArbolExpresion:
    def __init__(self):
        self.raiz = None
        self.contador_id = 0
    
    def es_operador(self, token: str) -> bool:
        return token in ['+', '-', '*', '/', '×', '÷', '^']
    
    def es_operador_relacional(self, token: str) -> bool:
        return token in ['≠', '=', '==', '<', '>', '≤', '≥', '<=', '>=']
    
    def es_potencia_raiz(self, token: str) -> bool:
        return token in ['^', '**', '√', '∛', '∜']
    
    def es_funcion(self, token: str) -> bool:
        return token in ['sqrt', '√', '∛', '∜', 'sin', 'cos', 'tan', 'log', 'ln']
    
    def es_operador_implicito(self, token: str, siguiente_token: str) -> bool:
        """Detecta multiplicación implícita como en '7√6' o '2^2√8'"""
        if not token or not siguiente_token:
            return False
        
        # Casos de multiplicación implícita:
        # 1. Número seguido de función/raíz: '7√6'
        # 2. Número seguido de variable/paréntesis: '7x', '7(x+y)'
        # 3. Paréntesis seguido de número/función/variable/paréntesis: '(x+y)7', '(x+y)(a+b)'
        # 4. Potencia seguida de raíz: '2^2√8'
        
        es_numero_o_variable = re.match(r'[\d.]+|\b\w\b', token) is not None
        es_cierre_parentesis = token == ')'
        
        es_funcion_o_raiz = self.es_funcion(siguiente_token) or self.es_potencia_raiz(siguiente_token)
        es_apertura_parentesis = siguiente_token == '('
        es_numero_o_variable_sig = re.match(r'[\d.]+|\b\w\b', siguiente_token) is not None
        es_raiz_sig = self.es_potencia_raiz(siguiente_token)
        
        return (es_numero_o_variable and (es_funcion_o_raiz or es_apertura_parentesis or es_numero_o_variable_sig)) or \
               (es_cierre_parentesis and (es_numero_o_variable_sig or es_apertura_parentesis or es_funcion_o_raiz)) or \
               (token == '^' and es_raiz_sig)
    
    def precedencia(self, operador: str) -> int:
        if self.es_operador_relacional(operador):
            return 1
        elif operador in ['+', '-']:
            return 2
        elif operador in ['*', '/', '×', '÷']:
            return 3
        elif operador in ['^']:
            return 4
        elif self.es_potencia_raiz(operador) or self.es_funcion(operador):
            return 5
        return 0
    
    def tokenizar_complejo(self, expresion: str) -> List[str]:
        expresion = expresion.replace(' ', '')
        patrones = [
            r'(\b(sin|cos|tan|log|ln|sqrt)\b)',
            r'([+\-*/×÷^])',
            r'(\d+\.?\d*)',
            r'([a-zA-Z])',
            r'(\(|\))',
            r'([≠=<>≤≥])',
            r'(√|∛|∜)',
        ]
        patron_completo = '|'.join(p for p in patrones)
        tokens = re.findall(patron_completo, expresion)
        
        # Filtramos los grupos vacíos que re.findall devuelve para cada grupo capturado
        tokens_filtrados = [token for grupo in tokens for token in grupo if token]
        
        # Insertar multiplicaciones implícitas
        tokens_con_implictos = []
        i = 0
        while i < len(tokens_filtrados):
            token_actual = tokens_filtrados[i]
            tokens_con_implictos.append(token_actual)
            
            # Verificar si hay multiplicación implícita con el siguiente token
            if i < len(tokens_filtrados) - 1:
                token_siguiente = tokens_filtrados[i + 1]
                if self.es_operador_implicito(token_actual, token_siguiente):
                    tokens_con_implictos.append('*')  # Insertar multiplicación implícita
            
            i += 1
        
        return tokens_con_implictos

    def construir_arbol_complejo(self, expresion: str):
        try:
            tokens = self.tokenizar_complejo(expresion)
            print(f"Tokens procesados: {tokens}")  # Debug
            
            pila_operadores = []
            pila_operandos = []
            
            i = 0
            while i < len(tokens):
                token = tokens[i]
                
                if re.match(r'[\d.]+|\b\w\b', token):
                    pila_operandos.append(Nodo(token))
                
                elif token == '(':
                    pila_operadores.append(Nodo(token))
                
                elif token == ')':
                    while pila_operadores and pila_operadores[-1].valor != '(':
                        self.aplicar_operador(pila_operadores, pila_operandos)
                    if pila_operadores: 
                        pila_operadores.pop()
                
                else:
                    while (pila_operadores and pila_operadores[-1].valor != '(' and
                           self.precedencia(pila_operadores[-1].valor) >= self.precedencia(token)):
                        self.aplicar_operador(pila_operadores, pila_operandos)
                    pila_operadores.append(Nodo(token))
                
                i += 1
            
            while pila_operadores:
                self.aplicar_operador(pila_operadores, pila_operandos)
            
            # Nueva lógica para aplanar el árbol y agrupar operaciones idénticas
            if len(pila_operandos) == 1:
                self.raiz = pila_operandos[0]
                self._aplanar_arbol(self.raiz)
            else:
                self.raiz = None # No se pudo construir
            
            self._asignar_ids()
            
        except Exception as e:
            raise Exception(f"Error al construir el árbol: {str(e)}")

    def _aplanar_arbol(self, nodo: Nodo):
        """Transforma un árbol binario de la misma operación en un árbol n-ario"""
        if nodo is None or nodo.es_hoja():
            return
        
        # Aplanar subárboles primero
        for hijo in nodo.hijos:
            self._aplanar_arbol(hijo)

        # Verificar si el nodo es un operador y tiene hijos del mismo tipo
        if self.es_operador(nodo.valor) and len(nodo.hijos) == 2:
            hijo_izq = nodo.hijos[0]
            if not hijo_izq.es_hoja() and hijo_izq.valor == nodo.valor:
                # Mover los nietos al nodo actual
                nuevos_hijos = hijo_izq.hijos + [nodo.hijos[1]]
                nodo.hijos = nuevos_hijos
                self._aplanar_arbol(nodo) # Re-verificar el nodo por si hay más para aplanar
            
    def _asignar_ids(self, nodo: Optional[Nodo] = None):
        if nodo is None:
            nodo = self.raiz
            self.contador_id = 0
        
        if nodo is None:
            return
        
        nodo.id = self.contador_id
        self.contador_id += 1
        
        for hijo in nodo.hijos:
            self._asignar_ids(hijo)

    def aplicar_operador(self, pila_operadores: List[Nodo], pila_operandos: List[Nodo]):
        if not pila_operadores: 
            return
        
        operador = pila_operadores.pop()
        
        # Manejo de operadores unarios (funciones, potencias, raíces)
        if self.es_funcion(operador.valor) or self.es_potencia_raiz(operador.valor):
            if pila_operandos: 
                operador.hijos.append(pila_operandos.pop())
            else:
                raise IndexError("Operador unario sin operando.")
        
        # Manejo de operadores binarios
        elif len(pila_operandos) >= 2:
            operador.hijos.append(pila_operandos.pop()) # Se añade el derecho primero
            operador.hijos.append(pila_operandos.pop()) # Se añade el izquierdo después
            operador.hijos.reverse() # Invertimos para que el orden sea correcto
        else:
            raise IndexError("Expresión mal formada, no hay suficientes operandos.")

        pila_operandos.append(operador)

    def generar_grafico_mejorado(self) -> Figure:
        if self.raiz is None:
            fig, ax = plt.subplots(figsize=(10, 6))
            ax.text(0.5, 0.5, 'Ingrese una expresión matemática', 
                   ha='center', va='center', fontsize=16, color='gray')
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)
            ax.axis('off')
            return fig
        
        G = nx.DiGraph()
        posiciones = {}
        colores_nodos = []
        
        tamanos_nodos = []
        etiquetas = {}
        
        def agregar_nodo(nodo: Nodo, x: float, y: float, nivel: int, ancho_disponible: float):
            if nodo is None:
                return x, 0
            
            posiciones[nodo.id] = (x + ancho_disponible / 2, y)
            
            if nodo.es_hoja():
                colores_nodos.append('#90EE90')
                tamanos_nodos.append(800)
            elif self.es_operador(nodo.valor) or self.es_operador_relacional(nodo.valor):
                colores_nodos.append('#FFB6C1')
                tamanos_nodos.append(1000)
            elif self.es_funcion(nodo.valor) or self.es_potencia_raiz(nodo.valor):
                colores_nodos.append('#ADD8E6')
                tamanos_nodos.append(1000)
            else:
                colores_nodos.append('#FFFACD')
                tamanos_nodos.append(800)
            
            etiquetas[nodo.id] = nodo.valor
            
            if not nodo.es_hoja():
                ancho_hijo = ancho_disponible / len(nodo.hijos)
                x_hijo_actual = x
                for hijo in nodo.hijos:
                    x_hijo_final, _ = agregar_nodo(hijo, x_hijo_actual, y - 1.5, nivel + 1, ancho_hijo)
                    G.add_edge(nodo.id, hijo.id)
                    x_hijo_actual += ancho_hijo
            
            return x, ancho_disponible
        
        # Dibuja el árbol
        agregar_nodo(self.raiz, 0, 0, 0, 10)
        
        fig, ax = plt.subplots(figsize=(14, 8))
        fig.patch.set_facecolor('white')
        ax.set_facecolor('white')
        
        nx.draw_networkx_nodes(
            G, posiciones, 
            node_size=tamanos_nodos,
            node_color=colores_nodos,
            alpha=0.9,
            ax=ax,
            linewidths=2,
            edgecolors='black'
        )
        
        nx.draw_networkx_edges(
            G, posiciones,
            edge_color='gray',
            arrows=True,
            arrowsize=25,
            arrowstyle='->',
            width=2,
            ax=ax,
            connectionstyle="arc3,rad=0.1"
        )
        
        nx.draw_networkx_labels(
            G, posiciones, 
            etiquetas, 
            font_size=11,
            font_weight='bold',
            font_family='Arial',
            ax=ax
        )
        
        ax.set_title(f'Árbol de Expresión: {self._expresion_simplificada()}', 
                    fontsize=14, fontweight='bold', pad=20, color='black')
        ax.axis('off')
        
        plt.tight_layout()
        
        return fig

    def _expresion_simplificada(self) -> str:
        if self.raiz is None:
            return ""
        
        expresion = self._expresion_recursiva(self.raiz)
        if len(expresion) > 50:
            return expresion[:47] + "..."
        return expresion

    def _expresion_recursiva(self, nodo: Nodo) -> str:
        if nodo is None:
            return ""
        
        if nodo.es_hoja():
            return nodo.valor
        
        sub_expresiones = [self._expresion_recursiva(hijo) for hijo in nodo.hijos]
        
        # Manejo de operadores n-arios
        if self.es_operador(nodo.valor) or self.es_operador_relacional(nodo.valor):
            return f"({nodo.valor} {' '.join(sub_expresiones)})"
        
        # Manejo de funciones
        elif self.es_funcion(nodo.valor) or self.es_potencia_raiz(nodo.valor):
            return f"{nodo.valor}({','.join(sub_expresiones)})"
        
        return f"{nodo.valor}({','.join(sub_expresiones)})"

class VisualizadorArbolMinimal:
    """Interfaz minimalista centrada en la visualización gráfica"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Visualizador de Árbol de Expresiones")
        self.root.geometry("1200x800")
        self.root.configure(bg='white')
        
        self.arbol = ArbolExpresion()
        self.expresion_actual = tk.StringVar()
        self.figura_actual = None
        self.canvas_actual = None
        
        self.configurar_estilo()
        self.crear_interfaz()
        
    def configurar_estilo(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure('TFrame', background='white')
        style.configure('TLabel', background='white', foreground='black', font=('Arial', 10))
        style.configure('TButton', font=('Arial', 10), padding=8)
        style.configure('TEntry', font=('Arial', 12), padding=8)
        style.configure('Title.TLabel', font=('Arial', 18, 'bold'))
        
    def crear_interfaz(self):
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = ttk.Label(header_frame, text="🌳 Árbol de Expresiones Matemáticas", 
                               style='Title.TLabel')
        title_label.pack()
        
        input_frame = ttk.Frame(main_frame)
        input_frame.pack(fill=tk.X, pady=(0, 15))
        
        entry_container = ttk.Frame(input_frame)
        entry_container.pack(expand=True)
        
        ttk.Label(entry_container, text="Expresión matemática:", 
                 font=('Arial', 11)).pack(pady=(0, 5))
        
        entry_btn_frame = ttk.Frame(entry_container)
        entry_btn_frame.pack()
        
        self.entry_expresion = ttk.Entry(entry_btn_frame, textvariable=self.expresion_actual, 
                                        font=('Arial', 14), width=50)
        self.entry_expresion.pack(side=tk.LEFT, padx=(0, 10))
        self.entry_expresion.bind('<Return>', lambda e: self.procesar_expresion())
        self.entry_expresion.focus()
        
        ttk.Button(entry_btn_frame, text="Generar Árbol", 
                  command=self.procesar_expresion).pack(side=tk.LEFT)
        
        self.crear_ejemplos_mejorados(main_frame)
        
        graph_frame = ttk.Frame(main_frame)
        graph_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 0))
        
        self.graph_container = ttk.Frame(graph_frame, style='TFrame')
        self.graph_container.pack(fill=tk.BOTH, expand=True)
        
        self.mostrar_estado_inicial()
    
    def crear_ejemplos_mejorados(self, parent):
        ejemplos_frame = ttk.Frame(parent)
        ejemplos_frame.pack(fill=tk.X, pady=(0, 10))
        
        ejemplos = [
            "7 + 3 + 9",
            "a + b * c",
            "(a + b) / (c - d)",
            "(x/y + 1) / (y + 1/x)",
            "(7+5)*(3/8^9)-7√6*2",  # Nuevos ejemplos
            "7+2*11√3-1+2^2√8*3"
        ]
        
        examples_label = ttk.Label(ejemplos_frame, text="Ejemplos rápidos:", 
                                  font=('Arial', 10))
        examples_label.pack(anchor=tk.W, pady=(0, 5))
        
        examples_btn_frame = ttk.Frame(ejemplos_frame)
        examples_btn_frame.pack(fill=tk.X)
        
        for ejemplo in ejemplos:
            btn = ttk.Button(examples_btn_frame, text=ejemplo, 
                            command=lambda e=ejemplo: self.cargar_ejemplo(e))
            btn.pack(side=tk.LEFT, padx=(0, 5))
    
    def cargar_ejemplo(self, ejemplo):
        self.expresion_actual.set(ejemplo)
        self.procesar_expresion()
    
    def procesar_expresion(self):
        expresion = self.expresion_actual.get().strip()
        
        if not expresion:
            messagebox.showwarning("Advertencia", "Por favor, ingrese una expresión matemática.")
            return
        
        try:
            self.limpiar_grafico()
            
            self.arbol.construir_arbol_complejo(expresion)
            
            if self.arbol.raiz is None:
                messagebox.showerror("Error", "No se pudo construir el árbol para la expresión.")
                return
            
            self.mostrar_grafico()
            
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo procesar la expresión:\n{str(e)}")
    
    def mostrar_grafico(self):
        try:
            fig = self.arbol.generar_grafico_mejorado()
            self.figura_actual = fig
            
            if self.canvas_actual:
                self.canvas_actual.get_tk_widget().destroy()
            
            self.canvas_actual = FigureCanvasTkAgg(fig, self.graph_container)
            self.canvas_actual.draw()
            self.canvas_actual.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo generar el gráfico:\n{str(e)}")
    
    def mostrar_estado_inicial(self):
        fig, ax = plt.subplots(figsize=(10, 6))
        fig.patch.set_facecolor('white')
        ax.set_facecolor('white')
        
        ax.text(0.5, 0.5, 'Ingrese una expresión matemática\nen el campo superior\n\ny haga clic en "Generar Árbol"', 
               ha='center', va='center', fontsize=16, color='gray', 
               bbox=dict(boxstyle="round,pad=0.3", facecolor='lightgray', alpha=0.3))
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis('off')
        
        self.figura_actual = fig
        self.canvas_actual = FigureCanvasTkAgg(fig, self.graph_container)
        self.canvas_actual.draw()
        self.canvas_actual.get_tk_widget().pack(fill=tk.BOTH, expand=True)
    
    def limpiar_grafico(self):
        if self.canvas_actual:
            self.canvas_actual.get_tk_widget().destroy()
            self.canvas_actual = None
        if self.figura_actual:
            plt.close(self.figura_actual)
            self.figura_actual = None

def main():
    try:
        plt.rcParams['figure.facecolor'] = 'white'
        plt.rcParams['axes.facecolor'] = 'white'
        
        root = tk.Tk()
        app = VisualizadorArbolMinimal(root)
        root.mainloop()
    except Exception as e:
        print(f"Error al iniciar la aplicación: {e}")

if __name__ == "__main__":
    main()