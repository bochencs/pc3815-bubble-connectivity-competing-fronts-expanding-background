## 7. The sharp order of the first correction

Use the model and notation of [§6](PROOF.md), for fixed positive intensities and fixed $0<\kappa\le1$. There are constants $0<c_1<c_2$ and $u_0$ depending only on these parameters such that for $u\ge u_0$
\[
 c_1 u^d\le C u^4+\log Q(u)\le c_2 u^d,\qquad
 d=\begin{cases}3,&b\le\lambda,\\2,&b>\lambda.\end{cases}          \tag{A}
\]
Thus the correction drops by a power beyond the transition in the leading formula. Constants need not be uniform as $b/\lambda$ tends to one. We give a proof. All arguments take place on the unit cones with intensities multiplied by $u^4$. The absence of a primary-secondary causal pair is the event in §6.2.

### 7.1 Upper bound on the correction when $b\le\lambda$

Given the secondary configuration define on $[-1,1]^3$
\[
 f(x)=\max(0,\max_{(t,y)\text{ secondary}}(t-|x-y|)),
\]
using zero for the empty process. This is 1-Lipschitz and between zero and one. Every secondary point satisfies $t\le f(y)$. There can be no primary point with $s<f(x)$. Approximate $f$ to uniform error $\eta=4/n$ by rounding down to multiples of $1/n$ on a cubic lattice of mesh $1/n$ and extending by a nearest site value, with ties settled deterministically. There are at most $(n+1)3^{(2n+1)^3-1}$ possible rounded fields. Along a spanning tree, adjacent site indices differ by at most one.

For each such field $g$ the event requires the absence of primary points below $g-\eta$ within $D_1$ and secondary points above $g+\eta$ within $D_\kappa$. On a vertical line the missing part of the secondary interval left by these two voids has length at most $2\eta$. Because $b\le\lambda$ and $D_\kappa\subset D_1$, the sum of intensity-weighted void volumes before multiplication by $u^4$ is at least $b|D_\kappa|-16 b\eta=C-16b\eta$. Take $n=\lceil u\rceil$ and apply a union bound.

### 7.2 Upper bound on the correction when $b>\lambda$

Set
\[
 L=(b/\lambda)^{1/3}>1,\qquad
 A=\frac{\kappa L}{1-\kappa+\kappa L},\qquad B=A/L.
\]
In radial coordinates $r=|x|$ use the time coordinate $z=t+r$ for **both** processes. The primary range is $r<z<1$ on $0<r<1$. The secondary range is $r<z<H(r)=1-(1/\kappa-1)r$ on $0<r<\kappa$. The minimizing void of §6 costs $C$. Its primary portion is $z<A$ on $r<A$, and its secondary portion is $z>A$ on $r<B$ since $H(B)=A$ (for $\kappa=1$ this latter void is empty). Discard the process points outside the corresponding radial ranges, retaining all times inside these ranges.

Fix $1<q<L$. Divide radii into matched shells with outer primary radius $R_j=A q^{-j}$, $j=0,1,\ldots$,
\[
       R_j/q<r_P<R_j,\qquad R_j/(qL)<r_S<R_j/L .
\]
Use only shells with $uR_j\ge1$. Omitting still smaller shells costs at most $O(u)$ in the total exponent since their spacetime volume is $O(u^{-3})$. Ignore all interactions between shells. Directions on both shells have the same finite partition. Set $n=\lceil uR_j\rceil$, subdivide each of the six faces of $[-1,1]^3$ into $n^2$ squares, and project radially to the sphere. There are $N=6n^2$ cells, connected by side adjacency, each of solid angle comparable to $1/n^2$. Neighboring cells together have diameter at most $c/n$. These facts follow from the radial projection on a face, with area Jacobian $|x|^{-3}$ bounded above and below there. Boundaries have probability zero.

In a cell $i$ of solid angle $\sigma_i$ the primary and secondary masses per unit $z$ before time clipping are equal,
\[
 w_i=u^4\sigma_i\lambda R_j^3(1-q^{-3})/3
     =u^4\sigma_i b(R_j/L)^3(1-q^{-3})/3 .
\]
Use a time mesh of size $\Delta=1/(u^2 R_j)$. Then $w_i\Delta$ is bounded above and below by fixed positive constants. For positions in the same or adjacent cells,
\[
 |x_P-x_S|-(r_P-r_S)
 \le\frac{r_P r_S|n_P-n_S|^2}{2(r_P-r_S)}
 \le c'R_j/n^2\le c'\Delta ,
\]
where $n_P,n_S$ are directions and $r_P-r_S\ge (1/q-1/L)R_j>0$.

Let $P_i$ be the minimum primary $z$ in the cell, or one if absent, and $S_i$ the maximum of $R_j/L$ and all observed secondary values of $z$ in that cell. This floor lies above the secondary spatial radii in the shell and below all primary radii. No causal pair implies $S_i\le P_k+c'\Delta$ for $k=i$ and all neighbors $k$ of $i$. Round $P_i$ down to $a_i\Delta$ and $S_i$ up to $d_i\Delta$, using integer indices. On this event
\[
 d_i\le a_k+D\quad(k=i\text{ or a neighbor}),\qquad
             e_i=a_i+D-d_i\ge0,                                  \tag{B}
\]
where $D=\lceil c'\rceil+2$.

For fixed arrays, absence of primary marks below the rounded lower threshold and of secondary marks above the rounded upper threshold costs at least
\[
                 F_j+\sum_i w_i\Delta(a_i-d_i)                     \tag{C}
\]
in the exponent, where $F_j$ is the minimizing void cost times $u^4$ on these matched shells. Indeed the primary time length is at least $a_i\Delta-r_P=(A-r_P)+(a_i\Delta-A)$ since $a_i\Delta\le1$. The secondary length is at least $H(r_S)-d_i\Delta=(H(r_S)-A)+(A-d_i\Delta)$ since $d_i\Delta\ge R_j/L\ge r_S$. The zero used for a negative time length only improves these lower bounds. Integrate and use the matched weights.

Here is the count which avoids a logarithmic loss for each cell. By (B) the nonnegative differences $e_i$ cost at least $c_0\sum_i e_i-O(N)$ in excess of $F_j$, for a fixed $c_0>0$. Also $a_i-a_k\le e_i$ on every directed neighbor edge. Thus on a fixed spanning tree
\[
                    \sum_{ik\text{ tree edge}}|a_i-a_k|
                                      \le4\sum_i e_i
\]
by degree at most four. Use half the excess cost for the differences $e_i$, and the other half for the tree increments of $a_i$. These data and one root value determine all arrays. Summing the Poisson void bounds over these indices is bounded by
\[
 e^{-F_j+O(N)}(1+1/\Delta)
 \left(\sum_{e\ge0}e^{-c_0 e/2}\right)^N
 \left(\sum_{k\in\mathbb Z}e^{-c_0|k|/8}\right)^{N-1}.
\]
Only admissible arrays require the void estimate. Dropping their constraints afterwards in the sum gives the displayed upper bound. The marked regions for different shells are disjoint within each process, and the processes are independent. Multiplying these bounds costs $O(\sum_j (uR_j)^2)+O((\log u)^2)=O(u^2)$ in the log. The shells together account for $C u^4-O(u)$, as required.

### 7.3 Positive lower bounds of the same order

Use ordinary Jensen convexity of the exponential. For $b\le\lambda$ condition on the primary process. The conditional void probability is
\[
 e^{-b|D_\kappa|u^4}\exp\{bu^4 V_{\rm free}\},
\]
where $V_{\rm free}$ is the spacetime volume of points in $D_\kappa$ whose primary past is empty. Its expectation is at least $c/u$. Take the time interval $[0,1/u]$ and positions of radius below $\kappa/2$ for $u\ge2$. At time $t$ the past cone is empty with probability $\exp(-\lambda u^4 Vt^4/4)\ge\exp(-\lambda V/4)$. Jensen gives the order $u^3$.

For $b>\lambda$ and $\kappa<1$, first require the primary process to avoid $z<A$, leaving a fresh process outside. Secondary points with $z\le A$ are then automatically free. The probability of this primary void times the cost of excluding all secondary points with $z>A$ is exactly $e^{-Cu^4}$. Conditioning instead on the actual remaining primary configuration recovers a factor $\mathbb E\exp(bu^4 V_{\rm extra})$, where $V_{\rm extra}$ is the free volume also having $z>A$. Take
\[
 B/4<|y|<B/2,\qquad A<t+|y|< A+u^{-2}
\]
in the secondary cone. This region has volume comparable to $u^{-2}$ for large $u$ since $H(B/2)>A$. Every possible primary predecessor $(s,x)$ in the remaining process has
\[
 A\le s+|x|< A+u^{-2},\qquad
       |x-y|+|y|-|x|<u^{-2}.
\]
The corresponding allowed spatial volume is $O(u^{-2})$ uniformly in $y$. Indeed for any vectors $z,y$ with $|y|$ bounded below and $|z|$ bounded above, a triangle defect $|z|+|y|-|z+y|<\eta$ implies
\[
                       |z|(1-\widehat z\cdot\widehat y)\le C\eta
\]
by squaring and bounding the sum of the two lengths involved, ignoring the single point $z=0$. Integrating the polar cap area bound $C\min(1,\eta/|z|)$ in bounded radial shells gives spatial volume $O(\eta)$. Apply this with $z=x-y$, $\eta=u^{-2}$. The allowed time length is at most $\eta$ too. Hence each such secondary point has probability bounded below by a positive constant of remaining free, since its remaining predecessor volume is $O(u^{-4})$. Jensen yields the order $u^2$.

Finally let $b>\lambda$, $\kappa=1$. Condition on the secondary configuration and reverse the last argument. The baseline is now the absence of every primary in $D_1$, of probability $e^{-Cu^4}$. A primary point is free if it has no secondary successor there. Take
\[
 1/4<|x|<1/2,\qquad 1-u^{-2}<s+|x|<1 .
\]
Any possible successor $(t,y)$ must have $1-u^{-2}<t+|y|<1$ and $|x-y|+|y|-|x|<u^{-2}$. For this triangle defect use the following direct estimate. The identity
\[
 |x-y|^2-(|x|-|y|)^2=2|x||y|(1-\widehat x\cdot\widehat y)
\]
and the bound $|x-y|<|x|-|y|+u^{-2}$ give $|y|(1-\widehat x\cdot\widehat y)\le C u^{-2}$. The bounded radii and time length again give successor volume $O(u^{-4})$. The mean primary free volume is at least $c/u^2$, giving the Jensen gain of order $u^2$. This proves (A).

At the boundary $3\log a=Cu^4+o(u^d)$ the mean physical volume outside the terminal phases therefore grows without bound, despite the vanishing comoving residual. If $Cu^4-3\log a$ tends to positive infinity faster than $u^d$, that physical volume vanishes.
