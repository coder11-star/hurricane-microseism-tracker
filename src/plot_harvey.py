import matplotlib.pyplot as plt
import numpy as np
from obspy import UTCDateTime
from obspy.clients.fdsn import Client

# 1. Connect to EarthScope (formerly IRIS) FDSN data center
client = Client("EARTHSCOPE")

# Time window around Hurricane Harvey's Texas landfall (Aug 25–26, 2017)
start = UTCDateTime("2017-08-24T12:00:00")
end = UTCDateTime("2017-08-28T12:00:00")

print("Downloading seismic data (N4.735B..LHZ)...")
seis_st = client.get_waveforms("N4", "735B", "*", "LHZ", start, end)
seis_tr = seis_st[0]

print("Downloading barometric pressure data (N4.735B..LDM)...")
pres_st = client.get_waveforms("N4", "735B", "*", "LDM", start, end)
pres_tr = pres_st[0]

# 2. Clean the seismic trace & focus on the microseism band (0.05 - 0.45 Hz)
seis_tr.detrend("demean")
seis_tr.detrend("linear")
seis_tr.taper(0.05)
seis_tr.filter("bandpass", freqmin=0.05, freqmax=0.45)

# 3. Create the "Money Shot": Spectrogram over Barometric Pressure
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

# Top Panel: Seismic Spectrogram (x-axis is in seconds from start)
seis_tr.spectrogram(
    log=False,
    wlen=1800,
    per_lap=0.5,
    axes=ax1,
    show=False,
    cmap="magma",
)
ax1.set_title("Hurricane Harvey Microseisms & Pressure — Station N4.735B (Kenedy, TX)", fontsize=14)
ax1.set_ylabel("Frequency (Hz)")
ax1.set_ylim(0.05, 0.45)

# Bottom Panel: Barometric Pressure (use seconds to match spectrogram!)
times_sec = pres_tr.times()
# Scale raw values to hPa (millibars) so normal pressure is ~1000 hPa
pressure_data = pres_tr.data / 1000.0 if np.median(pres_tr.data) > 5000 else pres_tr.data
ax2.plot(times_sec, pressure_data, color="#1f77b4", linewidth=2.0)
ax2.set_ylabel("Barometric Pressure (hPa)")
ax2.set_xlabel("Time (hours since 2017-08-24 12:00 UTC)")
ax2.grid(True, linestyle="--", alpha=0.5)

# Convert x-axis tick labels from seconds to readable hours (0, 12, 24, ..., 96)
max_sec = seis_tr.stats.endtime - seis_tr.stats.starttime
hour_ticks = np.arange(0, max_sec + 1, 12 * 3600)
ax2.set_xticks(hour_ticks)
ax2.set_xticklabels([f"{int(t // 3600)}h" for t in hour_ticks])
ax2.set_xlim(0, max_sec)

plt.tight_layout()
plt.savefig("assets/harvey_microseism.png", dpi=200)
print("Saved chart to assets/harvey_microseism.png!")
