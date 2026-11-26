# Thermodynamic variables and complete elastic energy correspondence

## Primary-source checks

The following original local PDFs were read and the cited pages inspected as
page images on 2026-11-25:

- `references/pdfs/biot-1972-finite-deformations.pdf`, printed pp. 598 and 600:
  Eq. (2.5) uses strain and added fluid mass; Eqs. (2.14) and (2.20) identify
  the fluid potential and work differential. Total fluid mass differs from
  added mass by a constant reference mass.
- `references/pdfs/gajo-2010-compressible-constituents.pdf`, printed
  pp. 3075–3077: Eqs. (3.37)–(3.39) include coupling work in the energy;
  Eqs. (3.47)–(3.48) use a drained effective stress and finite pressure
  multiplier. The complete solid volumetric energy, with the logarithmic
  skeleton law, equals the manuscript energy under the coordinate change
  now displayed in the equivalence appendix. Discarding the coupling term
  would change that energy.
- `references/pdfs/suvorov-selvadurai-2019-biot-elastoplastic.pdf`, original
  PDF p. 2: Eqs. (2.1)–(2.3) explicitly distinguish Terzaghi and Biot effective
  stresses at small strain. The consistency-eliminated active-plastic
  tangent differs from a reversible derivative at fixed plastic history.

## Scope of the identities

The fluid-mass appendix introduces only quantities needed to display the
natural variables: fluid mass per original mixture volume, total Helmholtz
energy, and fluid chemical potential. Chemical potential is denoted `g_f`
so that it does not collide with the existing viscosity `mu_f`. The transform
subtracts chemical potential times fluid mass, not pressure times mass.

The Gajo energy equality concerns the complete elastic volumetric solid
energy. Equality of total energies also requires identical fluid energy and
reference chemical-potential convention. Matching the full stress tensor
requires matching isochoric energy; matching plastic loading paths requires
matching internal-variable evolution, flow, and hardening. The mineral
coordinate reduction is local and does not prove global stability.

The separate Gajo–Denzer (2011), DOI `10.1002/nme.3051`, original PDF has not
been verified in this revision. Its exact numbered-equation attribution
remains an open source check. The new stress mapping is attributed to the
verified Gajo (2010) equations, not to an uninspected original.

## Reproducible algebra

The following SymPy calculation checks the complete solid energy and the
finite-to-tangent pressure multiplier identity. The logarithmic variables
are confined to this verification; the manuscript uses its existing variables.
These checks establish algebraic identities, not numerical convergence or
physical validation.

```python
import sympy as s
x, y, K, Ks, phi, J, j, p = s.symbols('x y K Ks phi J j p', positive=True)
c = 1 - K/(phi*Ks)
z = K*x/(phi*Ks) + c*y
ours = K*(x-z)**2/(2*c) + phi*Ks*z**2/2
gajo = K*(x-y)**2/2 + phi*Ks*y**2/2 + K*(x-y)*y
assert s.simplify(ours-gajo) == 0
assert s.simplify(gajo-K*x**2/2-(phi*Ks-K)*y**2/2) == 0
alpha = 1-K*j/(J*Ks)
jp = -c*j*j/(Ks+c*p*j)
B = 1-K*j/(J*(Ks+c*p*j))
assert s.simplify(alpha+p*s.diff(alpha,j)*jp-B) == 0
```

Eight exact checks covering these identities, energy stationarity, fluid
chemical potential, fluid-volume pressure work, the rate coefficient, and
first Piola stress mapping passed during the source audit and were rerun
for the manuscript change. No production solver or numerical data changed.

## Numerical-literature metadata added during revision integration

The bibliography now includes Gajo and Denzer (2011), *Finite element
modelling of saturated porous media at finite strains under dynamic conditions
with compressible constituents*, IJNME 85(13), 1705–1736, DOI
10.1002/nme.3051. The introduction cites only this documented scope. Publisher
and university metadata establish the bibliographic identity; the original PDF
remains unavailable. No exact equation (29) attribution is added on this basis.
The original-PDF gate must be closed before claiming that specific notation
comparison verified. The exact energy/stress algebra remains attributed to
the separately inspected Gajo (2010) source.
