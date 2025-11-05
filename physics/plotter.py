import numpy as np
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from PyQt5.QtWidgets import QLabel

class Plotter(FigureCanvasQTAgg):
    def __init__(self, values, parent=None):
        self.values = values
        self.figure = Figure(figsize=(5,4))
        super().__init__(self.figure)
        self.setParent(parent)
        self.draw_plot()

    def draw_plot(self):
        x0 = self.values.get('x0')
        v0 = self.values.get('v0')
        a = self.values.get('a')
        t_final = self.values.get('t')

        if None in [x0,v0,a,t_final] or t_final <= 0:
            label = QLabel("Cannot plot: insufficient or invalid data.")
            if self.parent():
                self.parent().setWidget(label)
            return

        t = np.linspace(0, t_final, 200)
        x_data = x0 + v0*t + 0.5*a*t**2
        v_data = v0 + a*t

        self.figure.clear()
        ax = self.figure.add_subplot(111)
        ax.plot(t, x_data, label="Position (x)")
        ax.plot(t, v_data, label="Velocity (v)")
        ax.set_xlabel("Time (t)")
        ax.set_ylabel("Value")
        ax.legend()

        annot = ax.annotate("", xy=(0,0), xytext=(10,10),
                            textcoords="offset points",
                            bbox=dict(boxstyle="round", fc="w"),
                            arrowprops=dict(arrowstyle="->"))
        annot.set_visible(False)

        def hover(event):
            if event.inaxes == ax and event.xdata is not None:
                idx = (np.abs(t - event.xdata)).argmin()
                annot.xy = (t[idx], x_data[idx])
                annot.set_text(f"t={t[idx]:.2f}\nx={x_data[idx]:.2f}\nv={v_data[idx]:.2f}")
                annot.set_visible(True)
                self.draw_idle()
            else:
                annot.set_visible(False)
                self.draw_idle()

        self.figure.canvas.mpl_connect("motion_notify_event", hover)
        self.draw()
