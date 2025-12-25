import FreeSimpleGUI as sg


def build_main_layout():
    file_label = sg.Text("Select files:")
    file_input = sg.Input(key="files")
    file_browse = sg.FileBrowse(target="files")

    dest_label = sg.Text("Select destination:")
    dest_input = sg.Input(key="dest")
    dest_browse = sg.FolderBrowse(target="dest")

    compress_button = sg.Button("Compress")

    return [
        [file_label, file_input, file_browse],
        [dest_label, dest_input, dest_browse],
        [compress_button],
    ]
