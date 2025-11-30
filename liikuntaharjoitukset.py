# Teemu Keränen
import tkinter as tk
from tkinter import messagebox
import os

# Harjoituksen tallennus tiedostoon toiminto
def tallenna_tiedostoon():
    paivamaara = entry_paivamaara.get()
    harjoitus = entry_harjoitus.get()
    kesto = entry_kesto.get()

    if not paivamaara or not harjoitus or not kesto:
        messagebox.showwarning("Virhe", "Täytä kaikki kentät!")
        return

    with open("harjoitukset.txt", "a") as tiedosto:
        tiedosto.write(f"{paivamaara};{harjoitus};{kesto}\n")

    messagebox.showinfo("Tallennettu", "Harjoitus tallennettu onnistuneesti!")

    entry_paivamaara.delete(0, tk.END)
    entry_harjoitus.delete(0, tk.END)
    entry_kesto.delete(0, tk.END)
    lue_tiedostosta()

# Tiedoston luku toiminto listboxiin
def lue_tiedostosta():
    listbox.delete(0, tk.END)
    if not os.path.exists("harjoitukset.txt"):
        return
    try:
        with open("harjoitukset.txt", "r") as tiedosto:
            for rivi in tiedosto:
                listbox.insert(tk.END, rivi.strip())
    except Exception as e:
        messagebox.showwarning("Virhe", f"Tiedoston lukeminen epäonnistui: {e}")

# Harjoituksen poisto toiminto
def poista_valittu():
    valittu = listbox.curselection()
    if not valittu:
        messagebox.showwarning("Virhe", "Valitse ensin harjoitus!")
        return
    indeksi = valittu[0]
    rivi_poistettava = listbox.get(indeksi)
    listbox.delete(indeksi)

    with open("harjoitukset.txt", "r") as tiedosto:
        rivit = tiedosto.readlines()
    with open("harjoitukset.txt", "w") as tiedosto:
        for rivi in rivit:
            if rivi.strip() != rivi_poistettava:
                tiedosto.write(rivi)

# Harjoituksen muokkaus toiminto
def muokkaa_valittu():
    valittu = listbox.curselection()
    if not valittu:
        messagebox.showwarning("Virhe", "Valitse ensin harjoitus!")
        return
    indeksi = valittu[0]
    rivi_muokattava = listbox.get(indeksi)
    paivamaara, harjoitus, kesto = rivi_muokattava.split(";")
    entry_paivamaara.delete(0, tk.END)
    entry_harjoitus.delete(0, tk.END)
    entry_kesto.delete(0, tk.END)
    entry_paivamaara.insert(0, paivamaara)
    entry_harjoitus.insert(0, harjoitus)
    entry_kesto.insert(0, kesto)
    poista_valittu()

# Pääikkuna
root = tk.Tk()
root.title("Harjoitusten tallennus")
root.geometry("300x350")

# Labellit
tk.Label(root, text="Päivämäärä:").grid(row=0, column=0, padx=5, pady=5)
tk.Label(root, text="Harjoitus:").grid(row=1, column=0, padx=5, pady=5)
tk.Label(root, text="Kesto (min):").grid(row=2, column=0, padx=5, pady=5)

# Entryt
entry_paivamaara = tk.Entry(root)
entry_harjoitus = tk.Entry(root)
entry_kesto = tk.Entry(root)

entry_paivamaara.grid(row=0, column=1, padx=5, pady=5)
entry_harjoitus.grid(row=1, column=1, padx=5, pady=5)
entry_kesto.grid(row=2, column=1, padx=5, pady=5)

# Nappi tallennukselle
tk.Button(root, text="Tallenna", command=tallenna_tiedostoon).grid(row=3, column=0, columnspan=2, pady=5)

# Listbox tallennetuille tiedoille
listbox = tk.Listbox(root, width=40, height=10)
listbox.grid(row=4, column=0, columnspan=2, padx=5, pady=5)

# Napit poistamiselle ja muokkaamiselle
tk.Button(root, text="Poista valittu", command=poista_valittu).grid(row=5, column=0, padx=5, pady=5)
tk.Button(root, text="Muokkaa valittu", command=muokkaa_valittu).grid(row=5, column=1, padx=5, pady=5)

# Luetaan tallennetut tiedot ohjelman käynnistyessä
lue_tiedostosta()

root.mainloop()