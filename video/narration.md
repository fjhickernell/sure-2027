## 0:00–0:10 · Smarter Monte Carlo Sampling

Smarter Monte Carlo Sampling, by Fred J. Hickernell, Yuhan Ding, and Sou-Cheng Choi.
Can better sample points improve accuracy?

## 0:10–0:37 · Three ways to sample

With inputs uniform on the unit cube, a simulation's expected output is an integral.
We estimate it by averaging the outputs at sample points.
Here are two coordinates of sixty-four points in six dimensions. The grid collapses to four visible locations.
Independent random points leave gaps and clusters. Low-discrepancy points spread out more evenly.

## 0:37–0:56 · What do f and μ represent?

Imagine a queue. The inputs describe one scenario for arrivals and service.
The function f of x gives one customer's simulated waiting time. Mu is the expected wait over possible scenarios.
The same idea applies when pricing a financial option or rendering a pixel.

## 0:56–1:15 · Contribute to QMCPy

Over ten weeks you'll contribute to QMCPy, our open-source Python library for these simulations.
You might implement a sampling method, test it, and compare its accuracy with another method.
Which gets closer to a known answer for the same number of runs?

## 1:15–1:30 · Join a research team

Share your plots with the team and decide together what to test next.
If the results support it, you could present at a conference or coauthor a research paper.
