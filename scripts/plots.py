# plots.py

import numpy as np
import matplotlib.pyplot as plt


# ==========================================================
# FUNÇÃO AUXILIAR
# ==========================================================

def polar_to_cartesian(r, long_rad):
    """
    Converte coordenadas polares para cartesianas.
    """

    x = r * np.cos(long_rad)
    y = r * np.sin(long_rad)

    return x, y


# ==========================================================
# VETORES DE VELOCIDADE
# ==========================================================

def velocity_vectors(v, long_rad, fpa_rad):
    """
    Calcula componentes cartesianas da velocidade.
    """

    vx = v * (
        -np.sin(long_rad) * np.cos(fpa_rad)
        + np.cos(long_rad) * np.sin(fpa_rad)
    )

    vy = v * (
         np.cos(long_rad) * np.cos(fpa_rad)
        + np.sin(long_rad) * np.sin(fpa_rad)
    )

    return vx, vy


# ==========================================================
# PLOT VELOCIDADE
# ==========================================================

def plot_velocity(time, v):
    """
    Plota velocidade ao longo do tempo.
    """

    plt.figure()

    plt.plot(time, v)

    plt.xlabel('Tempo (s)')
    plt.ylabel('Velocidade (m/s)')
    plt.title('Velocidade ao longo do tempo')

    plt.grid()
    plt.tight_layout()
    plt.show()


# ==========================================================
# PLOT FPA
# ==========================================================

def plot_fpa(time, fpa_rad):
    """
    Plota FPA ao longo do tempo.
    """

    fpa_deg = np.array(fpa_rad) * 180 / np.pi

    plt.figure()

    plt.plot(time, fpa_deg)

    plt.xlabel('Tempo (s)')
    plt.ylabel('FPA (graus)')
    plt.title('Ângulo FPA ao longo do tempo')

    plt.grid()
    plt.tight_layout()
    plt.show()


# ==========================================================
# PLOT TRAJETÓRIA
# ==========================================================

def plot_trajectory(
    r,
    long_rad,
    v,
    fpa_rad,
    r_inner=50,
    r_outer=60
):
    """
    Plota trajetória e vetores de velocidade.
    """

    # conversão para cartesiano
    x, y = polar_to_cartesian(r, long_rad)

    # vetores velocidade
    vx, vy = velocity_vectors(v, long_rad, fpa_rad)

    plt.figure(figsize=(7,7))

    # bordas da pista
    theta = np.linspace(0, 2*np.pi, 300)

    plt.plot(
        r_inner*np.cos(theta),
        r_inner*np.sin(theta),
        '--',
        label='Limite interno'
    )

    plt.plot(
        r_outer*np.cos(theta),
        r_outer*np.sin(theta),
        '--',
        label='Limite externo'
    )

    # trajetória
    plt.plot(x, y, label='Trajetória')

    # subamostragem dos vetores
    step = max(1, len(x)//25)

    plt.quiver(
        x[::step],
        y[::step],
        vx[::step],
        vy[::step],
        angles='xy',
        scale_units='xy',
        scale=None,
        width=0.003
    )

    plt.xlabel('x (m)')
    plt.ylabel('y (m)')

    plt.title('Trajetória com vetores de velocidade')

    plt.axis('equal')

    plt.legend()

    plt.grid()
    plt.tight_layout()
    plt.show()


# ==========================================================
# PLOT RADIUS
# ==========================================================

def plot_radius(time, r):
    """
    Plota raio ao longo do tempo.
    """

    plt.figure()

    plt.scatter(time, r, s=5)

    plt.xlabel('Tempo (s)')
    plt.ylabel('Raio (m)')
    plt.title('Raio ao longo do tempo')

    plt.grid()
    plt.tight_layout()
    plt.show()


# ==========================================================
# PLOT FPA SCATTER
# ==========================================================

def plot_fpa_scatter(time, fpa_rad):
    """
    Scatter plot do FPA ao longo do tempo.
    """

    fpa_deg = np.array(fpa_rad) * 180 / np.pi

    plt.figure()

    plt.scatter(time, fpa_deg, s=5)

    plt.xlabel('Tempo (s)')
    plt.ylabel('FPA (graus)')
    plt.title('FPA ao longo do tempo')

    plt.grid()
    plt.tight_layout()
    plt.show()
    
# ==========================================================
# PLOT MÚLTIPLAS TRAJETÓRIAS
# ==========================================================

def plot_multiple_trajectories(
    results,
    plot_legend=True,
    r_inner=50,
    r_outer=60
):

    import numpy as np
    import matplotlib.pyplot as plt

    plt.figure(figsize=(8,8))

    # ==========================================
    # BORDAS DA PISTA
    # ==========================================

    theta = np.linspace(0, 2*np.pi, 400)

    plt.plot(
        r_inner*np.cos(theta),
        r_inner*np.sin(theta),
        '--',
        color='black',
        label='Limite interno'
    )

    plt.plot(
        r_outer*np.cos(theta),
        r_outer*np.sin(theta),
        '--',
        color='gray',
        label='Limite externo'
    )

    # ==========================================
    # CORES POR U_MAX
    # ==========================================

    color_map = {
        5: 'blue',
        10: 'green',
        15: 'red',
        45: 'orange',
        90: 'purple'
    }

    # controle de legenda
    plotted_labels = set()

    # ==========================================
    # TRAJETÓRIAS
    # ==========================================

    for result in results:

        if result["success"] == False:
            continue

        r = np.array(result["r"])

        long = np.array(result["long"])

        uu_deg = int(np.round(result["uu"] * 180/np.pi))

        color = color_map.get(uu_deg, 'gray')

        x = r * np.cos(long)

        y = r * np.sin(long)

        # adiciona legenda apenas uma vez
        if uu_deg not in plotted_labels:

            plt.plot(
                x,
                y,
                color=color,
                alpha=0.7,
                label=f'u_max = {uu_deg}°'
            )

            plotted_labels.add(uu_deg)

        else:

            plt.plot(
                x,
                y,
                color=color,
                alpha=0.7
            )

    # ==========================================
    # CONFIGURAÇÕES
    # ==========================================

    plt.xlabel('x (m)')

    plt.ylabel('y (m)')

    plt.title('Trajetórias simuladas')

    plt.axis('equal')

    plt.grid()

    if plot_legend:
        plt.legend()

    plt.tight_layout()

    plt.show()