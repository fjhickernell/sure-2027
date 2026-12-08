## 0:00–0:10 · Smarter Monte Carlo Sampling

Smarter Monte Carlo Sampling, by Fred J. Hickernell, Yuhan Ding, and Sou-Cheng Choi.
Can better sample points improve accuracy?

## 0:10–0:48 · Three ways to sample

Suppose a simulation takes six inputs, uniformly distributed over the unit cube.
Its expected output is the integral on the slide. Estimate it by running the simulation at each sample point and averaging the outputs.
Each design has sixty-four points. We're seeing only their first two coordinates.
The grid shows four locations because sixteen points overlap at each one in this view.
Independent random points leave gaps and clusters. Low-discrepancy points spread out more evenly.
Which design gives the most accurate estimate for the same amount of work?

## 0:48–1:10 · Contribute to QMCPy

You'll spend ten weeks contributing to QMCPy, our open-source Python library for these simulations.
You might implement a sampling method, write tests to check it, and compare it with another method.
Give them the same number of simulation runs. Does one consistently get closer to a known answer?

## 1:10–1:30 · Join a research team

Bring your plots and questions to the research team. Together we'll look for patterns, discuss surprises, and decide what to try next.
If the results support it, you could present the work at a conference or coauthor a research paper.
