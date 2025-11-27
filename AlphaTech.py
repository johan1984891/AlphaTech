class Nodo:
    def __init__(self, nombre, categoria):
        self.nombre = nombre
        self.categoria = categoria
    
    def __str__(self):
        return f"{self.nombre} ({self.categoria})"

class Arista:
    def __init__(self, origen, destino, dirigida, longitud, congestion, tipo, activa=True):
        self.origen = origen
        self.destino = destino
        self.dirigida = dirigida
        self.longitud = longitud
        self.congestion = congestion  # "alta", "media", "baja"
        self.tipo = tipo  # "peatonal", "mixto", "bicicletas"
        self.activa = activa
    
    def __str__(self):
        direccion = "→" if self.dirigida else "↔"
        estado = " [CERRADA]" if not self.activa else ""
        return f"{self.origen.nombre} {direccion} {self.destino.nombre} - {self.longitud}m - {self.congestion} - {self.tipo}{estado}"

class GrafoCampus:
    def __init__(self):
        self.nodos = []
        self.aristas = []
    
    def agregar_nodo(self, nodo):
        self.nodos.append(nodo)
    
    def agregar_arista(self, arista):
        self.aristas.append(arista)
    
    def mostrar_grafo(self):
        print("=== MAPA DEL CAMPUS ALPHATECH ===")
        print("\nNODOS:")
        for nodo in self.nodos:
            print(f"  - {nodo}")
        
        print("\nARISTAS (CAMINOS):")
        for arista in self.aristas:
            print(f"  - {arista}")
    
    def encontrar_trayectos(self, inicio, fin, evitar_congestion=False):
        print(f"\nBuscando trayectos de {inicio.nombre} a {fin.nombre}")
        
        trayectos = []
        self._buscar_trayectos(inicio, fin, [], trayectos, evitar_congestion)
        
        if trayectos:
            print(f"Se encontraron {len(trayectos)} trayectos posibles:")
            for i, trayecto in enumerate(trayectos, 1):
                distancia = sum(arista.longitud for arista in trayecto)
                print(f"\nTrayecto {i} ({distancia}m):")
                for arista in trayecto:
                    print(f"   {arista}")
        else:
            print("No se encontraron trayectos posibles")
        
        return trayectos
    
    def _buscar_trayectos(self, actual, fin, camino_actual, trayectos, evitar_congestion):
        # Si llegamos al destino, guardar el trayecto
        if actual == fin:
            trayectos.append(camino_actual.copy())
            return
        
        # Buscar aristas salientes
        for arista in self.aristas:
            if not arista.activa:  # Saltar caminos cerrados
                continue
            
            if evitar_congestion and arista.congestion == "alta":
                continue
            
            # Para aristas dirigidas
            if arista.dirigida and arista.origen == actual:
                if arista.destino not in [arista.origen for arista in camino_actual]:  # Evitar ciclos
                    camino_actual.append(arista)
                    self._buscar_trayectos(arista.destino, fin, camino_actual, trayectos, evitar_congestion)
                    camino_actual.pop()
            
            # Para aristas bidireccionales
            elif not arista.dirigida:
                if arista.origen == actual and arista.destino not in [arista.origen for arista in camino_actual]:
                    camino_actual.append(arista)
                    self._buscar_trayectos(arista.destino, fin, camino_actual, trayectos, evitar_congestion)
                    camino_actual.pop()
                elif arista.destino == actual and arista.origen not in [arista.origen for arista in camino_actual]:
                    camino_actual.append(arista)
                    self._buscar_trayectos(arista.origen, fin, camino_actual, trayectos, evitar_congestion)
                    camino_actual.pop()

# Crear el grafo del campus
campus = GrafoCampus()

# Crear nodos obligatorios
aulas = Nodo("Edificio de Aulas", "aulas")
biblioteca = Nodo("Biblioteca Central", "biblioteca")
lab_software = Nodo("Laboratorio de Software", "laboratorio")
cafeteria = Nodo("Cafetería Principal", "cafeteria")
administracion = Nodo("Administración", "administracion")

# Crear nodos adicionales
parqueadero = Nodo("Parqueadero Norte", "parqueadero")
auditorio = Nodo("Auditorio", "auditorio")
zona_verde = Nodo("Jardín Botánico", "zona_verde")

# Agregar nodos al grafo
for nodo in [aulas, biblioteca, lab_software, cafeteria, administracion, parqueadero, auditorio, zona_verde]:
    campus.agregar_nodo(nodo)

# Crear aristas (caminos) - Mínimo 12 aristas
campus.agregar_arista(Arista(aulas, biblioteca, False, 150, "media", "peatonal"))
campus.agregar_arista(Arista(biblioteca, lab_software, False, 200, "alta", "mixto"))
campus.agregar_arista(Arista(lab_software, cafeteria, True, 100, "baja", "peatonal"))
campus.agregar_arista(Arista(cafeteria, administracion, False, 180, "media", "mixto"))
campus.agregar_arista(Arista(administracion, aulas, True, 120, "alta", "peatonal"))

# Aristas adicionales para cumplir requisitos
campus.agregar_arista(Arista(aulas, parqueadero, False, 300, "baja", "mixto"))
campus.agregar_arista(Arista(parqueadero, auditorio, True, 80, "media", "bicicletas"))
campus.agregar_arista(Arista(auditorio, zona_verde, False, 150, "baja", "peatonal"))
campus.agregar_arista(Arista(zona_verde, biblioteca, False, 220, "media", "peatonal"))
campus.agregar_arista(Arista(lab_software, auditorio, True, 90, "alta", "mixto"))
campus.agregar_arista(Arista(cafeteria, zona_verde, False, 110, "baja", "bicicletas"))

# 2 aristas cerradas temporalmente
campus.agregar_arista(Arista(administracion, parqueadero, False, 250, "media", "mixto", False))
campus.agregar_arista(Arista(aulas, auditorio, True, 170, "alta", "peatonal", False))

# Mostrar el grafo completo
campus.mostrar_grafo()

# Ejemplos de búsqueda de trayectos
print("\n" + "="*50)
print("EJEMPLOS DE BÚSQUEDA DE TRAYECTOS")
print("="*50)

# Trayecto normal
campus.encontrar_trayectos(aulas, biblioteca)

# Trayecto evitando congestión
print("\n" + "="*50)
campus.encontrar_trayectos(aulas, biblioteca, evitar_congestion=True)

# Trayecto más complejo
print("\n" + "="*50)
campus.encontrar_trayectos(parqueadero, cafeteria)

# Intentar trayecto con caminos cerrados
print("\n" + "="*50)
campus.encontrar_trayectos(administracion, parqueadero)