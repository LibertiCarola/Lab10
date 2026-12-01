import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
    # 1. CONTROLLO VALORE SOGLIA
        valore_str = self._view.importo_medio_minimo.value

        if not valore_str:
            self._view.show_alert("Inserisci un valore per la soglia!")
            return

        try:
            soglia = float(valore_str)
        except ValueError:
            self._view.show_alert("La soglia deve essere un valore numerico valido!")
            return

    # 2. RIEMPIAMO LA VIEW
        n_filiali = self._model.get_num_edges()
        n_collegamenti = self._model.get_num_edges()
        collegamenti = self._model.get_all_edges()

        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(ft.Text(f'Numero di Filiali: {n_filiali}'),
                                                         ft.Text(f'Numero di Collegamenti: {n_collegamenti}'))



        self._model.costruisci_grafo(soglia)
        self._view.update()
