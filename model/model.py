from database.dao import DAO
import networkx as nx
import matplotlib.pyplot as plt
import flet as ft


class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

        self.bonifici = None
        self.filiali = None
        self.banche = None

        self.collegamenti = {}
        self.importo_medio = {}
        self.importo_medio_filtrato = {}

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()

        if self.bonifici is None:
            self.bonifici = DAO.get_bonifici()
        if self.filiali is None:
            self.filiali = DAO.get_filiali()
        if self.banche is None:
            self.banche = DAO.get_banche()

        # condividono le stesse chiavi filiale.id
        self.collegamenti = {}
        self.importo_medio = {}
        self.importo_medio_filtrato = {}

        # riempiamo diz self.collegamenti[set(id_1, id_2)] = set(imp1, imp2, imp3, ...)
        for key in self.bonifici:
            bonifico = self.bonifici[key]
            coppia = tuple(sorted([bonifico.id_filiale_origine, bonifico.id_filiale_destinazione]))
            if coppia in self.collegamenti:
                self.collegamenti[coppia].add(bonifico.importo)
            else:
                self.collegamenti[coppia] = set()
                self.collegamenti[coppia].add(bonifico.importo)

        # riempiamo diz self.importo_medio[set(id_1, id_2)] = importo_medio
        for key_coppia in self.collegamenti:
            tot = 0
            for n in self.collegamenti[key_coppia]:
                n = abs(n)
                tot += n
            importo_medio = tot/len(self.collegamenti[key_coppia])
            #print(importo_medio)
            self.importo_medio[key_coppia] = round(importo_medio, 2)

        id_to_codice = {}
        for fil in self.filiali.values():
            id_to_codice[fil.id] = fil.codice

        # per ciascun id filiale in collegamenti crea nodo se non già esistente con codice filiale
        for coll in self.importo_medio:
            #aggiungi a grapho solo nodi con peso >= a soglia
            if self.importo_medio[coll] >= threshold:
                self.importo_medio_filtrato[coll] = self.importo_medio[coll]
                #print(self.importo_medio[coll])
                nodi = []

                # usiamo codice_filiale invece di id_numerico
                for id_filiale in coll:
                    codice_filiale = id_to_codice.get(id_filiale)

                    # se troviamo corrisopndenza creiamo nuovo nodo, SE VOLESSIMO SOLO ID BASTA CANCELLARE QUESTA PARTE DI CODICE
                    if codice_filiale:
                        nodi.append(codice_filiale)
                        if codice_filiale not in self.G:
                            self.G.add_node(codice_filiale)

                # aggiunti i due nodi al grafo aggiungiamo anche arco
                u = nodi[0]
                v = nodi[1]
                self.G.add_edge(u,v,peso = self.importo_medio[coll])

        print(self.G)
        #nx.draw(self.G, with_labels=True)
        #plt.show()
        self.costruisci_finestra_grafica()
        return self.G


    def costruisci_finestra_grafica(self):
        # 1. Definiamo la dimensione della finestra di disegno
        plt.figure(figsize=(12, 8))

        # 2. Calcoliamo un layout per distribuire i nodi nello spazio (per esempio spring_layout)
        # seed=42 serve a mantenere la stessa disposizione dei nodi a ogni esecuzione
        # k controlla la distanza ottimale tra i nodi
        pos = nx.spring_layout(self.G, seed=42, k=0.9)

        # 3. Disegniamo separatamente nodi, archi ed etichette
        nx.draw_networkx_nodes(self.G, pos, node_size=700, node_color='skyblue')
        nx.draw_networkx_edges(self.G, pos, width=1.5, edge_color='gray')
        nx.draw_networkx_labels(self.G, pos, font_size=10, font_weight='bold')

        # 4. Estraiamo i pesi degli archi e li formattiamo a 2 decimali
        edge_labels = nx.get_edge_attributes(self.G, 'peso')
        formatted_edge_labels = {edge: f"{peso:.2f}€" for edge, peso in edge_labels.items()}

        # 5. Disegniamo le etichette con i pesi sopra gli archi
        nx.draw_networkx_edge_labels(self.G, pos, edge_labels=formatted_edge_labels, font_size=8)

        # 6. Puliamo la visualizzazione e mostriamo il grafico
        plt.title("Grafo Collegamenti Filiali (Importo Medio)", fontsize=14)
        plt.axis('off')  # Rimuove gli assi cartesiani di sfondo
        plt.tight_layout()
        plt.show()

        return self.G



    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)

        [nome1 (provincia1) -> nome2 (provincia2)] -- ................................ € importo_medio
        [Filiale di Milano (MI) -> Filiale d Trieste (TS)] -- Importo medio per bonifico: € 400.00
        """
        all_info = []
        for coppia in self.importo_medio_filtrato:
            info = []
            for id_fil in coppia:
                #filiali[filiale.id] = filiale
                nome = self.filiali[id_fil].nome
                provincia = self.filiali[id_fil].provincia
                info.append(nome)
                info.append(provincia)
            info.append(self.importo_medio[coppia])
            all_info.append(info)
        return all_info

        # data=True fa in modo di restituire anche gli attributi (es. 'peso')
        #return self.G.edges(data=True)
