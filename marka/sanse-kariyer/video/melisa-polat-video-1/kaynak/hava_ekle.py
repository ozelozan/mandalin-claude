# 9 kHz üstü kesik kayda "hava" bandı: 4,5-8,5 kHz bandından harmonik türetip 9 kHz üstüne düşük seviyede ekler
import sys, numpy as np, subprocess
from scipy.signal import butter, sosfiltfilt
FF = '/Users/ozanmini/tools/bin/ffmpeg'
src, out = sys.argv[1], sys.argv[2]
x = np.frombuffer(subprocess.run([FF, '-v', 'error', '-i', src, '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(np.float64)
sr = 48000
band = sosfiltfilt(butter(4, [4500, 8500], 'bandpass', fs=sr, output='sos'), x)
h = np.abs(band) * np.sign(band) ** 2            # tek+çift harmonik
h = sosfiltfilt(butter(6, 9200, 'highpass', fs=sr, output='sos'), h)
h = sosfiltfilt(butter(2, 15500, 'lowpass', fs=sr, output='sos'), h)
g = 10 ** (-17 / 20) * np.sqrt((band ** 2).mean()) / (np.sqrt((h ** 2).mean()) + 1e-12)
y = x + h * g
y = y / max(1.0, np.abs(y).max() / 0.95)
subprocess.run([FF, '-v', 'error', '-y', '-f', 'f64le', '-ar', '48000', '-ac', '1', '-i', '-', '-c:a', 'pcm_s24le', out], input=y.astype(np.float64).tobytes(), check=True)
