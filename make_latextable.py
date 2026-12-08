import os
import numpy as np
from astropy.table import Table

orbitdir = "/home/amalie/Nextcloud/projects/roguehennes/orbits/"
orbitfile = os.path.join(orbitdir, "orbits_roguehennes.ascii")

distanceunit = 'kpc'
velocityunit = 'km/s'
actionunit = 'km/s kpc'
energyunit = r'(km/s)$^2$'

columns_to_include = {
        #'SOURCE_ID': ['Gaia DR3 ID', '', 0],
        'XRECT_GC': ['$X$ (GC)', distanceunit, 2],
        'YRECT_GC': ['$Y$ (GC)', distanceunit, 2],
        'ZRECT_GC': ['$Z$ (GC)', distanceunit, 2],
        'U_HC': [r'$U$ (HC)', velocityunit, 1],
        'V_HC': [r'$V$ (HC)', velocityunit, 1],
        'W_HC': [r'$W$ (HC)', velocityunit, 1],
        'R_GC': ['$R$ (GC)', distanceunit, 3],
        'PHI_GC': [r'$\phi$ (GC)', distanceunit, 2],
        'Z_GC': [r'$Z$ (GC)', distanceunit, 3],
        'VR_GC': [r'$v_{R}$ (GC)', velocityunit, 1],
        'VPHI_GC': [r'$v_{\phi}$ (GC)', velocityunit, 1],
        'VZ_GC': [r'$v_z$ (GC)', velocityunit, 1],
        'JR': [r'$J_R$', actionunit, 0],
        'LZ': [r'$L_z$', actionunit, 1],
        'JZ': [r'$J_z$', actionunit, 1],
        'ECCENTRICITY': [r'$e$', '--', 3],
        'ZMAX': [r'$z_{\textup{max}}$', distanceunit, 3],
        'RPERI': [r'$r_{\rm peri}$', distanceunit, 3],
        'RAP': [r'$r_{\rm ap}$', distanceunit, 3],
        'ENERGY': ['Energy', energyunit, 0],
        #'L_X': ['$L_X$', actionunit, 0],
        #'L_Y': ['$L_Y$', actionunit, 0],
        #'L_Z': ['$L_Z$', actionunit, 0],
        'LTOT': [r'$L_{\rm total}$', actionunit, 0],
        }

a = Table.read(orbitfile, format='ascii.commented_header')
a['ZMAX'] = a['ZMAX'] * 8.2
a['RAP'] = a['RAP'] * 8.2
a['RPERI'] = a['RPERI'] * 8.2

# Print header
print(r'\begin{table}')
print(r'\centering')
print(r'\caption{}')
print(r'\label{tab:orbitalparams}')
print(r'\begin{tabular}{lcc}')
print(r'\multicolumn{1}{l}{\thead{Orbital parameter}} & \multicolumn{1}{c}{\thead{\kichennes}} & \multicolumn{1}{c}{\thead{\kicrogue}} \\ \hline')
for col in columns_to_include:
    assert col in a.columns
    if f'UPPER_ERROR_{col}' in a.columns:
        if columns_to_include[col][2] == 0:
            v = np.round(a[col])
            ups = np.round(a[f'UPPER_ERROR_{col}'])
            lows = np.round(a[f'LOWER_ERROR_{col}'])
        else:
            v = np.round(a[col], columns_to_include[col][2])
            ups = np.round(a[f'UPPER_ERROR_{col}'], columns_to_include[col][2])
            lows = np.round(a[f'LOWER_ERROR_{col}'], columns_to_include[col][2])

        hennes = f"{v[0]}_" + "{" + f"{lows[0]}" + "}^{" + f"{ups[0]}" + "}"
        rogue = f"{v[1]}_" + "{" + f"{lows[1]}" + "}^{" + f"{ups[1]}" + "}"
        print(f"{columns_to_include[col][0]} ({columns_to_include[col][1]}) & ${hennes}$   &   ${rogue}$   " + "\\\\")
    else:
        print(col)

print(r'\end{tabular}')
print(r'\end{table}')
