import importlib.util
from unittest import main as unittest_main

import medical_data_visualizer


medical_data_visualizer.draw_cat_plot()
medical_data_visualizer.draw_heat_map()

if importlib.util.find_spec("test_module") is not None:
    unittest_main(module="test_module", exit=False)
else:
    print("Generated catplot.png and heatmap.png.")
    print("Add test_module.py to this folder to run the unit tests.")
