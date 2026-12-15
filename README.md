# Ābolu ķērājs 

## Spēles apraksts
**Ābolu ķērājs** ir vienkārša 2D arkādes stila spēle, kas izstrādāta Python programmēšanas valodā, izmantojot `pygame` bibliotēku. 

Spēlētājs vada brūnu grozu ekrāna apakšā, pārvietojot to pa kreisi un pa labi, lai noķertu no debesīm krītošos sarkanos ābolus. Par katru veiksmīgi noķertu ābolu tiek piešķirts **1 punkts**, un nākamais ābols parādās augšā nejauši izvēlētā vietā. Ja spēlētājs nepaspēj ābolu noķert un tas nokrīt zemē, spēle apstājas un parādās **GAME OVER** ekrāns ar gala rezultātu un iespēju sākt spēli no jauna.

---

## Vadība un noteikumi
* **Bultiņas pa kreisi / pa labi (`←` `→`)** – groza pārvietošana.
* **SPACE (Atstarpes taustiņš)** – sākt spēli no jauna pēc *Game Over*.
* **Noteikumi:** 1 noķerts ābols = `+1` punkts. 1 garām palaists ābols = spēles beigas.

---

## Ko dara katra no 4 izstrādes daļām?

Spēles kods tika veidots pakāpeniski 4 posmos (*commits*), katrā pievienojot jaunu funkcionalitāti:

### 1. daļa: Spēles logs un kustīgs grozs
* **Ko tas dara:** Izveido spēles logu (`500x500` pikseļi) ar debesszilu fonu un uzzīmē spēlētāja grozu ekrāna apakšā. Pievieno bultiņu taustiņu (`←` un `→`) nolasīšanu un robežu pārbaudi, lai grozs neizbrauktu ārpus ekrāna malām.
* **Kāpēc tas ir svarīgi:** Šis ir spēles pamats — galvenais spēles cikls (`while`), ekrāna atjaunošana (60 kadri sekundē) un spēlētāja vadība.

### 2. daļa: Krītošais ābols
* **Ko tas dara:** Izmantojot `random` bibliotēku, ekrāna augšā nejaušā X koordinātē parādās sarkans ābols, kas katrā kadrā pārvietojas uz leju (`abols.y += ABOLA_ATRUMS`).
* **Kāpēc tas ir svarīgi:** Spēlē parādās dinamisks objekts un neparedzamība, jo katrs ābols krīt no citas vietas.

### 3. daļa: Ābolu ķeršana un punktu skaitīšana
* **Ko tas dara:** Pievieno sadursmes pārbaudi ar `grozs.colliderect(abols)`. Kad grozs pieskaras ābolam, punktu skaits palielinās par `1`, un ābols tiek pārvietots atpakaļ uz augšu. Ekrāna augšējā stūrī tiek attēlots aktuālais punktu skaits.
* **Kāpēc tas ir svarīgi:** Šajā posmā spēle iegūst mērķi un atgriezenisko saiti — spēlētājs redz savu progresu un var krāt punktus.

### 4. daļa: Game Over ekrāns un restartēšana
* **Ko tas dara:** Pievieno stāvokļa mainīgo `spele_beigusies`. Ja ābols nokrīt zemāk par ekrāna apakšējo malu (`abols.top > AUGSTUMS`), spēles kustība apstājas un ekrāna vidū parādās uzraksts **"GAME OVER!"**, gala punktu skaits un norāde nospiest **SPACE**, lai atiestatītu punktus un sāktu spēli no jauna.
* **Kāpēc tas ir svarīgi:** Padara projektu par pilnvērtīgu spēli ar skaidru zaudējuma nosacījumu un ērtu atkārtotu spēlēšanu, nepārstartējot programmu.

---
### Mākslīgā intelekta izmantošana
* MI tika izmantots koda izveidē, kļūdu labošanā un README izveidē.

