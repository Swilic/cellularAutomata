from cellularAutomata.langton.langtonLoop import LangtonLoop
from cellularAutomata.langton.langtonView import LangtonLoopView

if __name__ == "__main__":
    langton_loop = LangtonLoop(grid_size=100)
    langton_view = LangtonLoopView(langton_loop)
    langton_view.run_loop()
