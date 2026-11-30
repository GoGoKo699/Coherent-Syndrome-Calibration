# Calibration circuit and sample bounds

The inputs are the $X$- and $Z$-check supports, a visible $Z$-generator basis, a logical $Z$ representative supported in the available set $P$, and repeated access to the same drift layer on encoded blocks. Choose the shortest logical support if minimizing the number of biasable sites. On a rotated patch one may use any row. On a general code the cost of finding a shortest representative is separate from the calibration cost.

For each $Z$ generator $z$, find coefficients of $X$ generators whose binary sum $h_z$ contains $z$. This is a binary linear system on the coordinates in $\mathrm{supp}(z)$. For each $e\in P$, choose an $X$ generator $h_e$ acting on that site. Such a generator exists because a unit vector orthogonal to $C_X$ would be an odd logical $Z$ word of weight one. For a particular $h$, multiply the signs of its chosen generator measurements to compute $Y_h$.

## One syndrome round

1. Draw independent uniform signs $R_j$ on the data sites. Apply $X_j$ at each site with $R_j=-1$, let the drift act for one interval, then repeat the same $X$ gates.
2. In a biased round draw independent uniform signs $B_j$ for $j\in P$. Apply $\exp(iB_j\delta Z_j)$ in parallel at those sites, with $\delta=\pi/8$. In an unbiased round omit this layer.
3. Extract the original $X$ syndrome. To measure a generator use an ancilla in $\lvert+\rangle$, a CNOT from the ancilla to each data qubit in the generator, and an $X$ measurement of the ancilla. The original $X$-check circuit needs no logical readout.

The effective angle is $R_j\alpha_j$ at each unbiased site and $R_j\alpha_j+B_j\delta$ at a site receiving a signed bias. The trusted signed phase at a selected address can be implemented by one of the two opposite $Z$ rotations. This counts the capability to apply that trusted gate on that site, independently of where Pauli $X$ is available.

## Stage 1: Learn the stabilizer sign products

For each generator $z$, use unbiased rounds and average the score $Y_{h_z}\prod_{j\in z}R_j$. All estimators can use the same rounds. The syndrome moment identity expands the score in products of the toggle signs. Independent uniform signs kill every term other than the one with support $z$. The resulting stabilizer score is (4).
```math
\mathbb E\left[Y_{h_z}\prod_{j\in z}R_j\right]
=
(-1)^{|z|/2}\prod_{j\in z}\sin(2\alpha_j)
\prod_{j\in h_z\setminus z}\cos(2\alpha_j).
```
The cosine factors are positive. After removing the known $(-1)^{|z|/2}$, the score's sign equals $(-1)^{t\cdot z}$. This works at arbitrary magnitude profiles within the specified bounds, even where contributions cancel in the passive law.

## Stage 2: Learn signs on the addressed string

Use biased rounds and average $Y_{h_e}R_eB_e$ for each $e\in P$, using the same records for all addresses. In the moment expansion any sine on another site has zero mean. At $e$, the weighted sine has zero mean and the weighted cosine has mean $-\sin(2\alpha_e)\sin(2\delta)$. This gives the site-bias score (5).
```math
\mathbb E[Y_{h_e}R_eB_e]
=
-\sin(2\alpha_e)\sin(2\delta)
\prod_{j\in h_e\setminus\{e\}}\cos(2\alpha_j)
\prod_{j\in(h_e\cap P)\setminus\{e\}}\cos(2\delta).
```
The two independent signs $R_e,B_e$ and the absence of bias before the second toggle layer are required for this score. The sign of the negative of (5) yields $(-1)^{t_e}$. Combine the measured binary values $t\cdot z$ and $t_e$ in a binary linear system. When $P$ contains a logical support, its solutions are a single $C_X$ coset. One solution vector specifies the calibrated signs up to the gauge. The two data sets also yield the logical bit directly by summing $t_e$ along the supported logical representative and accounting for the known stabilizer products used to select that representative.

## Statistical and gate costs

Let $m_Z$ be the number of $Z$ generators used, $w_Z$ their maximum weight, and $w_X$ the maximum weight among the chosen $X$ generators $h_e$. Define $s_{\min}=\sin(2\theta_{\min})$, $c_{\min}=\cos(2\theta_{\max})$, and the lower bounds
```math
g_0=\min_z s_{\min}^{|z|}c_{\min}^{|h_z|-|z|},
\qquad
g_1=s_{\min}\sin(2\delta)
      \bigl[c_{\min}\cos(2\delta)\bigr]^{w_X-1}.
```
The score means in the two stages have absolute value at least $g_0$ and $g_1$. Each score is a sign, so a one-sided Hoeffding bound gives a sign error probability at most $\exp(-Ng_i^2/2)$ in $N$ rounds. A union bound makes the total error at most $\eta$ with
```math
N_0=\left\lceil \frac{2}{g_0^2}\log\frac{2m_Z}{\eta}\right\rceil,
\qquad
N_1=\left\lceil \frac{2}{g_1^2}\log\frac{2|P|}{\eta}\right\rceil.
```
If $m_Z=0$, skip the first stage. No independence across scores within one shot is required. Fresh controls and shots give independent observations for each estimator. In the ideal model, the same concentration also holds if the logical input depends on previous records, because the conditional distribution of each current score is fixed by the moment identity.

For bounded check and cover weights, and $\theta_{\max}$ fixed below $\pi/4$, the two stages use $O(\theta_{\min}^{-2w_Z}\log(n/\eta))$ unbiased rounds and $O(\theta_{\min}^{-2}\log(|P|/\eta))$ biased rounds. These are sufficient round counts. The exact optimum proven [here](address_theorem.md) is for distinct biasable sites. Per shot the circuit uses up to $2n$ single-qubit $X$ gates in two layers, one drift interval, and up to $|P|$ phase gates in one layer for a biased shot. The $X$-syndrome extraction uses one ancilla per simultaneously measured check and one CNOT per check incidence. Ancilla reuse can trade measurement depth for width. Preparing or restoring the code state is a separate cost. The analysis of [extraction noise](extraction.md) describes when additional faults preserve the scores and when they can alter the identifiability problem.
