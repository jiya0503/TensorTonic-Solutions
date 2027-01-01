# Rolling Standard Deviation

Two stretches of a time series can have the same mean while one fluctuates much more than the other. Rolling standard deviation measures how widely observations spread around their local mean as a window moves through the series.

## Measuring local spread

In a window of $k$ observations with mean $\mu$, deviations above and below the mean cancel when added together. Squaring each deviation keeps both contributions positive whenever the value differs from the mean.

$$
\sigma=\sqrt{\frac{1}{k}\sum_{j=1}^{k}(x_j-\mu)^2}
$$

The square root brings the result back to the units of the observations. Here the window is the entire population being described, so the denominator is $k$. The denominator $k-1$ is used when estimating population variance from a sample.

## What changes as the window moves?

Consider $[1,3,3]$ with a window size of two. The first pair has mean 2 and deviations of $-1$ and $1$. Its standard deviation is 1. The second pair has mean 3 and both deviations are zero, giving a standard deviation of 0.

One unusual observation can raise the spread of several overlapping windows until it drops out. A window of size one always has zero spread because its only observation equals its mean.