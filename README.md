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

## History

About a month ago, LZ and ZY began discussing and experimenting with different AI models to derive the KPZ exponents for various SPDEs, with the aim of circumventing the difficulties associated with curvature estimates. ZY first obtained the KPZ exponents $1/3$ and $2/3$, up to logarithmic corrections, for the inviscid Burgers equation with Poisson forcing studied by Bakhtin, Cator, and Khanin. With a newer model, ZY then removed the logarithmic corrections and established full KPZ universality for the same equation. ZY reported this progress to LZ on December 12.

AB visited Caltech from December 2 to 6, 2026. On December 4 and 5, AB and LZ discussed KPZ universality for planar last-passage percolation outside the integrable class and simulated its Busemann function. For light-tailed weights the Busemann increments appeared to converge to Brownian motion, and for heavy tails the threshold for KPZ scaling appeared to be $s^5P(w>s)\to0$. AB then ran AI agents to prove a Brownian Busemann limit for one law outside the integrable class. On December 12, AB told LZ that one of these agents had produced such a proof for uniform weights on $[0,1]$.

Later on December 12, AB, ZY and LZ joined forces. By putting together ZY's Burgers note and AB's Brownian Busemann limit for last-passage percolation, LZ quickly obtained the convergence of last-passage percolation to the directed landscape. After several hours of running, LZ obtained the same convergence for first-passage percolation with exponential edge weights that evening. On December 13, ZY extended it to first-passage percolation with general weights.

We find that the overall strategy and many of the ideas come from the literature developed over the past decades by the KPZ, SPDE, first-passage percolation and integrable probability communities, and the broader probability and mathematical physics community. We are preparing a short expository note that tries to explain the overall strategy and to identify where these ideas come from.
