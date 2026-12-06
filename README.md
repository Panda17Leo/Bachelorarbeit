# Analyse des Zusammenhangs zwischen Finanznachrichten und Aktienkursveränderungen

## Projektbeschreibung
In dieser Arbeit wird der Zusammenhang zwischen der Stimmung von Finanznachrichten und den kurzfristigen Veränderungen des Aktienkurses ausgewählter Unternehmen analysiert. Darüber hinaus wird die Vorhersagekraft von Kursveränderungen für nachfolgende Nachrichtenstimmungen untersucht. Zu diesem Zweck wird die Stimmung von 39.826 Nachrichtenartikeln zu den Unternehmen Alphabet, Amazon, Apple, Microsoft und Nvidia aus dem Zeitraum 2018 bis 2023 mithilfe des Sprachmodells FinBERT bestimmt. Aufbauend auf einem je Unternehmen gebildeten Tagessentiment wird festgestellt, dass es für alle Unternehmen eine statistisch signifikante Korrelation mit der Aktienkursveränderung desselben Tages gibt. Außerdem existiert für zwei der fünf Unternehmen auch ein schwacher linearer Zusammenhang zu den Kursveränderungen des Vortages. Ein statistischer Zusammenhang zwischen dem Nachrichtensentiment und den Aktienkursveränderungen der darauffolgenden Tage kann hingegen nicht nachgewiesen werden. Auch zeigt die Prognose des Nachrichtensentiments anhand der Aktienkursveränderungen der vorherigen drei Tage mithilfe eines XGBoost-Modells nur eine geringe Vorhersageleistung. Damit stellt die Untersuchung dar, dass für die ausgewählten Unternehmen zwar nachweisbare Zusammenhänge zwischen der Stimmung von Finanznachrichten und den Kursveränderungen am Aktienmarkt bestehen, diese sich jedoch überwiegend auf denselben Tag beschränken. Eine ausgeprägte Vorhersagekraft lässt sich weder für Nachrichtenstimmung noch Kursveränderungen feststellen.

## Reproduzierbarkeit

Für die Reproduzierbarkeit der Untersuchung sind folgende Schritte durchzuführen:
1. Notwendige Pakete entsprechend der requirements.txt installieren
2. (optional) 
2a. Originalen FNSPID_Datensatz von Huggingface Zihan1004/FNSPID laden und in data/raw platzieren
2b. prepare_fnspid.py für die Filterung nach den gewählten Unternehmen ausführen
2c. sentiment_XXXX.py für die Sentiment-Analyse der Nachrichten zum jeweiligen Ticker ausführen
3. analysis.ipynb ausführen

## Analyse

Die einzelnen Analyseschritte sind in den bereitgestellten Python-Skripten bzw. Jupyter Notebooks dokumentiert.

## Hinweise

Dieses Repository wurde im Rahmen einer wissenschaftlichen Bachelorarbeit erstellt.