import FreeSimpleGUI as sg


def should_close(event):
    return event in (sg.WIN_CLOSED, "Exit")
