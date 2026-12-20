# Bubble connectivity and competing fronts on an expanding background

## 1. The result for PC-3815

We specify a thermal front model and solve the [question](problem.json) in it. Expansion, temperature, birth rates and speeds can all vary. The first set of phases shares one speed at a given time. A second set of fronts can have a different, slower speed. They can start only in previously converted regions, cross interfaces between the first products, and compete for the final outcome. We neglect front thickness, nucleation size, local hydrodynamic deflection and spatial temperature inhomogeneities. Homogeneous expansion and cooling can be prescribed or obtained from a closed feedback law.

Three features matter here.

* For bounded observation times we give **two finite tests**. Under the effective integration and interval assumptions of §3.3 they locate the infinite-space connectivity onset to any prescribed absolute accuracy whenever onset occurs in finite time. The tests terminate away from at most one critical time after nucleation begins. This avoids an uncontrolled extrapolation from a periodic box. In a large comoving cube the crossing probability tends to zero below this time and to one above it. We make no assertion about the crossing probability at the critical parameter itself.
* The onset fraction is a computable functional of the entire thermal history under these conditions. In explicit examples with smooth rates on the very same expanding background we certify that this fraction can be below $0.000004$, or above $0.004$, with disjoint bounds. Already four pulses suffice for a rigorous upper bound below $0.672$. We give the parameters, estimates and a check using finite arithmetic. The extreme histories are mathematical examples with separated scales.
* For competition and further conversion we give exact spatially correlated evolution, including a case where replacing a random nucleation volume by its mean gives a provably incorrect completion probability. We derive criteria for comoving and physical completion, an exact decay exponent and a change of power in its first correction.

Earlier work includes the general cosmological context and static prescription of [Athron et al., §4.7](https://arxiv.org/abs/2305.02357), and [Qian, PC-3815 #3181, revision 2](https://github.com/OpenRSI-Foundation/physics-commons/issues/3181). Qian treats expansion by a Boolean model with power-law examples, finite-size estimates, an implicit infinite-volume criterion, marked primary phases and local relaxation. We build on that reduction. Nonuniversality of critical covered volume for random balls is classical [Meester, Roy & Sarkar (1994)](https://doi.org/10.1007/BF02186282). We require finite separating tests and quantitative time histories. Our supercritical construction adapts the dynamic exploration, face argument and sprinkling method of [Dembin & Tassion, v1, §§5–6](https://arxiv.org/abs/2209.00999v1). We spell out an elementary bounded-radius version with entirely finite inputs to the test. Its theoretical termination does not imply that evaluating large multiple integrals close to threshold is economical.

## 2. The model and the scalar diagnostics

Let proper time start at zero, with $a(t)>0$ increasing, temperature $T(t)>0$, and wall speed $0<v(t)\le1$ in units of light speed. Write
\[
 u(t)=\int_0^t v(s)/a(s)\,ds,\qquad
 \gamma_i(u)=\frac{a(t)^4}{v(t)}\Gamma_i(T(t)),\qquad
 \gamma=\sum_i\gamma_i .
\]
An integrable initial singularity is allowed. Assume finite $u$ and locally integrable comoving intensities on every bounded time interval, with strict growth of $u$. First-stage candidates are independent Poisson processes on $\mathbb R^3\times\mathbb R_+$ in space and clock $u$, of intensity $\gamma_i(s)\,d^3x\,ds$. Thus the physical rate is $\Gamma_i$ per unit physical volume in the parent phase per proper time. The wall from $s$ has comoving radius $u-s$. An initial point stays false until reached. First arrival wins the primary label $i$, and an interface between different products then stays fixed in comoving space until secondary conversion. Ties have measure zero. At each point the winner minimizes $s+|x-y|$ over candidates $(y,s)$. A rejected birth can never win since a candidate already reaching its location arrives anywhere else at least as soon by the triangle inequality. The same inequality along each winning ray ensures that the interface rule does not obstruct the winner. The secondary fronts below stay inside the first converted set.

At a fixed $u$ the converted set therefore has precisely the law of the union of balls of a spatial Poisson process marked by radii $r=u-s$, with intensity $d^3x\,\nu_u(dr)$, $\nu_u(dr)=\gamma(u-r)\,dr$ for $0\le r\le u$. Write $V=4\pi/3$,
\[
 I_i(u)=V\int_0^u \gamma_i(s)(u-s)^3ds,\quad I=\sum I_i,\qquad
 P_f=e^{-I},\qquad f_{F\to i}'=e^{-I} I_i' .                     \tag{1}
\]
These follow from the void probability in the past cone and independent first hits. The last expression denotes incidence, before later loss. A prime refers to $u$. Spatial fractions agree almost surely with probabilities in the infinite-volume limit by spatial ergodicity. Equivalently at a fixed time all observables here have finite dependence range and one may partition into finitely many independent sublattices of unit cells. The expected false physical volume in a fixed comoving window of volume $D$ is $D a^3e^{-I}$. It is not generally the realized volume in a small window. For $\varepsilon\in(0,1)$ the exact tests are
\[
 P_f<\varepsilon\quad\Longleftrightarrow\quad I>\log(1/\varepsilon),
\qquad \frac{d}{dt}\log(a^3P_f)=3\dot a/a-(v/a)I'.               \tag{2}
\]
Thus eventual strict negative logarithmic derivative requires the second term to dominate from some time on. Physical volume tends to zero exactly when $I-3\log a\to+\infty$. For mere monotonicity use the integrated difference at pairs of times. A strict tolerance is reached at a finite time iff $I_\infty>\log(1/\varepsilon)$ by monotonicity. If $u_\infty=\infty$ and any births occur, every bounded comoving window is actually covered at finite time almost surely by a single sufficiently old candidate ball. For finite $u_\infty$, $I_\infty<\infty$ leaves a positive limiting false fraction.

For prescribed, spatially homogeneous first-stage feedback one can close (1) locally. For example with radiation coefficient $c>0$, vacuum release $\Delta>0$, residual density $\rho_0\ge0$ and Newton constant $G$, take
\[
 \dot a=aH,\quad H^2=8\pi G(cT^4+\rho_0+\Delta e^{-I})/3,\quad
 c\,d(T^4)/dt=-4HcT^4+\Delta e^{-I}\dot I .
\]
The moments $M_k=\int_0^u\gamma(s)(u-s)^kds$ have $\dot M_0=a^3\sum_i\Gamma_i(T)$ and $\dot M_k=k(v/a) M_{k-1}$ for $1\le k\le3$, with $I=V M_3$. This implements instantaneous spatial mixing of the released heat and ignores any secondary latent heat. The density derivative is $-4HcT^4$. Positive initial inputs and locally Lipschitz rates and speed with $0<v\le1$ give existence on finite intervals by bounded $H$, $a$, $T$, the lower bound $T\ge T(0)a(0)/a$, and the moment equations. The connectivity analysis uses only the resulting deterministic history.

## 3. Finite connectivity tests

Freeze a time with nonzero marked intensity $\nu=\nu_u$, of finite mass and with upper radius bound $R>0$. Multiplication of the whole intensity by $z$ gives a usual bounded-radius Boolean family. Denote its critical multiplier by $z_c$. We test the actual model $z=1$. Use $\Lambda_L(x)=x+[-L,L]^3$, omitting zero centers. A connection means an occupied continuous path. Events stopped on first hitting a boundary only need centers within an additional $R$ of the search box. Distinct components in a specified finite process refer to distinct components of the entire union of its balls.

### 3.1 Lower certificate

For $L>R$ put $e_L=\Pr(\Lambda_L\leftrightarrow\partial\Lambda_{2L})$. If
\[
                        26 e_L^{1/27}<1,                         \tag{3}
\]
there is no infinite component. Tile by cubes of half-side $L$ and call the translates of this event active. They are mutually independent within any residue class modulo 3 in the three cell coordinates, by disjoint center windows. A path of $m$ distinct cells, adjacent also across edges and corners, is all active with probability at most $e_L^{m/27}$ by using a largest residue class. There are at most $26^{m-1}$ such paths per starting cell. An infinite component would give arbitrarily long such paths from one of countably many starting cells. Likewise a long occupied path of diameter exceeding $4L$ in maximum norm makes every visited cell active, by connection to a far point of that path. Hence large-cube crossings decay exponentially up to a polynomial prefactor.

If $1<z_c$ such a test exists. We use the subcritical exponential-decay theorem for bounded-radius Boolean percolation [Duminil-Copin, Raoufi & Tassion, Theorems 1 and 2](https://arxiv.org/abs/1805.00695). Rescale the radii strictly below one for the tail hypothesis. To pass from an origin bound to $e_L$, cover the inner box by $O(L^3)$ unit boxes. For any one of them an event of fixed positive probability fills it by a connected set of balls, by a finite grid and the positive intensity of radii above some positive value. By positive association, the probability of a long connection from this unit box is bounded above by the origin bound at the corresponding shorter distance divided by that positive probability. This proves $e_L\to0$. Conversely a strict test persists after slightly increasing the intensity, by finite-volume continuity, so $1<z_c$.

### 3.2 Upper certificate

Reserve a rational fraction of the intensity. Use a base intensity $\nu_0=(1-\delta)\nu$ with $0<\delta<1$ rational. Take rational $0<\theta<1$ with
\[
                 (1-\delta)(1+81\theta)<1 .                    \tag{4}
\]
Compute the following probabilities **in the base process**. Take integers $\ell>R$, $m\ge1$, $D\ge4m\ell$ and $N>2D+2R$.

* $p_j$ is the probability of connection from the origin to $\partial\Lambda_j$.
* $q$ is the probability of connection from $\Lambda_D$ to $\partial\Lambda_N$.
* $A$ is the probability that at least two distinct components of the process restricted to centers in $\Lambda_{N+R}$ meet both $\Lambda_D$ and $\partial\Lambda_N$.

A sufficient test is
\[
 \mathcal E=(1-p_\ell)^m+m(p_\ell-p_{2N})+(1-q)^{1/24}+A,\qquad
                         \mathcal E^\theta<1/25 .                \tag{5}
\]
We give details of the exploration and of why a successful choice exists throughout the strictly supercritical phase.

**A deterministic connected seed.** Suppose a compact connected set $S$ of maximum-norm diameter at least $2D$ meets $\Lambda_N(iN)$ at $x$, where $i\in\mathbb Z^2\times\{0\}$. Take a nearest planar neighbor $j$ of $i$. The desired target is $\Lambda_N(jN)$. One of the four quadrants of the correctly directed face of $\partial\Lambda_N(x)$ lies wholly inside the target. For the two transverse coordinates use displacements from zero to $N$ towards the center coordinate. The longitudinal displacement is exactly $N$ in the requested direction. For the base process centered at $x$, the chance that $\Lambda_D(x)$ fails to connect to this quadrant, using centers in $\Lambda_{N+R}(x)$, is at most $(1-q)^{1/24}$. Indeed the 24 failure events are decreasing and equiprobable, and their intersection has probability $1-q$.

Choose $m$ points of $S\cap\Lambda_D(x)$ with mutual distances at least $4\ell$ in maximum norm. This is possible by connectedness and the range of distances from $x$. The events of reaching their respective $\ell$ boundaries are independent. Failure of any specified such connection to extend from its center to distance $2N$ has probability $p_\ell-p_{2N}$. Therefore with failure probability at most the first two terms of (5), one of those points connects to $\partial\Lambda_N(x)$ using the stated center window. Except on event $A$ the component also connects to the desired quadrant in the same finite process. This proves that for **every** such $S$, in a fresh base process confined to the larger center window
\[
                       W_i=\Lambda_{3N}(iN)
\]
there is an occupied chain from $S$ to the target with failure probability at most $\mathcal E$. If $S$ already meets the target no trial is necessary.

**A trial with conditional information.** Use one independent base process everywhere. For each attempted target site $j$ use a fresh sprinkle of intensity $\theta\nu_0$ in the source window $W_i$. Each target site will be attempted at most once. Every potential window lies in $\Lambda_{4N}(jN)$. Assign to target $j$ a full sprinkle in $\Lambda_{4N}(jN)$ and restrict it to $W_i$ in the trial. At each spatial location there are at most $9^2=81$ such planar target indices, since the third index is fixed. This proves the budget in (4). The superposition with the base is dominated by the original Poisson process, using the unused deterministic intensity independently. A positive homogeneous remainder is available for an initial seed.

Start with a fixed connected seed of diameter $2D$ at the origin. At any stage let $S$ be the seed and all balls already added. Maintain that the unobserved base process outside the marks whose balls touch $S$ is fresh Poisson there, conditionally on the exploration. In $W_i$ reveal the new sprinkle only for balls touching $S$. Starting with those balls, explore the base neighbors outside the marks touching the old $S$ until closure in $W_i$. Add every found ball to $S$, including on failed trials. Only marks touching this enlarged set have been tested. The conditional property is preserved by independent increments at each step on the as yet untested region, since the next tested region is determined by the preceding reveals. The window is finite and closure needs only finitely many discoveries almost surely.

To bound success, condition first on the fresh exterior base process in this window for calculation only. Let $X$ be the base intensity of marks in $W_i$ touching the old $S$ whose ball reaches the target, directly or by a chain in this exterior. In a fresh complete base process the exact conditional probability of failure is $e^{-X}$. In any successful chain one can begin at the **last** ball touching $S$. In the trial the probability of failure is $e^{-\theta X}$ by the same description with the new sprinkle. Thus the conditional failure probability given the prior exploration is at most $(\mathbb E e^{-X})^\theta\le\mathcal E^\theta$ by concavity. We do not expose the full exterior for the actual algorithm.

**Growth.** Label the origin successful. From successful sites attempt untested nearest neighbors one at a time, declaring success if the enlarged $S$ meets the target. The tested cluster dominates the origin cluster of independent planar site percolation of density $24/25$ with forced open origin, by using a fresh uniform at each trial to couple its conditional success to an independent open indicator. For an infinite search use breadth first order. More precisely the **successful** cluster contains that independent open cluster, irrespective of any tests from other successful neighbors. The seed can be taken as an actual connected covering of $\Lambda_D$ by a finite number of remainder balls, an event of fixed positive probability via a finite mesh. Condition on those balls, confined to centers in $\Lambda_{D+R}$, and take the covering component as seed. The independent site cluster reaches arbitrary distances with positive probability. Indeed the surrounding vacant star-circuit bound $\sum_{k\ge3}(k+1)(8/25)^k<1$ follows by tracing the exterior of the finite open cluster and counting walks meeting a ray within $k$ steps. An infinite growth yields an unbounded connected occupied component. The strict slack in the intensity budget also proves $z_c<1$.

**Finite cube crossings.** In the site square $[-n,n]^2$ the independent seed reaches some side with probability bounded below uniformly in $n$. By symmetry each specified side has probability at least a quarter of this bound. The two events for opposite sides occur jointly with probability bounded below by positive association. From one reached site on each side require a further 16 open sites straight outward, at an additional fixed cost, using only sites outside the square. Run the comparison on this finite set of sites (allow the extensions at every possible exit). With a probability uniformly bounded below, the physical connected set then meets both longitudinal planes beyond distance $(n+14)N$, stays within transverse width $(n+5)N$ of the central line, and in the third coordinate within $5N$ of its plane. These margins follow from the target half-side $N$, the fixed source windows and radius bound. For a large cube of half-side $L$ take $n=\lfloor L/N\rfloor-7$. Truncate the path at the two actual faces to obtain a crossing inside the cube. Repeat the construction in disjoint slabs with plane spacing $12N$, using only centers within $5N$ of each plane. The number of independent trials grows linearly in $L$, so the probability of a crossing tends to one.

**Completeness of the upper test.** If $z_c<1$ choose a rational $\delta$ small enough that the base is supercritical, and then $\theta$ as in (4). The infinite component is unique almost surely by the bounded-radius Boolean uniqueness theorem of Meester & Roy, also used in [Dembin & Tassion, v1, Lemma 6.3](https://arxiv.org/abs/2209.00999v1). Its probability of containing the origin is positive, since it contains an open ball and the process is stationary. For any desired error first take $m$ large, using $p_\ell\ge p_\infty>0$. Then take $\ell$ large so $m(p_\ell-p_\infty)$ is small. Next take $D$ large so that a unique infinite component hits $\Lambda_D$ with probability arbitrarily close to one, giving the required lower bound on $q$ for all large $N$. Finally $A\to0$ at fixed $D$. Only finitely many balls intersect the inner cube. In the full process the bounded components among them eventually cannot reach the outer boundary. All those in the infinite component are joined by finitely many finite paths among their balls, eventually inside the center window. Bounded convergence proves the assertion. The choices make (5) hold.

### 3.3 Computing onset

The probabilities used above are finite. Condition on the Poisson count in the indicated center window and bound the omitted upper tail by the Poisson tail or a factorial bound. The remaining tests are finite graphs on intersecting balls with incidence to points, boxes and their boundaries. For computable piecewise continuous histories with effective integration and interval bounds, use box subdivision in birth times and centers, charging all unresolved cells to upper bounds only. The indicator discontinuities have measure zero by the continuous spatial densities and nonzero radii almost surely. Thus arbitrary absolute precision is obtained. Equivalent algorithms handle finitely many atoms at strictly positive radii. This is a terminating procedure for each strict probability inequality by increasing precision in parallel with the other parameter choices. No convergence rate for a near-critical simulation is used.

Put $t_p=\inf\{t:\text{the frozen set percolates almost surely}\}$ with $\inf\varnothing=+\infty$. If $u_2>u_1>0$, all earlier radii are increased by at least the factor $u_2/u_1$, and new candidates can only help. Dilation of radii at fixed centers by a factor $d$ is equivalent for connectivity to multiplying center intensity by $d^3$. Therefore
\[
                      z_c(u_2)\le(u_1/u_2)^3 z_c(u_1) .          \tag{6}
\]
In particular $z_c=1$ is possible at most once. There is strict subcriticality near the start by the expected-neighbor criterion $8V u^3\int_0^u\gamma<1$. Times with no births are covered by the same test. Above any finite onset the strict upper test eventually succeeds and below it the strict lower test eventually succeeds. Dovetail both tests at all rational times, retaining certified lower and upper times. For any finite onset and requested positive absolute error this terminates with a bracket of smaller width, even if a critical time is rational. Evaluate the continuous monotone (1) at the bracket ends to bracket $P_f(t_p)$ to any requested precision. A horizon with infinite onset can have a critical limiting radius law approached from below. In general there is no promise to decide an exact equality of arbitrary computable real inputs in finite time. For each finite horizon the tests yield the onset clipped to that horizon to any given accuracy by using the horizon as the initial upper endpoint.

## 4. Certified departures from the static fraction

### 4.1 A subcritical union on many scales

Take $D_0=10^8$ and $R_j=D_0^{1-j}$, $1\le j\le n$. Independently at each scale take intensity $.1/(V R_j^3)$ and any radius distribution bounded by $R_j$. We prove that the whole union is strictly subcritical for **every finite** $n$. This quantitative estimate is useful because the number of scales need not be taken to a limit.

For a tail of scales whose largest is $R$, use $L=4096$ and $e=\Pr(\Lambda_{LR}\leftrightarrow\partial\Lambda_{2LR})$. We prove $e<10^{-90}$ by induction starting from the smallest scale. Rescale the largest to one. Set $d=.02$. A path across the indicated annulus may be stopped at its first exit. Either there is a connected smaller-scale path inside the outer box of maximum-norm diameter at least $d$, or this crossing requires a chain of distinct largest-scale balls inflated to radius $1+d$. Indeed a segment between consecutive large balls through the smaller union can bridge a Euclidean gap of at most $\sqrt3 d<2d$. Inflating at both ends by $d$ therefore suffices. The first and last large centers then lie within maximum-norm distance $1+d$ of the respective starting and ending points. Loops of large balls can be erased. One may work with a finite chain of balls or a piecewise linear path, by local finiteness and convexity.

In the second case the initial center is in $\Lambda_{L+2}$ and the centers must span at least $L-4>2000\cdot2(1+d)$ in maximum norm. By factorial moments, the probability is at most
\[
              [2(L+2)]^3[.8(1+d)^3]^{2000}<4\,10^{-131}.        \tag{7}
\]
The initial intensity is bounded by one, and each step contributes the intensity times the volume of the enlarged neighbor ball.

In the first case tile by cells of half-side $L/D_0$. A smaller path of this diameter visits a chain containing a simple subpath of at least 200 cells, since $dD_0>2L\cdot200$. Every visited cell is active for the smaller scales by the diameter argument in §3.1. By induction and the residue classes there the probability is at most
\[
           (2D_0+3)^3\,26^{199}\,(10^{-90})^8<4\,10^{-414}.      \tag{8}
\]
The factor in front counts possible starts touching the outer box. When the smaller process is empty just use (7). This proves the induction and (3).

### 4.2 Thermal histories

Choose $v=1/2$, $a=1+u$, $T=1/a$. Proper time is $t=2u+u^2$. For each $j$ take a smooth nonnegative pulse $\gamma_j$ supported in $[2-R_j,2-.999R_j]$, of integral $.1/(V R_j^3)$. For example rescale a normalized smooth bump proportional to $\exp[-1/(x(1-x))]$ on $(0,1)$. They may all nucleate the same phase. These are ordinary temperature laws
\[
             \Gamma_j(T)=\tfrac12 T^4\gamma_j(1/T-1).
\]
There are no other births. At $u=2$ the previous proof applies, and $I\ge.1n(.999)^3$. At $u=2+2.8R_n$ even the last pulse alone percolates. To see this, put $r=3.799 R_n$, a lower bound on its radii. Place a triangular lattice of spacing $.75r$ in a plane and erect disjoint prisms with its Voronoi hexagons as bases and height $1.15 r$, centered on that plane. Centers in neighboring prisms are at distance at most
\[
 r\sqrt{[.75(1+2/\sqrt3)]^2+1.15^2}<2r.
\]
Prisms contain independent Poisson counts. Their chance of occupancy is
\[
  1-\exp\left[-\frac{.1(3.799)^3}{V}
             \frac{\sqrt3}{2}(.75)^2(1.15)\right]>.5196.
\]
This is strictly above the independent triangular site threshold $1/2$, e.g. [Smirnov & Werner, §1](https://arxiv.org/abs/math/0109120). These sites alone imply percolation. Hence
\[
 \begin{split}
 2\le u_p\le 2+2.8 R_n,\qquad
 .1n(.999)^3\le I(u_p)\le
      .1[3.8^3+(n-1)(1+2.8/D_0)^3].                              \tag{9}
 \end{split}
\]
In particular the following are rigorous outward bounds, with no fitted critical exponent.

| Pulses $n$ | Lower bound for $P_f(t_p)$ | Upper bound for $P_f(t_p)$ |
|---:|---:|---:|
| 1 | .00413 | .906 |
| 4 | .00306 | .672 |
| 6 | .00251 | .550 |
| 64 | .00000760 | .00170 |
| 128 | .0000000126 | .00000287 |

For $n\ge2$ the derivative $I'(2)\ge.3(.999)^2/R_n>1$ already exceeds $3a'/a$. It stays larger thereafter because $I'$ increases while $3a'/a$ falls. For $n=64$ the system has already attained the tolerance $.002$ and permanent mean physical shrinkage at a strictly subcritical time. Any smaller tolerance can be handled by increasing $n$. It follows also that a false fraction of $.71$ can be reached strictly before connectivity, at a time with no infinite component.

**Expansion alone can change the conclusion.** Keep all 128 physical laws $\Gamma_j(T)$, $v$ and $T=1/a$. Change $a$ only after $u=1.1$, then use $a=2.1+.1(u-1.1)$. Proper time in each history is determined by $dt/du=2a$. The first pulse is unchanged. No later pulse starts by $u=4.8$, where the first alone percolates. The one-pulse lower bound therefore applies at onset. The two histories with identical rates as functions of temperature have disjoint intervals in (9). The slope change can be smoothed near $1.1$ without changing the argument.

**The opposite completion failure.** Use the single comoving pulse above with $a=(1-u/5)^{-1}$ for $0\le u<5$, $T=1/a$ and $v=1/2$, choosing $\Gamma(T)=vT^4\gamma_1(5(1-T))$. This is exponential expansion in proper time. There is percolation by $u=4.8$, yet $I_\infty\le .1(5-1)^3=6.4$, $P_f(\infty)>.0016$ and the tolerance $.001$ is never attained. The bounded $I'$ cannot offset $3a'/a=3/(5-u)$ at late times. Thus the expected false physical volume grows without bound. For an individual bounded sample there is even a strictly positive probability that no candidate ever intersects it, by finiteness of the total intensity of all candidates in its enlarged comoving window.

The large range of length scales in (9) would be an important physical limitation on its use. The inequalities establish failure of a universal threshold and quantify the dependence on the supplied expansion and radius law. They do not estimate a transition temperature for a particular particle model.

## 5. Secondary fronts and correlated phase fractions

Let $g_s(x)\in\{F,1,\ldots,k\}$ denote the primary label computed ignoring all secondary changes, with $g_s(x)=F$ before primary conversion. Set an absolutely continuous second clock $w$ with $0<w'\le1$ almost everywhere in $u$ units. The terminal labels are $j\in\mathcal J$. In intermediate phase $i$ allow births of $j$ at rate $b_{ij}(s)$ per comoving volume and $du$, independently conditional on the primary history. The corresponding physical rate is $v b_{ij}/a^4$. Zeros specify forbidden nucleations. At secondary arrival **any** intermediate phase converts. All terminal fronts have radius $w(u)-w(s)$ at time $u$ from a birth at $s$ and stop against other terminal fronts by first secondary arrival, with no reverse conversions. This permits motion across the primary interface at the prescribed secondary speed. It models products with common terminal accessibility even when some primary phase cannot nucleate any terminal phase locally. Equalities of arrival times have zero probability at a fixed point.

A secondary proposal in the shadow primary phase $g_s$ is valid for computation even if that phase has since converted to a terminal one. The earlier terminal winner in that case reaches every potential target no later. Its future cone, like every secondary cone, stays inside the primary union by the speed inequality. These two containment arguments justify generation from the shadow labels followed by first arrival and reproduce the stated physical rejection rule. In particular all dependencies from competition and support restriction are included.

For the origin define random functions of the primary process
\[
 H_j(u)=\int_0^u\int_{|x|\le w(u)-w(s)}
                       b_{g_s(x)j}(s)\,d^3x\,ds,\qquad
 b_{Fj}=0,\quad H=\sum_j H_j .
\]
Write $f_i$ for intermediate fractions and $q_j$ for terminal fractions. Then
\[
 \begin{split}
 f_i(u)&=\mathbb E[{\bf1}_{g_u(0)=i} e^{-H(u)}],&
 q_j(u)&=\mathbb E\int_0^u e^{-H(s)}\,dH_j(s),\\
 f_i'(u)&=e^{-I}I_i'-\mathbb E[{\bf1}_{g_u(0)=i}e^{-H}H'],&
 q_j'(u)&=\mathbb E[e^{-H}H_j'] .                                \tag{10}
 \end{split}
\]
All start at zero. Conditional Poisson void and first arrival give the first line. The derivative of the label indicator in the intermediate fraction contributes ordinary primary incidence because $H=0$ at primary arrival by containment and continuity. The rest follows by the product rule integrated over time. For locally bounded rates and absolutely continuous $w$, the derivatives hold almost everywhere by spherical integration, with $H_j'$ given by replacing the spatial ball integral by $w'(u)$ times its boundary integral. In particular $\sum_i f_i+P_f=\mathbb E e^{-H}$ and $\sum_j q_j=1-\mathbb E e^{-H}$.

This is a closed prescription. For example, to evaluate the needed joint primary label law at a list of space-time points, generate primary Poisson candidates only in the union of their backward cones and compute the winning labels. For the whole functional at horizon $u$, all required primary candidates lie in $|y|\le u-s$ at time $s$ by the speed condition. One can evaluate (10) directly or generate a second homogeneous-in-space Poisson list in that cone with candidate labels $(i,j)$ at rate $b_{ij}$, retaining each when the shadow label is $i$. Sorting arrival times and testing eligibility are finite operations. Conditional count expansion and truncation give absolute error enclosures as in §3.3. For computable piecewise continuous inputs with effective integration, strictly increasing clocks and time densities, the unresolved volume at strict comparisons tends to zero. In particular this solution uses the full spatial dependencies and does not assume a product of phase fractions at separated points.

For a specified terminal subset $J\subset\mathcal J$ define
\[
          B_J(u)=\mathbb E e^{-H(u)}+\sum_{j\notin J}q_j(u)
                      =1-\sum_{j\in J}q_j(u).                  \tag{11}
\]
The exact tolerance test is $B_J<\varepsilon$. The physical residual has strictly negative derivative where $\sum_{j\in J}\mathbb E[e^{-H}H_j']>3(a'/a)B_J$. Completion with vanishing comoving residual is equivalent to both $H_\infty=\infty$ almost surely and zero terminal incidence outside $J$ at all times, by monotone convergence of cumulative fractions. A finite interval of positive integrated expected outside intensity already prevents exact completion into $J$, since $e^{-H}$ is positive at every finite time. The physical residual vanishes iff $a^3 B_J\to0$. Boolean connectivity still refers to the union of all nonfalse products, not to connectivity inside a single color.

### 5.1 A one-dimensional test for completion through all channels

Suppose all intermediate labels have total secondary intensity between $c b(s)$ and $C b(s)$, $0<c\le C<\infty$, allowing different channel proportions or even disjoint terminal types. Assume $b$ locally integrable, and set
\[
             D(u)=V\int_0^u b(s)(w(u)-w(s))^3ds .
\]
Then completion into the full terminal set is equivalent to $I_\infty=\infty$, $D_\infty=\infty$ and temporal overlap $\int b(s)(1-e^{-I(s)})ds>0$. The latter is automatic given the other two except possibly when $w_\infty=\infty$ and $\int b<\infty$. Necessity follows from $P_f\le\mathbb E e^{-H}$ and $H\le C D$. For sufficiency, the missing primary volume in this weighted secondary cone has expectation $V\int b(s)(w(u)-w(s))^3 e^{-I(s)}ds$. If $w_\infty<\infty$ or $\int b=\infty$, its ratio to $D$ tends to zero. In the bounded-clock case the contribution from any fixed prefix stays bounded. For unbounded clock and divergent $\int b$, $D/w(u)^3\to\infty$ by monotone convergence, whereas the prefix divided by $w(u)^3$ stays bounded. The remaining ratio is at most the false fraction at the end of that prefix. Thus $H\to\infty$ in probability and by monotonicity almost surely.

There is one qualification when $w_\infty=\infty$ but the total secondary attempt intensity in time is finite. One must have **temporal overlap**, namely a finite interval on which $\int b(s)(1-e^{-I(s)})ds>0$. Without any overlap there are no actual secondary births, despite $D_\infty=\infty$. With overlap, the true eligible proposals in that finite interval have positive spatial density almost surely by ergodicity, and any one such proposal covers the origin at finite later time. Equivalently $H_\infty=\infty$ by the conditional void formula. Thus the equivalence in this paragraph includes the overlap requirement in that case. The same finite-interval argument applies when only a single primary color can nucleate secondary products, if its integrated expected proposal intensity is positive and $w_\infty=\infty$.

## 6. Sharp terminal completion law for two generations of moving fronts

Here is a case in which the correlation term in (10) can be analyzed to leading exponential order, with explicit finite-time bounds. Take $u_\infty=\infty$, constant total primary intensity $\lambda>0$ per unit clock and comoving volume, $w(u)=\kappa u$ with $0<\kappa\le1$, and total secondary rate $b>0$ in each intermediate label. The secondary products can differ depending on that label. For $a=1+u$, $v=1/2$ and $T=1/a$ these rates are realized by temperature laws proportional to $T^4$. Let
\[
 Q(u)=\mathbb E e^{-H(u)}
\]
be the total nonterminal fraction, including the false phase.

**Theorem.** The exact large-time decay coefficient is
\[
 \lim_{u\to\infty}-\frac{\log Q(u)}{u^4}=C(\lambda,b,\kappa)
 =\frac V4
 \begin{cases}
 b\kappa^3,& b\le\lambda,\\[1mm]
 \lambda\left(\dfrac{\kappa b^{1/3}}
 {(1-\kappa)\lambda^{1/3}+\kappa b^{1/3}}\right)^3,& b>\lambda .
 \end{cases}                                                     \tag{12}
\]
For every $0<h<1/8$ one has
\[
 e^{-Cu^4}\le Q(u)\le
       2^{\lceil2/h\rceil^4}\exp[-C(1-4h)^4u^4].                 \tag{13}
\]
In particular $-\log Q(u)=Cu^4+O(u^{16/5})$ by taking $h=u^{-4/5}$ at large $u$. [Section 7](CORRECTION.md) sharpens this bound to the optimal error order. For $0<\kappa<1$ and $b>\lambda$ the coefficient is strictly smaller than either $\lambda V/4$ or $b\kappa^3V/4$. Both populations fluctuate in the optimal joint avoidance event.

### 6.1 A deterministic volume inequality

Use the unit cones $D_c=\{(s,x):0<s<1,\ |x|<c(1-s)\}$, with $|\cdot|$ on positions the Euclidean norm. Write $P(B)$ for the strict causal past at unit speed of $B\subset D_\kappa$, restricted to positive times. This open set lies in $D_1$. For any measurable $B$,
\[
              \lambda |P(B)|+b\,|D_\kappa\setminus B|\ge C       \tag{14}
\]
where bars on sets mean spacetime volume. The bound is attained. Indeed $B\subset P(B)$ up to a null set by density points, since the forward open cone of every point occupies a fixed positive fraction of any sufficiently small four-ball. This proves (14) if $b\le\lambda$, with equality for $B=\varnothing$. It also proves the case $\kappa=1$, $b>\lambda$ with equality for $B=D_1$.

Take $b>\lambda$ and $\kappa<1$. Define the radius $p(t)$ by $|P(B)_t|=V p(t)^3$ at time $t$, and let $k(t)=\kappa(1-t)$. If $t<s$ and $p(s)>0$, the earlier slice contains the Minkowski sum of the later slice with a ball of radius $s-t$. The Brunn–Minkowski inequality gives
\[
                           p(t)\ge p(s)+s-t.
\]
Hence $p(t)\ge k(t)$ holds on an initial interval up to endpoints. Let its upper end be $t_*$, allowing $0,1$, and put $a_*=\kappa+(1-\kappa)t_*$. Taking limits on each side in the preceding comparisons gives
\[
 p(t)\ge a_*-t\quad(t<t_*),\qquad
 p(t)\le(a_*-t)_+\quad(t>t_*).
\]
For the second inequality, when $p(t)>0$ take earlier times decreasing to $t_*$ at which $p<k$. This argument needs no continuity of the slices. The left side of (14) is at least
\[
 V\int_0^1[\lambda p(t)^3+b(k(t)^3-p(t)^3)_+]dt.
\]
The integrand increases on $p\ge k$ and decreases on $p\le k$, so replacing $p(t)$ by $(a_*-t)_+$ lowers the bound. For each $\kappa\le a_*\le1$ this replacement is realized by $B=D_\kappa\cap\{t+|x|<a_*\}$, whose past is the whole open cone $t+|x|<a_*$ at positive time. The cost is
\[
 \frac V4\left[\lambda a_*^4+
           \frac{b\kappa^3}{(1-\kappa)^3}(1-a_*)^4\right].
\]
The minimum is at the ratio in (12), which lies above $\kappa$ when $b>\lambda$. Substituting proves (14) with the stated sharp value.

### 6.2 From volumes to the stochastic process

Rescale time and space by the observation clock $u$. Primary proposals in $D_1$ and potential terminal proposals in $D_\kappa$ are independent Poisson processes of intensities $u^4\lambda,u^4 b$. For the latter list, draw its terminal color using the primary label only upon eligibility. By the cone argument of §5 the origin is nonterminal exactly when **there is no pair of proposals** $(s,x)$ primary and $(t,y)$ secondary with $s+|x-y|<t$. Equality has zero probability. A rejected secondary proposal cannot create a false positive in this pair test. It would already be preceded by a terminal winner able to reach the origin. Also a rejected primary has an earlier witness.

For the lower probability bound choose a minimizing $B$ in (14). Require no primary points in $P(B)$ and no secondary points outside $B$. This prevents every such pair and costs exactly $e^{-Cu^4}$.

For the upper bound partition each cone by four-dimensional half-open cubes of side at most $h$, using the ambient cube $[-1,1]^4$. Let $B$ now be the union of cells of the secondary cone containing at least one secondary proposal. There are at most $2^{\lceil2/h\rceil^4}$ possible unions. Define $P_{4h}(B)$ to be positive-time points $(s,x)$ with $s+|x-y|+4h<t$ for some $(t,y)\in B$. If a primary point were there, the actual secondary point in that cell, within $h$ in time and $\sqrt3 h$ in space, would form a forbidden pair. Therefore the event requires no primary points in $P_{4h}(B)$ and no secondary points outside $B$. Intersect $B$ with $t>4h$ and translate this part backwards in time by $4h$. The result lies inside the secondary cone of height $1-4h$ and its unit-speed past equals $P_{4h}(B)$. The translated missing secondary volume is no greater than the original missing volume. By rescaling (14), the total cost is at least $C(1-4h)^4$. A union bound gives (13).

Consequently for $J=\mathcal J$, if $\limsup 3\log a/u^4<C$ the expected physical nonterminal volume vanishes, and if $\liminf 3\log a/u^4>C$ it diverges. At a boundary case see §7. For the derivative one can use (10) directly.

### 6.3 A competing-color calculation, finite-time shrinkage and the correlation error

Use two primary products $A,B$ with probabilities $1/3,2/3$, independent labels on the primary proposals. Secondary products are $C_1,C_2$, with $C_1$ probabilities $1$ in $A$ and $1/4$ in $B$. Thus $C_2$ can convert phase $A$ only by sweeping in from outside. Since total secondary rates are identical, eligibility and the winning secondary location are independent of primary colors. The primary winner there has the original color distribution. Thus $q_{C_1}=q_{C_2}=(1-Q)/2$, and the intermediate fractions are $(Q-e^{-I})/3$ and $2(Q-e^{-I})/3$. Either terminal product alone leaves residual at least $1/2$. The pair completes.

Take $\kappa=1/2$, $\lambda V/4=1$, $b V\kappa^3/4=500$, $a=1+u$. At $u=1$, the true nonterminal fraction is at least $e^{-1}>.367$. Replacing the random cone by its mean gives
\[
 \exp(-\mathbb E H)=
 \exp\left[-2000\int_0^1(1-s)^3(1-e^{-s^4})\,ds\right]<.011
\]
because $1-e^{-s^4}\ge(1-e^{-1})s^4$ and the beta integral is $1/280$. The approximation could falsely certify completion at a tolerance $.05$.

For finite bounds let $z=u^4$ and regard the primary configuration in $D_1$ as having intensity $\lambda z$. Write $H=zY$, where $Y$ is $b$ times the eligible secondary volume in the unit cone. A primary reaching the origin by time $r$ in rescaled units makes every location with $|x|\le s-r$ eligible at time $s\ge r$. Intersecting with the secondary cone gives
\[
 Y\ge b V\int_r^1\min(s-r,\kappa(1-s))^3ds
      =\frac{500}{(1+\kappa)^3}(1-r)^4=:y_r .
\]
Taking $r=3/4$ gives $y_r>.57$ and
\[
                   Q\le e^{-r^4z}+e^{-y_r z}<8\,10^{-12}
                                    \quad (u\ge3).              \tag{15}
\]
The derivative can also be controlled. Let $\Delta_\xi Y\ge0$ be the increase caused by inserting a primary point $\xi\in D_1$. Differentiating the finite Poisson series, justified on compact intervals by $0\le Y\le500$, gives
\[
 -\frac{dQ}{dz}
 =\mathbb E\!\left[e^{-zY}\left\{Y+\lambda\int_{D_1}
                        (1-e^{-z\Delta_\xi Y})d\xi\right\}\right].
\]
For $z\ge1$ the braces are at least $.1$. Indeed if $Y<.1$, insertions reaching the origin by $r$ have measure $\lambda|\{\xi:s+|x|<r\}|=r^4$, each increasing $Y$ by at least $.57-.1$. Thus the integral term is at least $r^4(1-e^{-.47})>.1$. It follows that $-d\log Q/du\ge .4u^3$, greater than $3/(1+u)$ for $u\ge2$. The expected physical volume left outside the terminal pair shrinks permanently by $u=2$ and is below any specified positive tolerance eventually, in agreement with (12) and (15).

For the first generation in this example $I=u^4$ and the radius law normalized by $u$ is uniform. The static test uses $u=(-\log .71)^{1/4}$ and permanent mean physical shrinkage begins at the unique positive root of $4u^3(1+u)=3$. They are different scalar tests. For this uniform law (3) and (5) can be applied as for any other history. The rigorous separations from $.71$ proved above use the multiscale histories in §4.

[check.py](check.py) evaluates the finite arithmetic bounds in this paper using rational arithmetic and Arb. [check.log](check.log) records the output. The finite tests in §3 are existence and termination results. We do not claim to have performed the general high-dimensional probability integrations at criticality.
