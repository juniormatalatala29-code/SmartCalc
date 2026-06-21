from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.checkbox import CheckBox
from kivy.uix.popup import Popup
from kivy.core.window import Window

# =============================================
# VOIX (OPTIONNELLE)
# =============================================
VOIX_DISPO = False

try:
    from plyer import tts
    VOIX_DISPO = True
except:
    pass


class SmartCalcInterface(BoxLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.orientation = "vertical"
        self.padding = 10
        self.spacing = 10

        self.historique = []
        self.voix_active = True

        # =============================================
        # ECRAN
        # =============================================
        self.ecran = TextInput(
            text="",
            multiline=False,
            readonly=True,
            halign="right",
            font_size=40,
            size_hint_y=0.2,
            background_color=[0.9, 0.9, 0.9, 1]
        )

        self.add_widget(self.ecran)

        # =============================================
        # BARRE OUTILS
        # =============================================
        toolbar = BoxLayout(
            orientation="horizontal",
            spacing=10,
            size_hint_y=0.1
        )

        btn_hist = Button(
            text="Historique",
            font_size=18
        )

        btn_hist.bind(on_press=self.afficher_historique)
        toolbar.add_widget(btn_hist)

        toolbar.add_widget(Label(
            text="Voix",
            font_size=18
        ))

        self.check_voix = CheckBox(active=True)
        self.check_voix.bind(active=self.on_voix_toggle)

        toolbar.add_widget(self.check_voix)

        self.add_widget(toolbar)

        # =============================================
        # GRILLE CALCULATRICE
        # =============================================
        grille = GridLayout(
            cols=4,
            spacing=5,
            size_hint_y=0.7
        )

        boutons = [
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "0", ".", "C", "+",
            "⌫", "=", "(", ")"
        ]

        for texte in boutons:
            btn = Button(
                text=texte,
                font_size=24
            )

            btn.bind(on_press=self.on_press)
            grille.add_widget(btn)

        self.add_widget(grille)

        Window.bind(on_key_down=self._on_key_down)

    # =============================================
    # GESTION DES BOUTONS
    # =============================================
    def on_press(self, instance):

        texte = instance.text

        if texte == "C":
            self.effacer()

        elif texte == "⌫":
            self.supprimer_dernier()

        elif texte == "=":
            self.calculer()

        else:
            self.ecran.text += texte

    # =============================================
    # EFFACER
    # =============================================
    def effacer(self):
        self.ecran.text = ""
        self.parler("Ecran efface")

    # =============================================
    # SUPPRIMER DERNIER CARACTERE
    # =============================================
    def supprimer_dernier(self):
        self.ecran.text = self.ecran.text[:-1]

    # =============================================
    # CALCUL
    # =============================================
    def calculer(self):

        expr = self.ecran.text.strip()

        if not expr:
            self.parler("Veuillez entrer un calcul")
            return

        try:

            autorises = "0123456789+-*/(). "

            for caractere in expr:
                if caractere not in autorises:
                    raise ValueError("Caractere interdit")

            resultat = eval(expr)

            if isinstance(resultat, float) and resultat.is_integer():
                resultat = int(resultat)

            self.ecran.text = str(resultat)

            self.historique.append(
                f"{expr} = {resultat}"
            )

            if len(self.historique) > 5:
                self.historique.pop(0)

            self.parler(
                f"Le resultat est {resultat}"
            )

        except ZeroDivisionError:
            self.ecran.text = ""
            self.parler(
                "Division par zero impossible"
            )

        except:
            self.ecran.text = ""
            self.parler(
                "Calcul invalide"
            )

    # =============================================
    # HISTORIQUE
    # =============================================
    def afficher_historique(self, instance):

        contenu = BoxLayout(
            orientation="vertical"
        )

        if self.historique:
            texte = "\n".join(
                self.historique[-5:]
            )
        else:
            texte = "Aucun calcul"

        contenu.add_widget(
            Label(
                text=texte,
                font_size=18
            )
        )

        popup = Popup(
            title="Historique",
            content=contenu,
            size_hint=(0.8, 0.5)
        )

        btn_fermer = Button(
            text="Fermer",
            size_hint_y=0.2
        )

        btn_fermer.bind(
            on_press=popup.dismiss
        )

        contenu.add_widget(btn_fermer)

        popup.open()

    # =============================================
    # VOIX
    # =============================================
    def on_voix_toggle(
        self,
        instance,
        valeur
    ):
        self.voix_active = valeur

        if valeur:
            self.parler(
                "Voix activee"
            )

    def parler(self, texte):

        if (
            VOIX_DISPO
            and self.voix_active
        ):
            try:
                tts.speak(texte)
            except:
                pass

    # =============================================
    # CLAVIER
    # =============================================
    def _on_key_down(
        self,
        fenetre,
        key,
        scancode,
        codepoint,
        modifiers
    ):

        if (
            codepoint
            and codepoint in
            "0123456789+-*/()."
        ):
            self.ecran.text += codepoint

        elif key == 13:
            self.calculer()

        elif key == 8:
            self.supprimer_dernier()

        elif key == 27:
            self.effacer()


class SmartCalcApp(App):

    def build(self):
        return SmartCalcInterface()


if __name__ == "__main__":
    SmartCalcApp().run()