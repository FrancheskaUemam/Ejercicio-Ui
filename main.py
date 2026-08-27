import sys
from PySide6.QtWidgets import QApplication, QMessageBox, QPushButton
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile

app = QApplication(sys.argv)

# Cargar el archivo de Qt Designer
archivo = QFile("Ejercicio.ui")
archivo.open(QFile.ReadOnly)

loader = QUiLoader()
ventana = loader.load(archivo)

archivo.close()


# Buscar el botón que dice "enviar"
botones = ventana.findChildren(QPushButton)

for boton in botones:
    if boton.text().lower() == "enviar":
        
        def enviar():
            QMessageBox.information(
                ventana,
                "Mensaje",
                "hola que haces bro"
            )
        
        boton.clicked.connect(enviar)


ventana.show()

sys.exit(app.exec())