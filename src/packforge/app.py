import FreeSimpleGUI as sg

from packforge.config import APP_TITLE
from packforge.services.compress import compress_files
from packforge.ui.events import should_close
from packforge.ui.layouts import build_main_layout


def run():
    window = sg.Window(APP_TITLE, layout=build_main_layout())

    while True:
        event, values = window.read()
        if should_close(event):
            break
        if event == "Compress":
            compress_files(values.get("files"), values.get("dest"))

    window.close()
