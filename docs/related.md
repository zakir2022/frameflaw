# Related work (checked 3 December 2026)

Name: no `frameflaw` package on PyPI and no `frameflaw` repository on GitHub.

| Work | What it does | Difference from FrameFlaw |
|---|---|---|
| ORNL point-defect generator ([JCTC 2023, PMC10388356](https://pmc.ncbi.nlm.nih.gov/articles/PMC10388356)) and MOFBuilder | Missing linkers and nodes in MOFs | MOFs only, carboxylate chemistry |
| [pyCOFBuilder](https://arxiv.org/pdf/2310.14822), deCOFpose | Build or fragment perfect COFs | No defects |
| Szewczyk *et al.*, [arXiv:2604.21494](https://arxiv.org/html/2604.21494v1) (Apr 2026) | Stone–Wales, 5–8–5, missing-core defects and grain boundaries in CTF-1 and COF-LZU1, MACE-based potential, thermal and mechanical properties | No released generator, oxygen-free defects only, no linkage-specific terminations, no formation energies, no catalysis |

FrameFlaw's claim: the first open generator of chemically valid COF defects with
linkage-specific terminal groups (imine, β-ketoenamine, boronate ester, triazine),
symmetry-reduced and balanced as reactions, with the new pockets screened as catalytic sites.
Szewczyk *et al.* should be cited and contrasted in the paper.
