import matplotlib.pyplot as plt

class LangtonLoopView:
    def __init__(self, automaton):
        self.automaton = automaton
        self.running = False

        self.fig, self.ax = plt.subplots()
        self.im = self.ax.imshow(
            self.automaton.grid,
            interpolation="nearest",
            cmap="viridis"  # ou 'tab20', 'plasma', 'nipy_spectral'
        )

        self.ax.set_title("Langton's Loop — [Espace]=Next  [r]=Run/Pause  [q]=Quit")
        self.ax.set_xticks([]); self.ax.set_yticks([])

        self.fig.canvas.mpl_connect("key_press_event", self.on_key)
        plt.show()

    def on_key(self, event):
        if event.key == " ":  # espace → étape suivante
            self.automaton.step()
            self.update()
        elif event.key == "r":  # run/pause
            self.running = not self.running
            if self.running:
                self.run_loop()
        elif event.key == "p":  # +10 étapes
            for _ in range(10):
                self.automaton.step()
            self.update()
        elif event.key == "q":  # quitter
            plt.close(self.fig)

    def run_loop(self):
        while self.running and plt.fignum_exists(self.fig.number):
            self.automaton.step()
            self.update()
            plt.pause(0.05)  # vitesse d’avancement (0.05 = 20 fps)

    def update(self):
        self.im.set_data(self.automaton.grid)
        # self.ax.set_title(f"Langton's Loop — Step {self.automaton.generation}")
        self.fig.suptitle("[Espace]=Next   [p]=+10   [r]=Run/Pause   [q]=Quit", fontsize=9, y=0.98)
        self.ax.set_title(f"Langton's Loop — Génération 3")
        self.fig.canvas.draw_idle()


