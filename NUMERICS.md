## 8. Two thermal windows at moderate scale separation

### 8.1 Prescribed histories

To complement the certified examples we computed **finite periodic first-wrapping times** in three histories with common physical rates and different expansions. These are separate from the infinite-space certificates. Put $v=1/2$, $T=1/a$. As a function of $a-1$ prescribe two rectangular windows $[.02,.10]$ and $[.76,.84]$. Within them use
\[
 \Gamma(T)=\frac{vT^4}{.08 V}
      \begin{cases}
      .18,&.02\le 1/T-1\le.10,\\
      20,&.76\le 1/T-1\le.84,\\
      0,&\text{otherwise}.
      \end{cases}
\]
In each history use $u=a-1$ until $a=1.2$, and $u=a-1+d$ from $a=1.7$ onward, interpolating linearly as a function of $a$ in between. Thus the expansion rate in the intervening band is reduced when $d>0$. Take $d=0,.22,.65$. All three histories have the same distribution of candidate locations and counts by episode. Each realization uses the same candidates in all three, with only the second set of clock times shifted by $d$. Write
\[
 J(u;l,r)=\frac{(u-l)_+^4-(u-r)_+^4}{4(r-l)},\qquad
 I(u)=.18 J(u;.02,.10)+20 J(u;.76+d,.84+d).
\]
At fixed clock the theoretical false fraction is $e^{-I(u)}$. We report this function evaluated at the random first wrapping clock. This is a transformed time, not the directly measured void volume of that realization.

### 8.2 Event computation and verification

Use a flat three-torus of comoving side $L=8,12,16,24$. Stop at $u_{\max}=1.105+d<L/4$. An occupied component wraps if its lift to the periodic covering space connects a point to a nontrivial translate. Balls are small enough for each pair to have at most one overlapping image. For a pair with shortest image distance $\ell$ and birth clocks $s,t$, the first contact occurs at
\[
                     \max\{s,t,(\ell+s+t)/2\}.
\]
In particular a point born inside an older ball does not generate a contact before it is born. Sort these contacts up to the stop. Disjoint-set merging keeps the relative integral image translations to the root. A winding first occurs exactly when a new contact gives a different image translation to an already connected pair. A path of overlapping balls induces a connected path in their union, and conversely an occupied loop can be subdivided into such a chain almost surely. Pair candidates are obtained by a periodic spatial grid large enough for the largest possible contact distance in each of the three episode-pair groups. At the minimum grid width of three cells, all cells are tested. The basic weighted union-find idea is also used in Qian [#3181](https://github.com/OpenRSI-Foundation/physics-commons/issues/3181). The clocks and history comparison here use the actual ordered pair contact times, retaining all temporal marks.

In the first eight trials at side 8 for all three histories we checked the presence of winding at the reported clock plus $10^{-8}$ and its absence at the clock minus $10^{-8}$ by a second algorithm. It builds all pair adjacencies directly at the two fixed times and propagates image coordinates by breadth-first search. All 48 tests passed. A further check for each realization verifies that delaying the second births can delay wrapping by at most that delay and cannot advance it. The integrated intensity at all reported times was re-evaluated independently by expanding the cubic integral.

### 8.3 Finite-volume results

At each of four sizes, 256 independent draws each supply a matched triple of histories. Thus 1,024 draws yield 3,072 runs. Within each triple the counts, centers and unshifted birth clocks coincide. Every run produced a winding before its stop. Population medians concern the full first-wrapping clock, with value $+\infty$ if wrapping never occurs and transformed value zero in that case. Simultaneous coverage below is unconditional, with intervals taken to be the whole parameter range on a sample containing censoring. The table gives medians and order-statistic intervals, with interval endpoints rounded outward. Under ideal independent sampling across trials at each size, the 24 intervals have simultaneous coverage at least $96.66\%$ for the respective finite-volume population medians. Indeed each uses order statistics 103 and 154 of 256, with two-sided median miss probability at most
\[
              2^{1-256}\sum_{j=0}^{102}\binom{256}{j}.
\]
This bounds the chance of missing a specified population median, including distributions with ties. Apply the union bound over the 24 medians. No independence across histories, quantities or sizes is needed. All bounds refer to ideal sampling.

| Side | Delay | Median first clock | Median transformed time $e^{-I}$ |
|---:|---:|---:|---:|
| 8 | 0 | 1.0231 [1.0193, 1.0256] | .6767 [.6708, .6857] |
| 8 | .22 | 1.1962 [1.1905, 1.2089] | .6842 [.6610, .6941] |
| 8 | .65 | 1.3004 [1.2775, 1.3313] | .7090 [.6906, .7224] |
| 12 | 0 | 1.0220 [1.0199, 1.0240] | .6794 [.6747, .6843] |
| 12 | .22 | 1.2018 [1.1958, 1.2066] | .6742 [.6652, .6849] |
| 12 | .65 | 1.3125 [1.2847, 1.3334] | .7018 [.6893, .7182] |
| 16 | 0 | 1.0216 [1.0202, 1.0236] | .6804 [.6757, .6837] |
| 16 | .22 | 1.1982 [1.1950, 1.2030] | .6807 [.6720, .6864] |
| 16 | .65 | 1.3004 [1.2896, 1.3203] | .7090 [.6972, .7154] |
| 24 | 0 | 1.0217 [1.0203, 1.0227] | .6801 [.6780, .6835] |
| 24 | .22 | 1.1998 [1.1963, 1.2024] | .6778 [.6731, .6841] |
| 24 | .65 | 1.3051 [1.2945, 1.3151] | .7062 [.7003, .7125] |

At side 24 the first two histories have intervals well below $.71$. Both are separated from the third interval, which includes $.71$. The calculation illustrates a shift of the connectivity diagnostic at moderate scale separation. Sampling uncertainty does not include finite-volume bias, floating-point or pseudorandom effects. We infer no infinite-volume numerical critical value from this table. The analytic statements in §§3–7 do not rely on this simulation.

The C++ implementation is [winding.cpp](winding.cpp). The postprocessing [summarize.py](summarize.py) uses Python's standard library. The accompanying CSV files give all trials, including the count in each episode. The [summary](summary.log) records interval calculations to six decimals.

### 8.4 What the delay changes

For $d=.65$ at side 24, even the upper confidence endpoint for the median clock lies below the second onset at $1.41$. Here the first episode has time to connect by itself in a typical box. At the two smaller delays the lower confidence endpoints lie after both birth windows. At the reported medians the fractions of $I$ contributed by the second episode are approximately $58\%$, $31\%$ and zero, respectively. This interpretation uses the two terms in $I$ without assigning a connected component to an individual episode. A theory based only on the total number of births and their common growth speed would miss this change.

The relevant physical assumptions are spatially homogeneous cooling and nucleation in the unconverted parent, isotropic deterministic speeds shared within each generation at a given time, and the collision rules of §§2 and 5. To use the results for a particular transition one must provide, or solve for, its temperature evolution, nucleation and wall-speed laws, and establish the applicability of those collision rules. A finite periodic crossing is a possible simulation statistic. The large-space criterion is given independently in §3. The formula for the two-stage long-time exponent additionally presumes constant intensities in the primary clock and a constant ratio of front speeds.
