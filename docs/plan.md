# Projekta plāns: Izdevumu izsekotājs

## 1. Programmas apraksts
Izdevumu izsekotājs ir Python komandrindas lietojums, kas paredzēts personīgo finanšu pārvaldībai. Programma ļauj lietotājam reģistrēt ikdienas izdevumus, grupēt tos pa kategorijām, skatīt mēneša kopsavilkumus un eksportēt datus CSV formātā turpmākai analīzei.

## 2. Datu struktūra
Katrs izdevuma ieraksts tiks saglabāts kā vārdnīca (dictionary) ar šādiem laukiem:
* **date**: Datums formātā `YYYY-MM-DD` (piemēram, "2025-02-15").
* **amount**: Izdevumu summa kā skaitlis (float) (piemēram, 12.50).
* **category**: Kategorija no saraksta (piemēram, "Ēdiens").
* **description**: Īss darījuma apraksts (piemēram, "Pusdienas kafejnīcā").

**Izvēles pamatojums:** Šāda struktūra ir savietojama ar JSON formātu datu glabāšanai un ļauj ērti veikt filtrēšanu pēc datuma un matemātiskus aprēķinus summēšanai.

## 3. Moduļu plāns
Projekts tiks sadalīts četros loģiskos moduļos:

### storage.py (Datu slānis)
* `load_expenses()`: Nolasa datus no JSON faila; ja fails neeksistē, atgriež tukšu sarakstu.
* `save_expenses(expenses)`: Saglabā visu sarakstu JSON failā.

### logic.py (Biznesa loģika)
* `filter_by_month(expenses, year, month)`: Atlasa tikai konkrētā mēneša ierakstus.
* `sum_total(expenses)`: Aprēķina kopējo summu sarakstā esošajiem datiem.
* `sum_by_category(expenses)`: Aprēķina kopsummu katrai kategorijai atsevišķi.
* `get_available_months(expenses)`: Atrod unikālos mēnešus datu bāzē lietotāja izvēlei.

### export.py (Datu eksports)
* `export_to_csv(expenses, filepath)`: Saglabā datus CSV failā, izmantojot UTF-8-sig kodējumu.

### app.py (Lietotāja saskarne)
* `show_menu()`: Parāda darbību izvēlni un apstrādā lietotāja ievadi.
* `main()`: Galvenais programmas cikls, kas nodrošina moduļu sadarbību.

## 4. Lietotāja scenāriji
* **Izdevumu pievienošana:** Lietotājs izvēlas attiecīgo punktu, ievada datumu, izvēlas kategoriju, norāda summu un aprakstu. Programma saglabā ierakstu un apstiprina darbību.
* **Mēneša kopsavilkums:** Lietotājs izvēlas skatīt mēneša datus, norāda periodu un redz formatētu tabulu ar visiem ierakstiem un aprēķināto kopsummu.
* **Kļūdu apstrāde:** Ja lietotājs summas vietā ievada tekstu, programma izvada saprotamu kļūdas paziņojumu un neizslēdzas, bet ļauj mēģināt vēlreiz.

## 5. Robežgadījumi
* **Tukšs datu fails:** Programma prot strādāt pat tad, ja failā nav datu, izvadot paziņojumu "Nav ierakstu".
* **Negatīvas summas:** Ievades laikā tiek veikta pārbaude, lai neļautu ievadīt negatīvus skaitļus.
* **Nereāls datums:** Programma pārbauda datuma formātu un informē lietotāju, ja tas nav ievadīts pareizi (YYYY-MM-DD).
* **Dzēšana:** Mēģinot dzēst ierakstu ar neeksistējošu kārtas numuru, programma izvada brīdinājumu un turpina darbu.