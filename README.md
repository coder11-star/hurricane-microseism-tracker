# Hurricane Microseism Tracker

Analyzing Gulf Coast hurricane microseisms using ObsPy seismic waveform and barometric pressure data from station **N4.735B (Kenedy, TX)** during **Hurricane Harvey (August 2017) and Hurricane Beryl (June-July 2024)**.

![Hurricane Harvey Microseism](assets/harvey_microseism.png)

## What This Shows
Hurricanes physically shake the solid Earth. When strong winds generate colliding ocean swells in the Gulf, those waves slam pressure pulses onto the seafloor and send continuous low-frequency seismic waves (**secondary microseisms**, ~0.18–0.30 Hz) radiating inland through the Texas crust.

* **Top panel (Spectrogram):** Ground vibration intensity over 96 hours around landfall.
* **Bottom panel (Barometric Pressure):** Local air pressure dropping as Hurricane Harvey's core passed closest to the station.

### Hurricane Beryl (July 2024)
![Hurricane Beryl Microseism & Pressure](assets/beryl_microseism.png)

## Data Source
* Seismic (`LHZ`) & barometric (`LDM` for Harvey, `LDO` for Beryl) data accessed via **EarthScope (formerly IRIS)** FDSN web services using `ObsPy`.

## How to Run
```bash
pip install -r requirements.txt
python src/plot_harvey.py
python src/plot_beryl.py
```

## What I Found
* **Hurricane Harvey:** Biggest seismic flare occurred at around 36-42 hours, which is about 12-15 hours before the barometer hit its lowest point (eye). This is most likely because of the secondary microseisms generated over the Gulf of Mexico from swells from the Hurricane. The ground vibration then lingered as Hurricane Harvey stalled inland.
* **Hurricane Beryl:** Beryl's microseism flare was much shorter, and nearly the same time as the pressure minimum. This was mainly because Beryl was a smaller and faster moving storm, so the ocean's energy hit the area about the same time as the low pressure reached the station.
