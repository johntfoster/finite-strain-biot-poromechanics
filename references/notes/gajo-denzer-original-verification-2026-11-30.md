# Gajo–Denzer original-source verification

## Source

A. Gajo and R. Denzer, *Finite element modelling of saturated porous media at
finite strains under dynamic conditions with compressible constituents*,
International Journal for Numerical Methods in Engineering 85 (2011),
1705–1736, DOI [10.1002/nme.3051](https://doi.org/10.1002/nme.3051).
The 2010 online-publication date and 2011 journal year refer to the same work.

The author supplied the publisher-layout PDF for private source verification.
Its SHA-256 is
`4327345bb5e8c179323f5140ae0024446f88efba0bd9533abe49be99e2d9bf9e`
(543318 bytes). The PDF is not part of the publicly redistributed source
package. Original printed pp. 1711–1713 were inspected, including the notation
and definitions adjacent to Eq. (29); density definitions appear on p. 1708.

## Claim and correspondence

Claim: the elastic first Piola stress correspondence in
`paper/sections/gajo_equivalence_appendix.tex`, immediately preceding
`eq:gajo-double-prime-notation-map`, agrees with the original Eq. (29).
Citation key: `gajodenzer2011`. Verdict: **supports**, for matched logarithmic
volumetric and isochoric elastic laws.

Their total first Piola stress is `S`, their intrinsic mineral-volume ratio
`J_s` is our `bar J`, and their reference solid fraction `1-n0` is our
`phi_s0`. Their Eq. (29), printed p. 1712, writes the total stress as the
pressure-independent drained tensor minus `alpha J p_w F^{-T}`, with
`alpha = 1 - J_s K/(J K_s)`. The adjacent definition of the double-prime
tensor contains the drained logarithmic volumetric and neo-Hookean isochoric
terms. It therefore maps to our drained `P''_d`, not our pressure-dependent
composed-energy derivative `P''`.

Our existing relation `P'' = P''_d + (B-alpha)pJ F^{-T}` gives the same total
stress after subtracting `BpJ F^{-T}`. No stress equation needs correction.
Original Eqs. (26)–(28) also recover the scalar mineral equation at the elastic
state. Differentiating it verifies `B = alpha + p d(alpha)/dp` at fixed
deformation. The dimensionless coupling fraction within original Eq. (32),
using definitions in Eq. (34), reduces to this same `B`; the entire rate
coefficient includes additional fluid and configuration factors and is not
itself equal to `B`.

The complete elastic solid-energy comparison continues to cite Gajo (2010),
Eq. (3.39), including its coupling term. Full tensor equivalence requires
matched isochoric laws; total-energy equality also requires matched fluid
energy and reference chemical potential. Plastic extensions remain attributed
to the separate Gajo (2011) IJSS article. This check does not establish identical
plastic trajectories, audit all dynamic tangent entries, or validate the model
against experiments.

## Verification and disposition

Independent symbolic substitutions checked the original total-stress reduction,
the mineral residual, the pressure derivative, the rate-coupling fraction, and
the previously derived complete volumetric solid-energy identity. All passed.
The manuscript now cites original Eq. (29) directly; the successor response
removes the obsolete unavailable-source qualification. Earlier failed retrieval
records remain unchanged as historical records. Submission-baseline identity
is recorded separately in the baseline provenance file.
