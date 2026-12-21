# KPZ universality: AI-generated, unverified proofs

> **AI-generated and unverified.** Every text in this repository was written by AI models and has been checked only by other AI models. No person has verified any of the proofs. Ahmed Bou-Rabee, Zongrui Yang and Lingfu Zhang directed the AI agents and released the texts. They are not the authors of these texts and do not take responsibility for their correctness or clarity. They are responsible for this README and for the decision to release the texts. Do not cite the texts as papers by them: see [How to cite these texts](#how-to-cite-these-texts).

This repository contains AI-generated proposed proofs of convergence to the directed landscape of Dauvergne, Ortmann and Virág for planar last-passage and first-passage percolation with some general weights and for the Burgers equation with Poisson forcing. AI agents run by Ahmed Bou-Rabee, Zongrui Yang and Lingfu Zhang produced them between November and 13 December 2026. A shorter last-passage text for general weights was produced on 17 and 18 December 2026. These are preliminary texts, which will be updated.

The complete record of how these results were found is public in **[KPZ-universality-history](https://github.com/nitromannitol/KPZ-universality-history)**: every draft, agent log, referee report, failed attempt and simulation, with a [dated history](https://github.com/nitromannitol/KPZ-universality-history/blob/main/HISTORY.md).

## The texts

| Text (AI-generated, unverified) | Pages | Source | Lean proof | Checked by a person |
|---|---|---|---|---|
| [The directed landscape for last-passage percolation with general vertex weights](lpp-general/paper.pdf) | 85 | [LaTeX](lpp-general/paper.tex) | [![Lean proof](https://github.com/nitromannitol/LPP-general-weights/actions/workflows/build.yml/badge.svg?branch=main)](https://github.com/nitromannitol/LPP-general-weights) | No |
| [Strong KPZ universality for last-passage percolation](lpp/paper.pdf) | 201 | [LaTeX](lpp/paper.tex) | None | No |
| [Strong KPZ universality for planar first-passage percolation](fpp/paper.pdf) | 248 | [LaTeX](fpp/paper.tex) | None | No |
| [Convergence from the Burgers equation to the directed landscape](burgers/paper.pdf) | 331 | [LaTeX](burgers/paper.tex) | None | No |

Each PDF lists no authors. Its first page carries the notice above and says how to cite the text. Every page carries the line "AI-generated text, not verified by any person". A final section, *Provenance of this text*, says how the text was produced and what has been checked, and gives a BibTeX entry. Phrases such as "we prove" in the texts are the models' wording and are claims, not verified results.

Each folder holds the LaTeX source, which compiles with `latexmk -pdf paper.tex`. These versions replaced the PDFs first posted here on 13 December, which had no LaTeX source. AI agents rebuilt each paper in LaTeX from its PDF, keeping every statement, formula, proof step and number and rewriting the prose to be plainer. Then other AI agents compared every statement, display and proof step with the original. The first versions, the comparisons and the lists of suspected errors the agents found are in the history repository, in [work/latex-rewrite](https://github.com/nitromannitol/KPZ-universality-history/tree/main/work/latex-rewrite).

The general-weights text in `lpp-general` is newer and self-contained. On 17 December 2026 AI agents wrote it in six rounds, and on 18 December an AI agent rewrote its exposition, replaced its proofs of standard results by citations and added an account of the main ideas. On 20 and 21 December AI agents directed by Ahmed Bou-Rabee formalized it in Lean 4. [LPP-general-weights](https://github.com/nitromannitol/LPP-general-weights) proves Theorem 1.1, Corollary 1.2 and Proposition 18.1 using only Lean's three standard axioms. The Lean kernel checks these proofs, but no person has compared the Lean statements with the text. The record of the six rounds is in [work/track-kpz-clean](https://github.com/nitromannitol/KPZ-universality-history/tree/main/work/track-kpz-clean) of the history repository.

## Claimed results (AI-generated, unverified)

The statements below are what the texts claim. No person has verified them.

### 1. Last-passage percolation

**General weights** ([85-page text](lpp-general/paper.pdf)). Planar last-passage percolation with independent, identically distributed, nonconstant vertex weights $Y$. After a translation with $EY>0$ and $0<P(Y\le0)<1$, assume that there are $a\ge0$ and $C,c>0$ such that $P(Y>u+v+a)\le C\,P(Y>u)\,P(Y>v)$ and $P(Y\le-u-v)\le Ce^{-cv}P(Y\le-u)$ for all $u,v\ge0$. In every direction in which the shape function lies strictly below the essential supremum of $Y$, the rescaled passage values converge to the directed landscape, jointly in both endpoints; the shape function is twice continuously differentiable there with strictly negative second derivative; the directional Busemann limits exist; and when the diagonal direction is one of these directions, the diagonal passage value has GUE Tracy–Widom fluctuations. The assumptions hold for every nonconstant bounded law, including Bernoulli and other laws with atoms, and for Gaussian and exponential weights with independent bounded perturbations. The text also states that this convergence fails in the excluded directions and that tightness of the field requires $u^5P(|Y|>u)\to0$.

**Log-concave weights** ([201-page text](lpp/paper.pdf)). Planar last-passage percolation with independent, identically distributed vertex weights. After a positive affine change, the weights are supported on $[0,1]$, their distribution function is log-concave, and their density lies in $L^{1+\eta}$ for some $\eta>0$. Uniform weights are an example. The passage times, rescaled in each interior direction, converge to the directed landscape. The shape function restricted to the unit simplex has a locally Hölder continuous, strictly negative second derivative in the interior.

### 2. First-passage percolation

First-passage percolation on $\mathbb Z^2$ with independent, identically distributed edge weights $\tau$ whose law is absolutely continuous. If $E\tau^p<\infty$ for some $p>1$, the time constant $x\mapsto\mu(x,1)$ is $C^{2,\delta}$ on compact intervals with strictly positive second derivative. If $P(\tau>u)=o(u^{-5/4})$, then in each fixed direction the centered and rescaled passage times, as a function of both endpoints and with the sign reversed, converge to the directed landscape. Geodesics may turn back and leave the strip between their endpoints. For uniform weights on $[0,1]$, the passage time $T_n$ from $(0,0)$ to $(0,n)$ satisfies $(mn-T_n)/(\alpha n^{1/3})\Rightarrow$ Tracy–Widom GUE for some constants $m,\alpha>0$, with convergence of all moments.

### 3. The Burgers equation

The inviscid Burgers equation with Poisson space-time forcing, in the variational formulation of Bakhtin, Cator and Khanin ([arXiv:1205.6721](https://arxiv.org/abs/1205.6721)). Under the KPZ $1:2:3$ scaling, the optimal score between two points converges to the directed landscape. This holds jointly with the convergence of the global solution of Bakhtin, Cator and Khanin, whose spatial increments converge to Brownian motion. The fluctuation exponents are $1/3$ and $2/3$. If correct, these results would answer the question of Bakhtin, Cator and Khanin and prove the Brownian behavior of the global solution conjectured by Bakhtin and Khanin.

## Work in progress

We are looking for the best possible proof: the widest class of models with the simplest argument. Newer drafts in the history repository claim more than the papers above. They have not yet been checked.

- *Random growth and the directed landscape*, a [654-page draft](https://github.com/nitromannitol/KPZ-universality-history/blob/main/unified/kpz-unified-proof.pdf) of 14 December, proposes one argument for several models: vertex last-passage percolation with weights on $[0,1]$ that have a density in $L^{1+\eta}$, without log-concavity; Bernoulli weights at every direction that is not saturated; planar first-passage percolation with a density, under the sharp tail condition for each of three boundary rules; the Burgers equation with Poisson forcing; and directed polymers with log-gamma or bounded nonconstant weights.
- A [2,682-page draft](https://github.com/nitromannitol/KPZ-universality-history/blob/main/work/zongrui/General%20LPP%20last%20checkpoint.pdf) of 14 December treats last-passage percolation with general weights, with a finite fifth moment of the positive part, at almost every direction. It states that the field which counts the weight at the endpoint converges exactly when $x^5P(\omega<-x)\to0$.
- From 14 to 16 December an AI agent worked on one general theorem that would give convergence to the directed landscape for all of these models and for others, such as ballistic deposition. Its work is in [agents/astra-universality](https://github.com/nitromannitol/KPZ-universality-history/tree/main/agents/astra-universality).

## History

About a month ago, LZ and ZY began discussing and experimenting with different AI models to derive the KPZ exponents for various SPDEs, with the aim of circumventing the difficulties associated with curvature estimates. ZY first obtained the KPZ exponents $1/3$ and $2/3$, up to logarithmic corrections, for the inviscid Burgers equation with Poisson forcing studied by Bakhtin, Cator, and Khanin. With a newer model, ZY then removed the logarithmic corrections and established full KPZ universality for the same equation. ZY reported this progress to LZ on December 12.

AB visited Caltech from December 2 to 6, 2026. On December 4 and 5, AB and LZ discussed KPZ universality for planar last-passage percolation outside the integrable class and simulated its Busemann function. For light-tailed weights the Busemann increments appeared to converge to Brownian motion, and for heavy tails the threshold for KPZ scaling appeared to be $s^5P(w>s)\to0$. AB then ran AI agents to prove a Brownian Busemann limit for one law outside the integrable class. On December 12, AB told LZ that one of these agents had produced such a proof for uniform weights on $[0,1]$.

Later on December 12, AB, ZY and LZ joined forces. By putting together ZY's Burgers note and AB's Brownian Busemann limit for last-passage percolation, LZ quickly obtained the convergence of last-passage percolation to the directed landscape. After several hours of running, LZ obtained the same convergence for first-passage percolation with exponential edge weights that evening. On December 13, ZY extended it to first-passage percolation with general weights.

We find that the overall strategy and many of the ideas come from the literature developed over the past decades by the KPZ, SPDE, first-passage percolation and integrable probability communities, and the broader probability and mathematical physics community. We are preparing a short expository note that tries to explain the overall strategy and to identify where these ideas come from.

The full record, with every draft and the time each result was found, is in [KPZ-universality-history](https://github.com/nitromannitol/KPZ-universality-history); its [HISTORY.md](https://github.com/nitromannitol/KPZ-universality-history/blob/main/HISTORY.md) gives the dated account.

## How to cite these texts

Do not cite these texts as papers by Bou-Rabee, Yang and Zhang. They are not the authors. Cite each text as AI-generated, with the repository and the version date. For example:

> AI-generated text, unverified. *Strong KPZ universality for last-passage percolation.* Produced with AI agents run by A. Bou-Rabee, Z. Yang and L. Zhang. Version of 16 December 2026. https://github.com/nitromannitol/KPZ-universality

```bibtex
@misc{kpz-ai-lpp-general,
  author       = {{AI-generated text, unverified}},
  title        = {The directed landscape for last-passage percolation with general vertex weights},
  howpublished = {\url{https://github.com/nitromannitol/KPZ-universality}},
  note         = {Produced with AI agents run by A. Bou-Rabee, Z. Yang and L. Zhang. Version of 18 December 2026},
  year         = {2026}
}

@misc{kpz-ai-lpp,
  author       = {{AI-generated text, unverified}},
  title        = {Strong {KPZ} universality for last-passage percolation},
  howpublished = {\url{https://github.com/nitromannitol/KPZ-universality}},
  note         = {Produced with AI agents run by A. Bou-Rabee, Z. Yang and L. Zhang. Version of 16 December 2026},
  year         = {2026}
}

@misc{kpz-ai-fpp,
  author       = {{AI-generated text, unverified}},
  title        = {Strong {KPZ} universality for planar first-passage percolation},
  howpublished = {\url{https://github.com/nitromannitol/KPZ-universality}},
  note         = {Produced with AI agents run by A. Bou-Rabee, Z. Yang and L. Zhang. Version of 16 December 2026},
  year         = {2026}
}

@misc{kpz-ai-burgers,
  author       = {{AI-generated text, unverified}},
  title        = {Convergence from the {B}urgers equation to the directed landscape},
  howpublished = {\url{https://github.com/nitromannitol/KPZ-universality}},
  note         = {Produced with AI agents run by A. Bou-Rabee, Z. Yang and L. Zhang. Version of 16 December 2026},
  year         = {2026}
}
```

The double braces around the author make BibTeX print it as a single label. The same reference is on the first page of each PDF, and the BibTeX entry is in its last section.

These texts will not be posted to arXiv. If we come to understand the arguments, we will write a human exposition, with its own authors, that cites these texts and the people who produced them.

## License

Text is licensed under CC BY 4.0 and code under MIT, as [LICENSE.md](LICENSE.md) says.

## Directed by

Ahmed Bou-Rabee, Zongrui Yang and Lingfu Zhang directed the AI agents. They chose the problems, ran the agents, combined drafts and released the texts; the History section above says who did what. They have not verified the proofs.
