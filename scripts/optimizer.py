from gekko import GEKKO
import numpy as np

def optimizer(v0, uu):

    # =========================
    # Inicialização
    # =========================

    gekko = GEKKO(remote=False)

    nt = 101
    tm = np.linspace(0,1,nt)
    gekko.time = tm

    # =========================
    # Parâmetro final
    # =========================

    p = np.zeros(nt)
    p[-1] = 1.0
    final = gekko.Param(value=p)

    # =========================
    # Constantes
    # =========================

    pi = np.pi
    deg2rad = pi/180.0

    # pista
    R0 = 55
    Rl = 50
    Ru = 60

    # longitude
    LONG0 = 0
    LONGl = 0
    LONGu = 2*pi
    
    # ângulo de esterçamento (controle REAL)
    U0 = 0.0*deg2rad
    Ul = -uu
    Uu = uu
    
    # velocidade
    v0 = v0
    vl = 5.0
    vu = 10.0

    # tempo final
    Timel = 10.0
    Timeu = 100.0

    # =========================
    # Variáveis
    # =========================

    tf = gekko.FV(lb=Timel, ub=Timeu)
    tf.STATUS = 1

    r = gekko.Var(value=R0, lb=Rl, ub=Ru)

    long = gekko.Var(value=LONG0, lb=LONGl, ub=LONGu)

    # controle
    u = gekko.MV(value=U0, lb=Ul, ub=Uu)
    u.STATUS = 1

    # velocidade
    v = gekko.MV(value=v0, lb=vl, ub=vu)
    v.STATUS = 1

    # =========================
    # Dinâmica
    # =========================

    gekko.Equation(r.dt()/tf == v*gekko.sin(u))

    gekko.Equation(r*long.dt()/tf == v*gekko.cos(u))

    # =========================
    # Objetivos
    # =========================

    # minimizar tempo
    gekko.Obj(tf)

    # completar volta
    gekko.Obj(100000 * (long - 2*np.pi)**2 * final)

    # suavizar controle
    #gekko.Obj(1e-2 * u**2)

    # =========================
    # Solver
    # =========================

    gekko.options.IMODE = 6
    gekko.options.MAX_ITER = 100
    gekko.options.NODES = 4
    gekko.options.OTOL = 1e-9
    gekko.options.RTOL = 1e-9
    gekko.options.SOLVER = 3

    # =========================
    # Solve
    # =========================

    try:

        gekko.solve(disp=False)

        return {
            "success": True,
            "tf": tf.value[0],
            "time": tm * tf.value[0],
            "r": np.array(r.value),
            "long": np.array(long.value),
            "u": np.array(u.value),
            "v": v0,
            "uu": uu
            }

    except:

        return {
            "success": False
        }