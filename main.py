import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QGridLayout, \
    QMessageBox, QScrollArea, QDesktopWidget
from physics.kinematics import Kinematics
from physics.plotter import Plotter

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kinematic Calculator")
        self.setGeometry(200,150,1050,850)
        self.center()
        self.kinematics = Kinematics()
        self.init_ui()

    def init_ui(self):
        self.inputs = {}
        grid = QGridLayout()
        labels = ["x","x0","v","v0","a","t"]

        for i,label in enumerate(labels):
            lbl = QLabel(label+":")
            inp = QLineEdit()
            inp.setPlaceholderText("Enter value or leave blank")
            self.inputs[label] = inp
            grid.addWidget(lbl,i,0)
            grid.addWidget(inp,i,1)

        self.calc_btn = QPushButton("Calculate & Plot")
        self.calc_btn.clicked.connect(self.calculate)

        self.result_label = QLabel("")
        self.result_label.setStyleSheet("font-size:14px;")

        self.plot_area = QScrollArea()
        self.plot_area.setWidgetResizable(True)

        layout = QVBoxLayout()
        layout.addLayout(grid)
        layout.addWidget(self.calc_btn)
        layout.addWidget(QLabel("Results:"))
        layout.addWidget(self.result_label)
        layout.addWidget(QLabel("Graph:"))
        layout.addWidget(self.plot_area)
        self.setLayout(layout)

    def calculate(self):
        values = {k:v.text() for k,v in self.inputs.items()}

        if all(v in [None,'',' '] for v in values.values()):
            QMessageBox.warning(self,"Warning","Please enter at least one value.")
            return

        result, unknowns = self.kinematics.calculate(values)

        text = ""
        for k,val in result.items():
            if val is not None:
                text += f"{k} = {val:.3f}\n"
            else:
                text += f"{k} = could not calculate\n"

        self.result_label.setText(text if text else "No results found.")

        plot_widget = Plotter(result,parent=self.plot_area)
        self.plot_area.setWidget(plot_widget)

    def center(self):
        qr = self.frameGeometry()
        cp = QDesktopWidget().availableGeometry().center()
        qr.moveCenter(cp)
        self.move(qr.topLeft())

if __name__=="__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
