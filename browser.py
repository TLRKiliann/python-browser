import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QToolBar, QLineEdit, QPushButton
from PyQt5.QtWebEngineWidgets import QWebEngineView

class Browser(QMainWindow):
    def __init__(self):
        super().__init__()

        # Initialiser le moteur de rendu
        self.browser = QWebEngineView()
        self.setCentralWidget(self.browser)

        # Ajouter une barre d'outils
        self.navigation_bar = QToolBar()
        self.addToolBar(self.navigation_bar)

        # Champ de texte pour l'URL
        self.url_bar = QLineEdit()
        self.url_bar.returnPressed.connect(self.navigate_to_url)
        self.navigation_bar.addWidget(self.url_bar)

        # Bouton pour naviguer
        back_button = QPushButton('Retour')
        back_button.clicked.connect(self.browser.back)
        self.navigation_bar.addWidget(back_button)

        # Bar Title
        self.setWindowTitle("Mon Navigateur Web")

        # Ouvrir une page par défaut
        self.browser.setUrl('http://www.google.com')

    def navigate_to_url(self):
        url = self.url_bar.text()
        if not url.startswith('http'):
            url = 'http://' + url
        self.browser.setUrl(url)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Browser()
    window.show()
    sys.exit(app.exec_())
