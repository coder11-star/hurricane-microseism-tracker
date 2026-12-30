# Hurricane Microseism Tracker

Analyzing Gulf Coast hurricane microseisms using ObsPy seismic waveform and barometric pressure data from station **N4.735B (Kenedy, TX)** during **Hurricane Harvey (August 2017)**.

![Hurricane Harvey Microseism](assets/harvey_microseism.png)

## What This Shows
Hurricanes physically shake the solid Earth. When strong winds generate colliding ocean swells in the Gulf, those waves slam pressure pulses onto the seafloor and send continuous low-frequency seismic waves (**secondary microseisms**, ~0.18–0.30 Hz) radiating inland through the Texas crust.

* **Top panel (Spectrogram):** Ground vibration intensity over 96 hours around landfall.
* **Bottom panel (Barometric Pressure):** Local air pressure dropping as Hurricane Harvey's core passed closest to the station.

## Data Source
* Seismic (`LHZ`) & barometric (`LDM`) data accessed via **EarthScope (formerly IRIS)** FDSN web services using `ObsPy`.

## How to Run
```bash
pip install -r requirements.txt
python src/plot_harvey.py
