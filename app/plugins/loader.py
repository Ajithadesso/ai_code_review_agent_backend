from pathlib import Path
import importlib

def load_plugins():
    plugin_folder = Path(__file__).parent
    plugin_files = list(plugin_folder.glob("*_tool.py"))

    if not plugin_files:
        print("[plugins] No plugins found in", plugin_folder)

    for file in plugin_files:
        module_name = f"app.plugins.{file.stem}"
        importlib.import_module(module_name)
        print("[plugins] Imported plugin:", module_name)
