import matplotlib.pyplot as plt
import numpy as np
from obspy import UTCDateTime
from obspy.clients.fdsn import Client
from obspy.clients.fdsn.header import FDSNNoDataException

# 1. Connect to EarthScope (formerly IRIS) FDSN data center
client = Client("EARTHSCOPE")

# Time window around Hurricane Beryl's Texas landfall (July 8, 2024 ~09:00 UTC)
start = UTCDateTime("2024-07-06T12:00:00")
end = UTCDateTime("2024-07-10T12:00:00")

print("Downloading seismic data (N4.735B..LHZ)...")
seis_st = client.get_waveforms("N4", "735B", "*", "LHZ", start, end)
seis_tr = seis_st[0]

print("Downloading barometric pressure data (N4.735B..LDM)...")
has_pressure = False
try:
    pres_st = client.get_waveforms("N4", "735B", "30", "LDO", start, end)
    pres_tr = pres_st[0]
    has_pressure = True
except FDSNNoDataException:
    print("No LDM pressure data available for this date — plotting spectrogram only.")

# 2. Clean the seismic trace & focus on the microseism band (0.05 - 0.45 Hz)
seis_tr.detrend("demean")
seis_tr.detrend("linear")
seis_tr.taper(0.05)
seis_tr.filter("bandpass", freqmin=0.05, freqmax=0.45)

# 3. Plot (2 panels if pressure exists, 1 panel if not)
if has_pressure:
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
else:
    fig, ax1 = plt.subplots(1, 1, figsize=(12, 5))

seis_tr.spectrogram(
    log=False,
    wlen=1800,
    per_lap=0.5,
    axes=ax1,
    show=False,
    cmap="magma",
)
ax1.set_title("Hurricane Beryl Microseisms — Station N4.735B (Kenedy, TX)", fontsize=14)
ax1.set_ylabel("Frequency (Hz)")
ax1.set_ylim(0.05, 0.45)

max_sec = seis_tr.stats.endtime - seis_tr.stats.starttime
hour_ticks = np.arange(0, max_sec + 1, 12 * 3600)

if has_pressure:
    times_sec = pres_tr.times()
    pressure_data = pres_tr.data / 1000.0 if np.median(pres_tr.data) > 5000 else pres_tr.data
    ax2.plot(times_sec, pressure_data, color="#1f77b4", linewidth=2.0)
    ax2.set_ylabel("Barometric Pressure (hPa)")
    ax2.set_xlabel("Time (hours since 2024-07-06 12:00 UTC)")
    ax2.grid(True, linestyle="--", alpha=0.5)
    ax2.set_xticks(hour_ticks)
    ax2.set_xticklabels([f"{int(t // 3600)}h" for t in hour_ticks])
    ax2.set_xlim(0, max_sec)
else:
    ax1.set_xlabel("Time (hours since 2024-07-06 12:00 UTC)")
    ax1.set_xticks(hour_ticks)
    ax1.set_xticklabels([f"{int(t // 3600)}h" for t in hour_ticks])
    ax1.set_xlim(0, max_sec)

plt.tight_layout()
plt.savefig("assets/beryl_microseism.png", dpi=200)
print("Saved chart to assets/beryl_microseism.png!")
