
# 🍸 Cocktail Machine

[![Made with Python](https://img.shields.io/badge/Made%20with-Python-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Arduino Project](https://img.shields.io/badge/Arduino-Project-00979D?logo=arduino&logoColor=white)](https://www.arduino.cc/)

Un piccolo progetto IoT basato su **Arduino UNO** e **Python** per la preparazione automatica di cocktail.  
L’applicazione Python fornisce un’interfaccia grafica semplice (Tkinter) per controllare fino a **3 pompe** e miscelare bevande automaticamente.  

---

## ⚙️ Come funziona

Questo progetto utilizza **pyFirmata2** per comunicare con Arduino:  
- L’Arduino viene caricato con lo sketch **StandardFirmata**, che funge da “ponte” tra il computer e la scheda.  
- Tutta la **logica di funzionamento** (durata delle pompe, GUI, sequenza di miscelazione) è scritta nel **codice Python**.  
- In pratica, l’Arduino **non contiene nessuna logica personalizzata**: esegue semplicemente i comandi digitali inviati via seriale dal programma Python.

🧠 **Python** → elabora, decide e invia i comandi  
⚙️ **Arduino** → attiva le pompe in base ai segnali ricevuti

---

## 🧩 Requisiti

- **Arduino UNO** (o compatibile)  
- **Python 3**  
- Librerie richieste:
  ```bash
  pip install pyfirmata2 future


* **Sketch da caricare su Arduino:**
  In Arduino IDE, apri:
  `File > Examples > Firmata > StandardFirmata`
  e caricalo sulla scheda.

---

## 🚀 Esecuzione

1. Collega l’Arduino via USB.
2. Modifica nel codice Python la porta seriale:

   ```python
   port = 'COM1'  # su Windows
   # oppure '/dev/ttyUSB0' o '/dev/ttyACM0' su Linux/Mac
   ```
3. Avvia lo script Python:

   ```bash
   python cocktail_machine.py
   ```
4. Imposta i tempi di erogazione e premi **Start** per iniziare la preparazione 🍹

---

## 🔌 Schema di collegamento (esempio)

| Pompa   | Pin Arduino | Tipo   |
| :------ | :---------- | :----- |
| Pompa 1 | D5          | Output |
| Pompa 2 | D4          | Output |
| Pompa 3 | D3          | Output |

*(È possibile modificare i pin nel codice Python in base al proprio circuito.)*

---

## 🧠 Tecnologie

`Python` • `Tkinter` • `pyFirmata2` • `Arduino UNO`

---

## ✨ Autore

**Tobia Viola Romanese**
📧 [tobia.violaromanese@gmail.com](mailto:tobia.violaromanese@gmail.com)
🔗 [GitHub](https://github.com/Aibot-19)

---
 💡 *Nota:* questo progetto è un prototipo dimostrativo.
 L’Arduino funge solo da interfaccia di controllo: tutta la logica è gestita dal codice Python, che costituisce di fatto lo “sketch” principale del sistema.

