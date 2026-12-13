# KPZ universality

This repository contains proofs of convergence to the directed landscape of Dauvergne, Ortmann and Virág for planar last-passage and first-passage percolation with some general weights and for the Burgers equation with Poisson forcing, obtained by Ahmed Bou-Rabee, Zongrui Yang and Lingfu Zhang using a combination of AI models.

| Paper | Pages |
|---|---|
| [Strong KPZ universality for the last-passage percolation](lpp/paper.pdf) | 173 |
| [Strong KPZ universality for the planar first-passage percolation](fpp/paper.pdf) | 247 |
| [Convergence from Burgers equation to the directed landscape](burgers/paper.pdf) | 285 |

These are preliminary versions of the papers, which will be updated.

## Last-passage percolation

Planar last-passage percolation with independent, identically distributed vertex weights. After a positive affine change, the weights are supported on $[0,1]$, their distribution function is log-concave, and their density lies in $L^{1+\eta}$ for some $\eta>0$. Uniform weights are an example. The passage times, rescaled in each interior direction, converge to the directed landscape. The shape function restricted to the unit simplex has a locally Hölder continuous, strictly negative second derivative in the interior.

## First-passage percolation

First-passage percolation on $\mathbb Z^2$ with independent, identically distributed edge weights $\tau$ whose law is absolutely continuous. If $E\tau^p<\infty$ for some $p>1$, the time constant $x\mapsto\mu(x,1)$ is $C^{2,\delta}$ on compact intervals with strictly positive second derivative. If $P(\tau>u)=o(u^{-5/4})$, then in each fixed direction the centered and rescaled passage times, as a function of both endpoints and with the sign reversed, converge to the directed landscape. Geodesics may turn back and leave the strip between their endpoints. For uniform weights on $[0,1]$, the passage time $T_n$ from $(0,0)$ to $(0,n)$ satisfies $(mn-T_n)/(\alpha n^{1/3})\Rightarrow$ Tracy–Widom GUE for some constants $m,\alpha>0$, with convergence of all moments.

## Burgers equation

The inviscid Burgers equation with Poisson space-time forcing, in the variational formulation of Bakhtin, Cator and Khanin ([arXiv:1205.6721](https://arxiv.org/abs/1205.6721)). Under the KPZ $1:2:3$ scaling, the optimal score between two points converges to the directed landscape. This holds jointly with the convergence of the global solution of Bakhtin, Cator and Khanin, whose spatial increments converge to Brownian motion. The fluctuation exponents are $1/3$ and $2/3$. These results answer the question of Bakhtin, Cator and Khanin and prove the Brownian behavior of the global solution conjectured by Bakhtin and Khanin.
