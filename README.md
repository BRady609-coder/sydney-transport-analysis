\# Sydney CBD pedestrian counts



Hourly pedestrian counts from four City of Sydney sensors, February 2020 to July 2025. About 188,700 rows.



The question: when is the CBD busiest, and which sensor sees the most people?



\## What the data shows



\- Quiet overnight. The lowest hour is 4 am, about 56 people on average.

\- A morning peak around 8 am (about 1,190), then a dip at 9–10 am.

\- The busiest hour is 5 pm, about 1,650.

\- Park Street is the busiest sensor (about 1,340). Market Street is next (about 970). Bridge Street and Elizabeth Street are much quieter (about 300).



!\[Average count by hour](outputs/avg\_by\_hour.png)



!\[Average count by sensor](outputs/avg\_by\_location.png)



\## A bad timestamp label



Every row is stamped `+00`, which means UTC. Treating that label as real moved the afternoon peak into the middle of the night: the CBD looked busiest at midnight and empty at 2 pm.



The clock in the file is already Sydney local time. A Friday afternoon reading of 3,234 people on Park Street at 13:00 would be 11 pm in July if `+00` were real UTC. The script keeps the clock and drops the offset. That check is in `analysis.py`.



\## Data



City of Sydney automatic hourly pedestrian counts, four sensors: Bridge Street, Elizabeth Street, Market Street, and Park Street.



The raw file is not in this repo. Download it into `data/raw/`:



```bat

mkdir data\\raw

curl -L -o data\\raw\\pedestrian\_counts.csv "https://github.com/valenca13/EIT\_Course\_BigData/releases/download/Datasets/Automatic\_Hourly\_Pedestrian\_Count.csv"

