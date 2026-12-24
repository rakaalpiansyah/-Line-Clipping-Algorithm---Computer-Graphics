import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from main import ClippingApp


class RenderTests(unittest.TestCase):
    def test_png_export_without_window(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(plt, "show") as show:
            target = Path(folder) / "contoh hasil.png"
            ClippingApp().render(output=target)
            show.assert_not_called()
            self.assertGreater(plt.imread(target).std(), 0)
            self.assertEqual(plt.get_fignums(), [])

    def test_default_opens_both_plots(self):
        with patch.object(plt, "show") as show:
            ClippingApp().render()
            show.assert_called_once()
            self.assertEqual(len(plt.gcf().axes), 2)
            plt.close("all")
