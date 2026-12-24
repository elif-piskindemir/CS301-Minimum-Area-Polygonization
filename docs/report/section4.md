## 4. Sample Generation (Random Instance Generator)

We implemented a random instance generator in Python to create point sets of different sizes. The generator takes three parameters: the number of points (n), a random seed, and a coordinate limit.

The x and y coordinates of each point are randomly selected between 0 and 1,000,000 by default. Duplicate points are not allowed.

We also avoid generating three collinear points to simplify the geometric operations. For each new point, we calculate its direction to every previously accepted point. These directions are normalized using the greatest common divisor (GCD). If two normalized directions are equal, the new point is rejected.

Using a random seed allows us to generate the same point set again. This is useful when comparing different algorithms on the same input.

### Pseudocode

```text
GENERATE-POINTS(n, seed, limit)

    IF n < 3 OR limit < 1
        Raise input error

    Initialize random generator with seed
    points ← empty list

    WHILE length(points) < n
        accepted ← false

        REPEAT up to 1000 times
            Generate a random point p

            IF p already exists in points
                CONTINUE

            IF p forms a collinear triple
                CONTINUE

            Add p to points
            accepted ← true
            BREAK

        IF accepted is false
            Raise generation error

    RETURN points
```

We tested the generator for point count, duplicate points, reproducibility, coordinate range, collinearity, and invalid input. All six tests passed.
