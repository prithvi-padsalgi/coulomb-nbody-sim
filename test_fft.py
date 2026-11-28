import matplotlib.pyplot as plt
from scipy.fft import fft, fftfreq
import numpy as np

# 1. SETUP THE FLIGHT
# We sample at 200 Hz (SpaceX style) for 5 seconds
sample_rate = 200
T = 1.0 / sample_rate
N = sample_rate * 5 # Total data points
time = np.linspace(0.0, N*T, N, endpoint=False)

# 2. CREATE THE SMOOTHIE (The Signal)
# Ingredient 1: The Rocket Turning (2 Hz - Slow, meaningful movement)
signal_movement = 1.0 * np.sin(2.0 * np.pi * 2.0 * time)

# Ingredient 2: The Motor Vibration (50 Hz - Fast, dangerous noise)
# It's smaller amplitude (0.5), but annoying.
signal_vibration = 0.5 * np.sin(2.0 * np.pi * 50.0 * time)

# The "Sensor" sees them mixed together
raw_data = signal_movement + signal_vibration

# 3. RUN THE FFT (The Un-Blender)
yf = fft(raw_data)
xf = fftfreq(N, T)[:N//2] # We only care about the positive half

# 4. VISUALIZE THE "AHA" MOMENT
plt.style.use('dark_background')
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))

# Plot 1: The Messy Time Domain
ax1.plot(time[:100], raw_data[:100], color='cyan') # Zoom in on first 0.5s
ax1.set_title('Time Domain: The "Messy Scribble" (What the Sensor Sends)')
ax1.set_xlabel('Time (s)')
ax1.set_ylabel('Amplitude')
ax1.grid(True, alpha=0.3)

# Plot 2: The Clean Frequency Domain
ax2.plot(xf, 2.0/N * np.abs(yf[0:N//2]), color='yellow')
ax2.set_title('Frequency Domain: The "Receipt" (What FFT Shows)')
ax2.set_xlabel('Frequency (Hz)')
ax2.set_ylabel('Magnitude (How strong is it?)')
ax2.grid(True, alpha=0.3)

# Highlight the spikes
ax2.annotate('The Rocket Moving (2 Hz)', xy=(2, 1), xytext=(10, 1),
             arrowprops=dict(facecolor='green', shrink=0.05))
ax2.annotate('The Motor Noise (50 Hz)', xy=(50, 0.5), xytext=(60, 0.5),
             arrowprops=dict(facecolor='red', shrink=0.05))

plt.tight_layout()
plt.show()