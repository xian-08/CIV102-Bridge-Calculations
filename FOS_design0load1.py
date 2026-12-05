import math
import numpy as np

class MatboardMaterial:
    E = 4000.0  
    mu = 0.20 
    sigma_t = 30.0  
    sigma_c = 6.0 
    tau_mat = 4.0  
    tau_glue = 2.0  
    default_t = 1.27  
mat = MatboardMaterial

def analyze_design0_exact(M_max=69444.36, V_max=257.20, a=400):
    # (width b, height h, centroid y_i)
    plates = [
        (100.0, 1.27, 75.635),  # top flange
        (6.27, 1.27, 74.365),   # left glue tab
        (6.27, 1.27, 74.365),   # right glue tab
        (1.27, 73.73, 36.865),  # left web
        (1.27, 73.73, 36.865),  # right web
        (77.46, 1.27, 0.635),   # bottom 
    ]

    A_total = sum(w * h for w, h, y in plates)
    y_bar = sum(w * h * y for w, h, y in plates) / A_total

    I_x = 0.0
    for w, h, y in plates:
        A_i = w * h
        I_self = (w * h**3) / 12.0
        d_i = y - y_bar
        I_x += I_self + A_i * (d_i**2)

    y_top = 76.27 - y_bar  
    y_bot = y_bar       
    sigma_top = (M_max * y_top) / I_x  
    sigma_bot = (M_max * y_bot) / I_x  

    #Q at centroid
    y_web_top = 75.0
    h_web_comp = y_web_top - y_bar
    Q_cent = (
        (127.0 * (75.635 - y_bar))
        + (2 * 6.27 * 1.27 * (74.365 - y_bar))
        + (2 * 1.27 * h_web_comp * (h_web_comp / 2.0))
    )
    b_web = 2 * 1.27
    tau_cent = (V_max * Q_cent) / (I_x * b_web)

    #Q at glue joint
    Q_glue = 127.0 * (75.635 - y_bar)
    b_glue = 2 * 10.0  
    tau_glue = (V_max * Q_glue) / (I_x * b_glue)
    
    E = 4000.0
    mu = 0.20
    b_clear = 77.46
    #inner top flange buckling
    sigma_crit_case1 = (
        (4.0 * math.pi**2 * E)
        / (12.0 * (1.0 - mu**2))
        * ((1.27 / b_clear) ** 2)
    )
    fos_case1 = sigma_crit_case1 / sigma_top

    #overhanging flange buckling
    b_over = 10.0
    sigma_crit_case2 = (
        (0.425 * math.pi**2 * mat.E)
        / (12.0 * (1.0 - mat.mu**2))
        * ((1.27 / b_over) ** 2)
    )
    fos_over = sigma_crit_case2 / sigma_top

    #web flexural buckling
    sigma_crit_case3 = (
        (23.9 * math.pi**2 * mat.E)
        / (12.0 * (1.0 - mat.mu**2))
        * ((1.27 / h_web_comp) ** 2)
    )
    fos_web= sigma_crit_case3/sigma_top

    #web shear
    h_web = 73.73
    tau_crit_case4 = (
        (5.0 * math.pi**2 * mat.E)
        / (12.0 * (1.0 - mat.mu**2))
        * (((1.27 / h_web) ** 2) + ((1.27 / a) ** 2))
    )
    fos_shear = tau_crit_case4/tau_cent
    fos_glue = mat.tau_glue/tau_glue
    fos_mat = mat.tau_mat/tau_cent

    #tensile and compressive yielding
    fos_tens = 30.0 / sigma_bot
    fos_comp = 6.0 / sigma_top

    print(" FOS for design0 load case 1")
    print("=" * 65)
    print(f" - Area: {A_total:.2f} mm²")
    print(f" - y_bar: {y_bar:.2f} mm")
    print(f" - I: {I_x:.3e} mm⁴ ")
    print(f" - Stress comp: {sigma_top:.3f} MPa")
    print(f" - Stress tensile: {sigma_bot:.3f} MPa")
    print(f" - buckling cap: {sigma_crit_case1:.3f} MPa")
    print(f" - buckling fos: {fos_case1:.3f}")
    print(f" - overhanging flange fos: {fos_over:.3f}")
    print(f" - web buckling fos: {fos_web:.3f}")
    print(f" - matboard shear fos: {fos_mat:.3f}")
    print(f" - glue shear fos: {fos_glue:.3f}")
    print(f" - web shear fos: {fos_shear:.3f}")
    print(f" - compressive yield fos: {fos_comp:.3f}")
    print(f" - tensile yield fos: {fos_tens:.3f}")


analyze_design0_exact(M_max=69444.36, V_max=257.20, a=400)