import os
import sys
import webview

def resource_path(relative_path):
    if getattr(sys, 'frozen', False):
        base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    else:
        base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)

def main():
    page = resource_path(os.path.join('windows', 'Liman_Code_Windows.html'))
    if not os.path.isfile(page):
        raise FileNotFoundError('Não foi possível localizar a interface do Liman Code.')
    webview.create_window('Liman Code', url=page, width=1200, height=780, min_size=(900, 600), background_color='#080611')
    webview.start()

if __name__ == '__main__':
    main()
