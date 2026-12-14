# Independent beam reference benchmarks

This document records closed-form reference cases used to cross-check
FacadeKit's elastic beam routines. Inputs are in SI units. Loads act downward;
support reactions are positive upward; sagging moment is positive and hogging
moment is negative. These are mechanics benchmarks, not code-design checks.

## 1. Simply supported beam with an eccentric point load

For span \(L=4\,m\), point load \(P=1,200\,N\) at \(a=1\,m\) from the
left support, and \(b=L-a=3\,m\):

\[
R_A=\frac{Pb}{L}=900\,N,\qquad
R_B=\frac{Pa}{L}=300\,N
\]

The maximum moment occurs under the point load:

\[
M_{\max}=\frac{Pab}{L}=900\,N\cdot m
\]

For the segment to the right of the point load, let \(r=L-x\). The
Euler-Bernoulli deflection is

\[
\delta(x)=\frac{Pa r(L^2-a^2-r^2)}{6LEI}
\]

Setting the derivative to zero gives

\[
r=\sqrt{\frac{L^2-a^2}{3}},\qquad
x=L-r=1.763932\,m
\]

With \(E=200\,GPa\) and \(I=8\times10^{-6}\,m^4\), the maximum downward
deflection is approximately \(0.698771\,mm\).

## 2. Cantilever with an internal point load

For a cantilever of length \(L=3\,m\) with \(P=1,200\,N\) at
\(a=1\,m\) from the fixed end:

\[
V_0=P=1,200\,N,\qquad
M_0=Pa=1,200\,N\cdot m
\]

The free-end deflection is

\[
\delta_L=\frac{Pa^2(3L-a)}{6EI}
\]

For \(E=200\,GPa\) and \(I=8\times10^{-6}\,m^4\), this gives
\(\delta_L=1.000\,mm\).

## 3. Two equal continuous spans, both fully loaded

For two equal spans of length \(L=4\,m\), each carrying
\(w=1,000\,N/m\), with simple vertical supports at all three nodes:

\[
R_A=R_C=\frac{3wL}{8}=1,500\,N,\qquad
R_B=\frac{5wL}{4}=5,000\,N
\]

The internal support moment is

\[
M_B=-\frac{wL^2}{8}=-2,000\,N\cdot m
\]

For the first span, integrating the elastic curve with zero vertical
displacement at both supports and continuous rotation at the internal support
gives

\[
\frac{\delta(z)}{wL^4/(EI)}
=\frac{z}{48}-\frac{z^3}{16}+\frac{z^4}{24},
\qquad z=\frac{x}{L}
\]

The interior stationary point is
\(z=(1+\sqrt{33})/16=0.421535\). With
\(E=200\,GPa\), \(I=8\times10^{-6}\,m^4\), the reference maximum downward
deflection in each span is approximately \(0.866579\,mm\), at
\(x=1.686141\,m\) from the left end of that span.

## 4. Two equal spans, first span loaded only

For the same two-span geometry, with full-span UDL \(w\) on span AB and no
load on span BC, the three-moment equation with \(M_A=M_C=0\) gives

\[
M_B=-\frac{wL^2}{16}
\]

Span equilibrium then gives

\[
R_A=\frac{7wL}{16},\qquad
R_B=\frac{5wL}{8},\qquad
R_C=-\frac{wL}{16}
\]

For \(w=1,000\,N/m\) and \(L=4\,m\), the reactions are
\(1,750\,N\), \(2,500\,N\), and \(-250\,N\), respectively;
the internal support moment is \(-1,000\,N\cdot m\). The negative end
reaction is an uplift tendency in this idealised continuous-member model and
may require a hold-down or a different support idealisation in a real detail.

## Verification scope

The numeric cases above are implemented in
\`tests/test_reference_benchmarks.py\`. They independently check reactions,
support moments, peak moment, and selected deflection values/locations. The
separate partial-load tests check global equilibrium and patch superposition;
additional independent closed-form patch benchmarks remain future work.

These comparisons do not validate wind-code inputs, aluminium resistance,
section classification, connections, local buckling, or project-specific
boundary conditions. Independent structural review is still required.
