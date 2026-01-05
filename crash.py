# open_tabs.py
import webbrowser
import time

url = "https://www.chatgpt.com"
max_tabs = 10000000000000      # change cette valeur pour limiter
delay_seconds = 0.0000001 # délai entre chaque ouverture


def main():
    for i in range(1, max_tabs + 1):
        print(f"Ouverture onglet {i}/{max_tabs}")
        webbrowser.open_new_tab(url)
        time.sleep(delay_seconds)
    print("Terminé.")

if __name__ == "__main__":
    main()
