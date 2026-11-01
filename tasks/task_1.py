"""Unit converter application for converting feet and inches to meters."""

import sys
import FreeSimpleGUI as sg
from converters import convert_to_meters

def build_main_layout() -> list[list[sg.Element]]:
    """Build and return the main layout for the converter window."""
    sg.theme('Dark')

    feet_lable = sg.Text("Enter feet:")
    feet_input = sg.Input("0", key="feet")

    inches_lable = sg.Text("Enter inches:")
    inches_input = sg.Input("0", key="inches")

    convert_button = sg.Button("Convert", key="convert")
    close_button = sg.Button("Close", key="close")
    output_lable = sg.Text("", key="output", text_color="green")

    col1 = sg.Column([[feet_lable], [inches_lable]])
    col2 = sg.Column([[feet_input], [inches_input]])

    return [
        [col1, col2],
        [convert_button, close_button, output_lable]
    ]

def run():
    """Run the converter application."""
    window = sg.Window("Convertor", layout=build_main_layout())

    while True:
        result = window.read()
        if result is None:
            break
        event, values = result
           
        match event:
            case sg.WIN_CLOSED:
                sys.exit()
            case "close":
                sys.exit()
            case "convert":
                try:
                    feet = int(values["feet"])
                    inches = int(values["inches"])
                    meters = convert_to_meters(feet, inches)
                    output_elem = window["output"]
                    if output_elem is not None:
                        output_elem.update(value=f"{meters} meters")
                except ValueError:
                    sg.popup("Please enter valid numbers", title="Error")
    
    window.close()


if __name__ == "__main__":
    run()
