import matplotlib
matplotlib.use("Agg")
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from config import ANIMATE_DIR


def animate_primes(prime_data, signal, sample_rate):

    colors = plt.cm.tab10(np.linspace(0, 1, len(prime_data)))

    fps = 25
    duration = len(signal) / sample_rate
    total_frames = int(duration * fps)

    fig = plt.figure(figsize=(12, 5))
    ax1 = plt.subplot(1, 2, 1)
    ax2 = plt.subplot(1, 2, 2)
    # ---- TITLES ----
    ax1.set_title("Gaussian Prime Rotations (Complex Plane)", fontsize=16)
    ax2.set_title("Sine Projections (Harmonic Motion)", fontsize=16)

    # ---- AXIS LABELS ----
    ax1.set_xlabel("Real Axis")
    ax1.set_ylabel("Imaginary Axis")

    ax2.set_xlabel("Time (seconds)")
    ax2.set_ylabel("Amplitude")

    ax1.axhline(0, color="black", linewidth=0.8)
    ax1.axvline(0, color="black", linewidth=0.8)

    ax1.set_aspect('equal')
    ax1.grid(True)
    ax2.grid(True)

    max_r = max(p["r"] for p in prime_data)

    ax1.set_xlim(-max_r - 2, max_r + 2)
    ax1.set_ylim(-max_r - 2, max_r + 2)
    ax2.set_ylim(-max_r - 2, max_r + 2)

    points = []
    lines = []
    sine_lines = []
    data_store = []
    legend_handles = []

    # 🔹 Normalize rotation speeds
    max_freq = max(p["freq"] for p in prime_data)

    for idx, pdata in enumerate(prime_data):

        r = pdata["r"]
        theta0 = pdata["theta"]
        freq = pdata["freq"]
        prime_number = pdata.get("prime", idx)

        # --- VERY SLOW & STABLE VISUAL SPEED ---
        normalized_speed = freq / max_freq   # between 0 and 1
        visual_speed = 0.2 + 0.6 * normalized_speed
        omega = 2 * np.pi * visual_speed

        color = colors[idx]

        # Draw circle
        theta = np.linspace(0, 2*np.pi, 400)
        ax1.plot(r*np.cos(theta),
                 r*np.sin(theta),
                 '--',
                 color=color,
                 alpha=0.4)

        point, = ax1.plot([], [], 'o', color=color)
        line, = ax1.plot([], [], color=color)

        sine_line, = ax2.plot([], [], color=color)

        legend_handles.append(point)

        points.append(point)
        lines.append(line)
        sine_lines.append(sine_line)

        data_store.append({
            "xdata": [],
            "ydata": [],
            "r": r,
            "theta0": theta0,
            "omega": omega
        })

    # 🔹 Add legend with prime numbers
    labels = [f"p = {p['prime']}" for p in prime_data]
    ax1.legend(legend_handles, labels, loc="upper right")

    # -----------------------------------
    def update(frame):

        progress = frame / total_frames
        audio_index = int(progress * len(signal))
        audio_index = min(audio_index, len(signal) - 1)

        t_current = audio_index / sample_rate

        window_size = 1.5

        for i in range(len(prime_data)):

            data = data_store[i]
            r = data["r"]
            theta0 = data["theta0"]
            omega = data["omega"]

            x = r * np.cos(omega * t_current + theta0)
            y = r * np.sin(omega * t_current + theta0)

            points[i].set_data([x], [y])
            lines[i].set_data([0, x], [0, y])

            y_sine = r * np.sin(omega * t_current + theta0)

            data["xdata"].append(t_current)
            data["ydata"].append(y_sine)

            while data["xdata"] and data["xdata"][0] < t_current - window_size:
                data["xdata"].pop(0)
                data["ydata"].pop(0)

            sine_lines[i].set_data(data["xdata"], data["ydata"])

        ax2.set_xlim(t_current - window_size, t_current)

        return points + lines + sine_lines

    ani = FuncAnimation(
        fig,
        update,
        frames=total_frames,
        interval=1000 / fps
    )
    return fig, ani

# ----------------------------------------
# VIDEO EXPORT (for service layer)
# ----------------------------------------
def render_animation(prime_data, signal, sample_rate, output_path):

    fig, ani = animate_primes(prime_data, signal, sample_rate)

    ani.save(output_path, writer="ffmpeg", fps=25)

    plt.close(fig)

    return output_path
