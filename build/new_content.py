# Curated content for PDF 2 questions that were not yet in the bank.
# Keyed by (chapter, PDF 2 question number).  The merge script adds the
# pdf2 page and exam tags from build/questions.raw.json.

NEW = {
    # ------------------------------------------------------------------ CH 1
    (1, 1): {
        "topic": "ch01-t01",
        "question": "<p>Define plane angle and state its SI unit.</p>",
        "steps": [
            "Plane angle is the ratio of the length of an arc to the radius of the circle on which the arc lies.",
            "If an arc of length $s$ subtends an angle $\\theta$ at the centre of a circle of radius $r$, then $\\theta = \\frac{s}{r}$.",
            "The ratio of two lengths is dimensionless, so plane angle has no dimensions. Its SI unit is the radian (rad).",
        ],
        "finalAnswer": "<p>$$\\theta = \\frac{s}{r}$$</p><p>Plane angle is dimensionless; its SI unit is the radian (rad).</p>",
        "tip": "Write the definition as a ratio first, then say explicitly that a ratio of two lengths has no unit. The radian is the SI unit, not a dimension.",
    },
    (1, 2): {
        "topic": "ch01-t03",
        "question": "<p>Write the SI unit and dimensional formula of energy.</p>",
        "steps": [
            "Energy is the capacity to do work, and work is force multiplied by displacement.",
            "Therefore $[E] = [F][L] = [MLT^{-2}][L] = [ML^2T^{-2}]$.",
            "The SI unit of energy is the joule (J): $1\\ \\text{J} = 1\\ \\text{N m} = 1\\ \\text{kg m}^2\\text{s}^{-2}$.",
        ],
        "finalAnswer": "<p>SI unit: joule (J); dimensional formula: $[ML^2T^{-2}]$.</p>",
        "tip": "Derive the dimensions from work = force × distance instead of memorising them. State both the unit and the dimensional formula because the question asks for both.",
    },
    (1, 16): {
        "topic": "ch01-t05",
        "question": "<p>State the number of significant figures in (i) $6.320$ J and (ii) $2370$ g cm$^{-3}$.</p>",
        "steps": [
            "In $6.320$, the trailing zero after the decimal point is significant, so all four digits are significant: $4$ significant figures.",
            "In $2370$, there is no decimal point, so the trailing zero is not treated as significant. The significant digits are $2, 3$ and $7$: $3$ significant figures.",
            "If the trailing zero were meant to be significant, the number would be written as $2.370 \\times 10^3$.",
        ],
        "finalAnswer": "<p>(i) 4 significant figures; (ii) 3 significant figures.</p>",
        "tip": "State the rule you are using: a trailing zero after a decimal point is significant, while a trailing zero in a whole number without a decimal point normally is not.",
    },

    # ------------------------------------------------------------------ CH 2
    (2, 2): {
        "topic": "ch02-t01",
        "question": "<p>An astronaut in a space shuttle moves along a straight line with uniformly changing velocity.</p><p>(a) Draw a typical velocity-time graph for the motion.</p><p>(b) What does the slope of the graph represent?</p><p>(c) What does the area under the graph between two instants represent?</p>",
        "steps": [
            "Plot velocity on the vertical axis and time on the horizontal axis. For uniform acceleration the velocity-time graph is a straight line.",
            "The slope of the graph is $\\frac{\\Delta v}{\\Delta t}$, which is the acceleration at that instant.",
            "The area under the graph between $t_1$ and $t_2$ is $\\int_{t_1}^{t_2} v\\,dt$, which is the displacement in that interval.",
            "A straight portion means uniform acceleration; a horizontal portion means constant velocity.",
        ],
        "finalAnswer": "<p>(a) A straight line inclined to the time axis. (b) Slope = acceleration. (c) Area under the graph = displacement.</p>",
        "tip": "The two graph readings carry the marks: slope = acceleration and area = displacement. Label the axes with quantities and units.",
    },
    (2, 4): {
        "topic": "ch02-t04",
        "question": "<p>State whether the following statements are true or false.</p><p>(i) The magnitude of displacement may or may not be equal to the path length traversed by an object.</p><p>(ii) During motion the magnitude of displacement may be zero but the corresponding path length is not zero.</p>",
        "steps": [
            "Displacement is the shortest straight-line vector from the initial to the final position; path length is the actual distance travelled along the path.",
            "For motion along a straight line without reversing, the two magnitudes are equal. For a curved path or a reversal, the path length is greater.",
            "For a round trip, the displacement is zero while the path length is non-zero.",
        ],
        "finalAnswer": "<p>(i) True. (ii) True.</p>",
        "tip": "Give one example with each answer: a straight-line walk for equality, and a round trip for zero displacement with non-zero path length.",
    },
    (2, 9): {
        "topic": "ch02-t03",
        "question": "<p>Distinguish between average velocity and instantaneous velocity.</p>",
        "steps": [
            "Average velocity over a time interval $\\Delta t$ is the total displacement divided by the interval: $v_{av} = \\frac{\\Delta x}{\\Delta t}$.",
            "Instantaneous velocity is the limit of average velocity as $\\Delta t$ tends to zero: $v = \\lim_{\\Delta t \\to 0}\\frac{\\Delta x}{\\Delta t} = \\frac{dx}{dt}$.",
            "Average velocity depends on the chosen interval, while instantaneous velocity is a property at a particular instant and equals the slope of the $x$-$t$ graph.",
        ],
        "finalAnswer": "<p>$$v_{av} = \\frac{\\Delta x}{\\Delta t}, \\qquad v = \\frac{dx}{dt}$$</p><p>Average velocity is over an interval; instantaneous velocity is at an instant.</p>",
        "tip": "The limit definition is the marked point. Say that instantaneous velocity is the slope of the position-time graph at that instant.",
    },
    (2, 10): {
        "topic": "ch02-t03",
        "question": "<p>For a uniformly accelerated body, prove that</p><p>(a) $x = v_0t + \\frac{1}{2}at^2$ &nbsp;&nbsp; (b) $v^2 = v_0^2 + 2ax$.</p>",
        "steps": [
            "For uniform acceleration, the average velocity over the interval is $\\frac{v_0 + v}{2}$.",
            "(a) Displacement $x = \\frac{v_0 + v}{2}t$. Put $v = v_0 + at$: $x = \\frac{2v_0 + at}{2}t = v_0t + \\frac{1}{2}at^2$.",
            "(b) From $v = v_0 + at$, $t = \\frac{v - v_0}{a}$.",
            "Substitute in $x = \\frac{v_0 + v}{2}t$: $x = \\frac{(v_0 + v)(v - v_0)}{2a} = \\frac{v^2 - v_0^2}{2a}$.",
            "Rearranging gives $v^2 = v_0^2 + 2ax$.",
        ],
        "finalAnswer": "<p>$$x = v_0t + \\frac{1}{2}at^2, \\qquad v^2 = v_0^2 + 2ax$$</p>",
        "tip": "Start both proofs from the average-velocity expression. The substitution $t = (v - v_0)/a$ is the key step in part (b).",
    },
    (2, 14): {
        "topic": "ch02-t03",
        "question": "<p>Derive the relation $v = u + at$ for uniformly accelerated motion.</p>",
        "steps": [
            "Acceleration is the rate of change of velocity: $a = \\frac{v - u}{t}$ for uniform acceleration.",
            "Multiply both sides by $t$: $at = v - u$.",
            "Rearrange: $v = u + at$.",
        ],
        "finalAnswer": "<p>$$v = u + at$$</p>",
        "tip": "State that the relation is valid only for uniform acceleration. Show the rearrangement explicitly; it is a one-mark derivation.",
    },
    (2, 17): {
        "topic": "ch02-t09",
        "question": "<p>A car moving along a straight highway at $126$ km h$^{-1}$ is brought to rest in $200$ m. Find its retardation, assuming uniform motion.</p>",
        "steps": [
            "Convert the speed: $126\\ \\text{km h}^{-1} = 126 \\times \\frac{1000}{3600} = 35\\ \\text{m s}^{-1}$.",
            "Use $v^2 = u^2 + 2as$ with $v = 0$, $u = 35\\ \\text{m s}^{-1}$ and $s = 200$ m.",
            "$0 = 35^2 + 2a(200)$, so $a = -\\frac{1225}{400} = -3.06\\ \\text{m s}^{-2}$.",
            "The retardation is $3.06\\ \\text{m s}^{-2}$.",
        ],
        "finalAnswer": "<p>Retardation $= 3.06\\ \\text{m s}^{-2}$.</p>",
        "tip": "Convert km/h to m/s before substituting. Keep the negative sign in the equation and then state the retardation as a positive magnitude.",
    },
    (2, 18): {
        "topic": "ch02-t04",
        "question": "<p>State true or false: the magnitude of displacement is either less than or equal to the path length of an object between two points.</p>",
        "steps": [
            "Displacement is the straight-line vector between the initial and final positions, so its magnitude is the shortest distance between the points.",
            "No actual path can be shorter than the straight-line distance.",
            "Equality holds only for straight-line motion in one direction without reversal.",
        ],
        "finalAnswer": "<p>True.</p>",
        "tip": "Add the condition for equality: straight-line motion without a change of direction.",
    },
    (2, 19): {
        "topic": "ch02-t09",
        "question": "<p>Draw the position-time, velocity-time and acceleration-time graphs for a freely falling particle. Take downward as the positive direction.</p>",
        "steps": [
            "The acceleration is constant, $a = g$, so the acceleration-time graph is a horizontal line at $+g$.",
            "Starting from rest, $v = gt$, so the velocity-time graph is a straight line through the origin with slope $g$.",
            "The position is $x = \\frac{1}{2}gt^2$, so the position-time graph is an upward-opening parabola.",
        ],
        "finalAnswer": "<p>$a$-$t$: horizontal line at $g$; $v$-$t$: straight line through the origin with slope $g$; $x$-$t$: upward-opening parabola.</p>",
        "tip": "Fix the positive direction first. With downward positive, all three graphs lie above the time axis for $t > 0$; with upward positive, the signs reverse.",
    },

    # ------------------------------------------------------------------ CH 3
    (3, 1): {
        "topic": "ch03-t04",
        "question": "<p>Momentum is a ______ quantity. (vector / scalar)</p>",
        "steps": [
            "Momentum is defined as $\\vec p = m\\vec v$.",
            "Mass is a scalar, but velocity is a vector, so their product is a vector.",
            "The direction of momentum is the same as the direction of velocity.",
        ],
        "finalAnswer": "<p>Vector.</p>",
        "tip": "A one-mark answer should name the vector nature and add that its direction is the direction of velocity.",
    },
    (3, 3): {
        "topic": "ch03-t04",
        "question": "<p>What are the conditions for equality of two vectors?</p>",
        "steps": [
            "Two vectors are equal only if they have the same magnitude.",
            "They must also have the same direction.",
            "The starting point does not matter: equal vectors may be drawn at different places.",
        ],
        "finalAnswer": "<p>Equal magnitude and the same direction (and the same physical dimensions).</p>",
        "tip": "Mention that position does not matter. Two arrows of equal length pointing the same way represent the same vector.",
    },
    (3, 9): {
        "topic": "ch03-t04",
        "question": "<p>What is a null (zero) vector? Give any two properties.</p>",
        "steps": [
            "A null vector is a vector of zero magnitude; its direction is not defined (or may be taken as arbitrary).",
            "Adding a null vector to any vector leaves that vector unchanged: $\\vec A + \\vec 0 = \\vec A$.",
            "The null vector has zero components in every direction. For example, the velocity of a stationary body is a null vector.",
        ],
        "finalAnswer": "<p>A vector of zero magnitude with no definite direction. Properties: adding it changes nothing, and all its components are zero.</p>",
        "tip": "Do not say the null vector has 'no direction and no meaning'. Say its direction is undefined, and give the addition property.",
    },

    # ------------------------------------------------------------------ CH 4
    (4, 3): {
        "topic": "ch04-t15",
        "question": "<p>State Newton's second law of motion and show that $F = ma$.</p>",
        "steps": [
            "Newton's second law: the rate of change of momentum of a body is directly proportional to the applied force, and the change takes place in the direction of the force.",
            "In symbols, $\\vec F \\propto \\frac{d\\vec p}{dt}$.",
            "For constant mass, $\\vec p = m\\vec v$, so $\\frac{d\\vec p}{dt} = m\\frac{d\\vec v}{dt} = m\\vec a$.",
            "Therefore $\\vec F = k m\\vec a$. With a suitable choice of units, $k = 1$, giving $\\vec F = m\\vec a$.",
        ],
        "finalAnswer": "<p>$$\\vec F = \\frac{d\\vec p}{dt} = m\\vec a$$</p>",
        "tip": "State the law in words first, then write the momentum form. Say explicitly that mass is constant before taking $m$ outside the derivative.",
    },
    (4, 5): {
        "topic": "ch04-t13",
        "question": "<p>The optimum speed of a car on a banked road, chosen to avoid wear and tear of the tyres, is</p><p>(a) $\\sqrt{Rg\\tan\\theta}$ &nbsp; (b) $\\sqrt{Rg\\cot\\theta}$ &nbsp; (c) $\\sqrt{Rg\\sin\\theta}$ &nbsp; (d) $\\sqrt{Rg\\cos\\theta}$</p>",
        "steps": [
            "At the optimum speed no friction is needed; the horizontal component of the normal reaction supplies the centripetal force.",
            "Resolve the normal reaction: $N\\cos\\theta = mg$ and $N\\sin\\theta = \\frac{mv^2}{R}$.",
            "Divide the second equation by the first: $\\tan\\theta = \\frac{v^2}{Rg}$.",
            "Therefore $v = \\sqrt{Rg\\tan\\theta}$.",
        ],
        "finalAnswer": "<p>(a) $\\sqrt{Rg\\tan\\theta}$.</p>",
        "tip": "The phrase 'avoid wear and tear' means friction is zero, so do not include $\\mu$ in the derivation. Divide the vertical and horizontal equations.",
    },
    (4, 7): {
        "topic": "ch04-t08",
        "question": "<p>Static friction opposes impending motion.</p><p>(a) Write the mathematical equation connecting the limiting value of static friction with the normal reaction.</p><p>(b) Derive an expression for the maximum safe speed on a level road.</p><p>(c) A cyclist speeding at $18$ km h$^{-1}$ on a level road takes a sharp circular turn of radius $3$ m without reducing speed. The coefficient of static friction is $0.1$. Will the cyclist slip? Why?</p>",
        "steps": [
            "(a) The limiting static friction is proportional to the normal reaction: $f_s^{max} = \\mu_s N$.",
            "(b) On a level road, friction provides the centripetal force: $\\mu_s mg = \\frac{mv^2}{R}$, so $v_{max} = \\sqrt{\\mu_s Rg}$.",
            "(c) $v_{max} = \\sqrt{0.1 \\times 3 \\times 9.8} = \\sqrt{2.94} \\approx 1.71\\ \\text{m s}^{-1}$.",
            "The cyclist's speed is $18\\ \\text{km h}^{-1} = 5\\ \\text{m s}^{-1}$, which is greater than $1.71\\ \\text{m s}^{-1}$, so the cyclist will slip.",
        ],
        "finalAnswer": "<p>(a) $f_s^{max} = \\mu_s N$. (b) $v_{max} = \\sqrt{\\mu_s Rg}$. (c) Yes, because $5\\ \\text{m s}^{-1} > 1.71\\ \\text{m s}^{-1}$.</p>",
        "tip": "In (c), convert km/h to m/s before comparing. The reason for slipping is that the required centripetal force exceeds the maximum friction available.",
    },
    (4, 8): {
        "topic": "ch04-t02",
        "question": "<p>______ is the measure of inertia.</p>",
        "steps": [
            "Inertia is the tendency of a body to resist a change in its state of rest or uniform motion.",
            "The mass of a body measures this resistance: a larger mass means greater inertia.",
            "The SI unit of mass is the kilogram (kg).",
        ],
        "finalAnswer": "<p>Mass.</p>",
        "tip": "One word is enough for the blank, but add that inertia is resistance to change of state and that mass measures it.",
    },
    (4, 11): {
        "topic": "ch04-t03",
        "question": "<p>State and prove Newton's second law of motion.</p>",
        "steps": [
            "Statement: the rate of change of momentum of a body is directly proportional to the applied force, and the change takes place in the direction of the force.",
            "Proof: let $\\vec p = m\\vec v$. Then $\\frac{d\\vec p}{dt} = m\\frac{d\\vec v}{dt} = m\\vec a$ for constant mass.",
            "By the law, $\\vec F \\propto \\frac{d\\vec p}{dt}$, so $\\vec F = k m\\vec a$.",
            "Choosing units so that $k = 1$ gives $\\vec F = m\\vec a$.",
        ],
        "finalAnswer": "<p>$$\\vec F = \\frac{d\\vec p}{dt} = m\\vec a$$</p>",
        "tip": "The proof is the same as 'show F = ma'. Write the word statement, the momentum derivative, and the choice k = 1.",
    },
    (4, 15): {
        "topic": "ch04-t01",
        "question": "<p>A car moves on a banked road of angle $\\theta$. The forces acting on it are its weight $mg$, the normal reaction $N$ perpendicular to the road surface and the friction $f$ along the road surface.</p><p>(a) State the direction of $N$ and of $f$.</p><p>(b) The sum of the forces ______ and ______ provides the necessary centripetal force for the car.</p>",
        "steps": [
            "(a) $N$ acts perpendicular to the road surface, away from the road. $f$ acts along the road surface, up or down the incline depending on the speed.",
            "(b) Resolve the forces horizontally. The inward components are $N\\sin\\theta$ and $f\\cos\\theta$.",
            "Therefore their sum, $N\\sin\\theta + f\\cos\\theta$, provides the centripetal force.",
        ],
        "finalAnswer": "<p>(a) $N$: perpendicular to the road; $f$: along the road surface. (b) $N\\sin\\theta$ and $f\\cos\\theta$.</p>",
        "tip": "Draw the resolved components before filling the blanks. The centripetal force is the horizontal resultant, not the total normal reaction.",
    },
    (4, 18): {
        "topic": "ch04-t11",
        "question": "<p>A light and a heavy body have equal momentum. Which one has greater kinetic energy?</p>",
        "steps": [
            "Kinetic energy in terms of momentum is $K = \\frac{p^2}{2m}$.",
            "For equal momentum $p$, $K \\propto \\frac{1}{m}$.",
            "The lighter body has the smaller mass, so it has the greater kinetic energy.",
        ],
        "finalAnswer": "<p>The lighter body.</p>",
        "tip": "Use K = p²/2m rather than K = ½mv². With equal momentum, the lighter body has the larger speed and hence the larger kinetic energy.",
    },
    (4, 20): {
        "topic": "ch04-t15",
        "question": "<p>A child of mass $30$ kg stands inside a lift.</p><p>(a) What happens to the apparent weight if the lift moves up with uniform acceleration?</p><p>(b) Write an expression for the apparent weight.</p><p>(c) Find the apparent weight if the lift moves down with a constant acceleration of $5\\ \\text{m s}^{-2}$.</p>",
        "steps": [
            "(a) When the lift accelerates upward, the floor must push harder on the child, so the apparent weight increases.",
            "(b) For upward acceleration $a$: $N - mg = ma$, so $N = m(g + a)$.",
            "(c) For downward acceleration $a$: $mg - N = ma$, so $N = m(g - a)$.",
            "Substitute $m = 30$ kg, $g = 9.8\\ \\text{m s}^{-2}$ and $a = 5\\ \\text{m s}^{-2}$: $N = 30(9.8 - 5) = 144$ N.",
        ],
        "finalAnswer": "<p>(a) It increases. (b) Upward: $N = m(g + a)$; downward: $N = m(g - a)$. (c) $N = 144$ N.</p>",
        "tip": "Apparent weight is the normal reaction, not mg. Write the Newton's-second-law equation for the child before substituting numbers.",
    },
    (4, 21): {
        "topic": "ch04-t01",
        "question": "<p>Banking of roads helps to increase the limit of maximum safe speed of a vehicle at a curve.</p><p>(a) Draw the schematic diagram of a vehicle on a banked road and mark the various forces acting on it.</p><p>(b) Obtain an expression for the maximum safe speed of a vehicle on a banked road with friction.</p>",
        "steps": [
            "(a) The forces are the weight $mg$ vertically downward, the normal reaction $N$ perpendicular to the road, and friction $f$ along the road surface.",
            "Resolve vertically: $N\\cos\\theta = mg + f\\sin\\theta$.",
            "Resolve horizontally: $N\\sin\\theta + f\\cos\\theta = \\frac{mv^2}{R}$.",
            "At the maximum safe speed, $f = \\mu_s N$. Divide the horizontal equation by the vertical equation and simplify.",
            "This gives $v_{max} = \\sqrt{\\frac{Rg(\\tan\\theta + \\mu_s)}{1 - \\mu_s\\tan\\theta}}$.",
        ],
        "finalAnswer": "<p>$$v_{max} = \\sqrt{\\frac{Rg(\\tan\\theta + \\mu_s)}{1 - \\mu_s\\tan\\theta}}$$</p>",
        "tip": "The denominator 1 − μtanθ appears when friction acts down the slope at maximum speed. Show both resolved equations before dividing.",
    },
    (4, 22): {
        "topic": "ch04-t02",
        "question": "<p>Momentum is a ______ quantity. (vector / scalar)</p>",
        "steps": [
            "Momentum is $\\vec p = m\\vec v$.",
            "Velocity is a vector, so momentum is also a vector.",
            "Its direction is the same as the direction of the velocity.",
        ],
        "finalAnswer": "<p>Vector.</p>",
        "tip": "This is the same idea as the Chapter 3 momentum question: mass is scalar, velocity is vector, so momentum is vector.",
    },
    (4, 25): {
        "topic": "ch04-t13",
        "question": "<p>A car moves on a banked road of angle $\\theta$.</p><p>(a) Name the force perpendicular to the road surface and the horizontal resultant that provides the centripetal force.</p><p>(b) A cyclist on a level road takes a sharp turn of radius $3$ m without reducing speed. The coefficient of static friction is $0.1$. Calculate the maximum permissible speed to avoid slipping.</p>",
        "steps": [
            "(a) The force perpendicular to the road is the normal reaction $N$. The horizontal resultant $N\\sin\\theta + f\\cos\\theta$ provides the centripetal force.",
            "(b) On a level road, $v_{max} = \\sqrt{\\mu_s Rg}$.",
            "Substitute $\\mu_s = 0.1$, $R = 3$ m and $g = 9.8\\ \\text{m s}^{-2}$: $v_{max} = \\sqrt{0.1 \\times 3 \\times 9.8} = \\sqrt{2.94}$.",
            "Therefore $v_{max} \\approx 1.715\\ \\text{m s}^{-1}$.",
        ],
        "finalAnswer": "<p>(a) Normal reaction; $N\\sin\\theta + f\\cos\\theta$. (b) $v_{max} \\approx 1.72\\ \\text{m s}^{-1}$.</p>",
        "tip": "Do not confuse the normal reaction with the centripetal force. The centripetal force is the horizontal resultant of N and f.",
    },

    # ------------------------------------------------------------------ CH 5
    (5, 2): {
        "topic": "ch05-t05",
        "question": "<p>Define power. Write its SI unit and dimensional formula.</p>",
        "steps": [
            "Power is the rate of doing work: $P = \\frac{W}{t}$.",
            "The SI unit is the watt (W): $1\\ \\text{W} = 1\\ \\text{J s}^{-1}$.",
            "Dimension: $[P] = \\frac{[ML^2T^{-2}]}{[T]} = [ML^2T^{-3}]$.",
        ],
        "finalAnswer": "<p>$$P = \\frac{W}{t}, \\qquad \\text{unit: W} = \\text{J s}^{-1}, \\qquad [P] = [ML^2T^{-3}]$$</p>",
        "tip": "Write power as work per unit time, then divide the dimensions of energy by T. Do not write the unit as J; it is J/s = W.",
    },
    (5, 6): {
        "topic": "ch05-t02",
        "question": "<p>State the work-energy theorem for a conservative force.</p>",
        "steps": [
            "The work done by the net force on a body equals the change in its kinetic energy: $W = K_f - K_i$.",
            "For a conservative force, the work done is independent of the path and can be written as $W = -\\Delta U$.",
            "Therefore $\\Delta K + \\Delta U = 0$, or $K + U = \\text{constant}$.",
        ],
        "finalAnswer": "<p>$W = \\Delta K$; for a conservative force this also gives $K + U = \\text{constant}$.</p>",
        "tip": "The theorem itself is W = ΔK. The conservative-force part adds that W = −ΔU, which leads to conservation of mechanical energy.",
    },
    (5, 11): {
        "topic": "ch05-t03",
        "question": "<p>State whether the work done is positive, negative or zero.</p><p>(a) Work done by the frictional force during the motion of an object.</p><p>(b) Work done by the gravitational force during the motion of an object on a horizontal surface.</p>",
        "steps": [
            "Work is $W = Fs\\cos\\theta$, where $\\theta$ is the angle between force and displacement.",
            "(a) Friction acts opposite to the displacement, so $\\theta = 180^\\circ$ and $W = -Fs$: negative.",
            "(b) Gravity acts vertically downward while the displacement is horizontal, so $\\theta = 90^\\circ$ and $W = 0$: zero.",
        ],
        "finalAnswer": "<p>(a) Negative. (b) Zero.</p>",
        "tip": "Use W = Fs cosθ and state the angle in each case. A force perpendicular to the displacement does no work.",
    },
    (5, 12): {
        "topic": "ch05-t01",
        "question": "<p>Write the SI unit and dimensional formula of energy.</p>",
        "steps": [
            "Energy is the capacity to do work; its SI unit is the joule (J).",
            "One joule is the work done by a force of 1 N through 1 m: $1\\ \\text{J} = 1\\ \\text{N m}$.",
            "Dimension: $[E] = [ML^2T^{-2}]$.",
        ],
        "finalAnswer": "<p>SI unit: joule (J); dimensional formula: $[ML^2T^{-2}]$.</p>",
        "tip": "The joule can also be written as kg m² s⁻². Both forms are acceptable, but give the dimensional formula separately.",
    },

    # ------------------------------------------------------------------ CH 6
    (6, 1): {
        "topic": "ch06-t01",
        "question": "<p>(a) Define the moment of inertia of a rigid body.</p><p>(b) State any two factors on which it depends.</p>",
        "steps": [
            "(a) The moment of inertia about an axis is the rotational inertia of the body: $I = \\sum m_i r_i^2$, where $r_i$ is the perpendicular distance of the $i$th particle from the axis.",
            "It measures the resistance of the body to a change in its state of rest or uniform rotation about that axis.",
            "(b) It depends on the mass of the body and on the distribution of that mass about the axis (also the position and orientation of the axis).",
        ],
        "finalAnswer": "<p>$I = \\sum m_i r_i^2$; it depends on mass and on the distribution of mass about the axis.</p>",
        "tip": "Always say 'about a given axis'. The same body has different moments of inertia about different axes.",
    },
    (6, 2): {
        "topic": "ch06-t03",
        "question": "<p>(a) What is the rotational analogue of mass in linear motion?</p><p>(b) Derive the relation between torque and angular momentum.</p>",
        "steps": [
            "(a) The rotational analogue of mass is the moment of inertia $I$.",
            "(b) Angular momentum is $\\vec l = \\vec r \\times \\vec p$. Differentiate with respect to time.",
            "$$\\frac{d\\vec l}{dt} = \\frac{d\\vec r}{dt} \\times \\vec p + \\vec r \\times \\frac{d\\vec p}{dt}.$$",
            "Now $\\frac{d\\vec r}{dt} = \\vec v$ and $\\vec p = m\\vec v$, so $\\vec v \\times \\vec p = 0$.",
            "Also $\\frac{d\\vec p}{dt} = \\vec F$, so the second term is $\\vec r \\times \\vec F = \\vec\\tau$.",
            "Therefore $\\frac{d\\vec l}{dt} = \\vec\\tau$.",
        ],
        "finalAnswer": "<p>(a) Moment of inertia. (b) $$\\frac{d\\vec l}{dt} = \\vec\\tau$$</p>",
        "tip": "Show the product rule and the cancellation v × p = 0. That cancellation is the key step in the derivation.",
    },
    (6, 5): {
        "topic": "ch06-t07",
        "question": "<p>(a) In the rotation of a rigid body about a fixed axis, every particle of the body has the same ______ (linear velocity / angular velocity).</p><p>(b) Angular velocity is a ______ (scalar / vector) quantity.</p>",
        "steps": [
            "(a) Every particle turns through the same angle in the same time, so all particles have the same angular velocity.",
            "The linear velocity $v = r\\omega$ is different for particles at different distances $r$ from the axis.",
            "(b) Angular velocity has both magnitude and direction (along the axis, given by the right-hand rule), so it is a vector.",
        ],
        "finalAnswer": "<p>(a) Angular velocity. (b) Vector.</p>",
        "tip": "Distinguish angular velocity (same for the whole rigid body) from linear velocity (different for different particles).",
    },
    (6, 7): {
        "topic": "ch06-t01",
        "question": "<p>(a) Define the moment of inertia of a body.</p><p>(b) Which physical quantity is represented by the product of moment of inertia and angular velocity?</p>",
        "steps": [
            "(a) $I = \\sum m_i r_i^2$, the rotational inertia about the chosen axis.",
            "(b) The product $I\\omega$ is angular momentum: $L = I\\omega$ for rotation about a fixed axis.",
            "Its direction is along the axis of rotation.",
        ],
        "finalAnswer": "<p>(a) $I = \\sum m_i r_i^2$. (b) Angular momentum, $L = I\\omega$.</p>",
        "tip": "Link the answer to the linear analogue: mass × velocity = momentum, so I × ω = angular momentum.",
    },
    (6, 8): {
        "topic": "ch06-t03",
        "question": "<p>(a) The rotational analogue of mass in linear motion is ______.</p><p>(b) The angular momentum of a rotating body is $\\vec l = \\vec r \\times \\vec p$. Using this relation, arrive at $\\frac{d\\vec l}{dt} = \\vec\\tau$.</p><p>(c) Define torque and angular momentum.</p>",
        "steps": [
            "(a) Moment of inertia.",
            "(b) Differentiate $\\vec l = \\vec r \\times \\vec p$: $\\frac{d\\vec l}{dt} = \\vec v \\times \\vec p + \\vec r \\times \\vec F$.",
            "Since $\\vec v \\times \\vec p = m(\\vec v \\times \\vec v) = 0$, we get $\\frac{d\\vec l}{dt} = \\vec r \\times \\vec F = \\vec\\tau$.",
            "(c) Torque is the turning effect of a force: $\\vec\\tau = \\vec r \\times \\vec F$. Angular momentum is the moment of linear momentum: $\\vec l = \\vec r \\times \\vec p$.",
        ],
        "finalAnswer": "<p>(a) Moment of inertia. (b) $\\frac{d\\vec l}{dt} = \\vec\\tau$. (c) $\\vec\\tau = \\vec r \\times \\vec F$, $\\vec l = \\vec r \\times \\vec p$.</p>",
        "tip": "For the definitions, say 'moment of force' for torque and 'moment of linear momentum' for angular momentum.",
    },
    (6, 10): {
        "topic": "ch06-t05",
        "question": "<p>The moment of inertia of a disc about an axis passing through its centre and perpendicular to its plane is ______.</p>",
        "steps": [
            "For a uniform disc of mass $M$ and radius $R$, about the central axis perpendicular to its plane, $I = \\frac{1}{2}MR^2$.",
            "This is smaller than the value $MR^2$ for a ring of the same mass and radius, because the disc's mass is distributed closer to the axis.",
        ],
        "finalAnswer": "<p>$$I = \\frac{1}{2}MR^2$$</p>",
        "tip": "Keep the standard results apart: ring about its axis MR², disc about its axis ½MR², solid sphere about a diameter (2/5)MR².",
    },
    (6, 11): {
        "topic": "ch06-t03",
        "question": "<p>(a) What is the moment of force?</p><p>(b) Under what conditions is the torque due to an applied force zero?</p>",
        "steps": [
            "(a) The moment of force (torque) is the turning effect of a force: $\\vec\\tau = \\vec r \\times \\vec F$, where $\\vec r$ is the position vector from the axis to the point of application.",
            "(b) $\\tau = rF\\sin\\theta$. It is zero if $r = 0$ (force applied at the axis), if $F = 0$, or if $\\theta = 0^\\circ$ or $180^\\circ$ (force along the position vector).",
        ],
        "finalAnswer": "<p>(a) $\\vec\\tau = \\vec r \\times \\vec F$. (b) $\\tau = 0$ when $r = 0$, $F = 0$, or the force is along the line joining the axis and the point of application.</p>",
        "tip": "The three conditions come from the three factors in τ = rF sinθ. State each one separately.",
    },
    (6, 12): {
        "topic": "ch06-t02",
        "question": "<p>(a) State the law of conservation of angular momentum.</p><p>(b) Find the torque of the force $\\vec F = 2\\hat i - 5\\hat j + 4\\hat k$ acting at the point $\\vec r = 3\\hat i + 3\\hat j + 3\\hat k$ about the origin.</p>",
        "steps": [
            "(a) If no external torque acts on a system, its total angular momentum remains constant.",
            "(b) $\\vec\\tau = \\vec r \\times \\vec F$. Write the determinant with $\\hat i, \\hat j, \\hat k$ in the first row, the components of $\\vec r$ in the second and those of $\\vec F$ in the third.",
            "$\\vec\\tau = \\hat i(3 \\times 4 - 3 \\times (-5)) - \\hat j(3 \\times 4 - 3 \\times 2) + \\hat k(3 \\times (-5) - 3 \\times 2)$.",
            "$\\vec\\tau = 27\\hat i - 6\\hat j - 21\\hat k$ N m.",
        ],
        "finalAnswer": "<p>(a) $\\vec L = \\text{constant}$ when $\\vec\\tau_{ext} = 0$. (b) $\\vec\\tau = 27\\hat i - 6\\hat j - 21\\hat k$ N m.</p>",
        "tip": "Write the cross product as a determinant and expand along the first row. Watch the signs of the j-component especially.",
    },
    (6, 13): {
        "topic": "ch06-t07",
        "question": "<p>The point at which the whole mass of a body is supposed to be concentrated is called ______.</p>",
        "steps": [
            "The centre of mass is the point where the entire mass of the body may be assumed to be concentrated for describing its translational motion.",
            "It is the mass-weighted average of the positions of all particles.",
            "It may lie inside or outside the body (for example, outside a ring).",
        ],
        "finalAnswer": "<p>Centre of mass.</p>",
        "tip": "Add that the centre of mass can lie outside the material of the body; that earns the explanation mark.",
    },
    (6, 14): {
        "topic": "ch06-t01",
        "question": "<p>What are the factors affecting the moment of inertia of an object?</p>",
        "steps": [
            "The mass of the body: a larger mass gives a larger moment of inertia.",
            "The distribution of mass about the axis: mass farther from the axis contributes more, because $I = \\sum m_i r_i^2$.",
            "The position and orientation of the axis, and the size and shape of the body.",
        ],
        "finalAnswer": "<p>Mass, distribution of mass about the axis, position and orientation of the axis, and the size and shape of the body.</p>",
        "tip": "List at least three factors and connect each to I = Σmr². The axis dependence is the one students most often omit.",
    },
    (6, 15): {
        "topic": "ch06-t10",
        "question": "<p>(a) State the law of conservation of angular momentum.</p><p>(b) How does the speed of a ballet dancer vary when she (i) outstretches her arms and legs, (ii) folds her arms and legs?</p>",
        "steps": [
            "(a) When no external torque acts on a body, its total angular momentum remains constant: $L = I\\omega = \\text{constant}$.",
            "(b) (i) Outstretching the arms and legs increases the distance of mass from the axis, so $I$ increases. Since $L$ is constant, $\\omega$ decreases: the dancer slows down.",
            "(ii) Folding the arms and legs decreases $I$, so $\\omega$ increases: the dancer spins faster.",
        ],
        "finalAnswer": "<p>(a) $I\\omega = \\text{constant}$ if $\\tau_{ext} = 0$. (b) (i) $I$ increases, $\\omega$ decreases; (ii) $I$ decreases, $\\omega$ increases.</p>",
        "tip": "The words 'I increases' and 'ω decreases' must appear in the correct order. Angular momentum, not angular speed, is conserved.",
    },
    (6, 16): {
        "topic": "ch06-t03",
        "question": "<p>(a) Starting from $\\vec l = \\vec r \\times \\vec p$, derive $\\frac{d\\vec l}{dt} = \\vec\\tau$.</p><p>(b) What are the analogues of mass and force in rotational motion?</p><p>(c) Derive an expression for the kinetic energy of a rotating body.</p><p>(d) The angular speed of a rotating body changes from $\\omega_1$ to $\\omega_2$ without an external torque because its moment of inertia changes. Find the ratio of the radii of gyration in the two cases.</p>",
        "steps": [
            "(a) $\\frac{d\\vec l}{dt} = \\vec v \\times \\vec p + \\vec r \\times \\vec F = 0 + \\vec\\tau$, since $\\vec v \\times \\vec p = m(\\vec v \\times \\vec v) = 0$.",
            "(b) The analogue of mass is the moment of inertia $I$; the analogue of force is torque $\\vec\\tau$.",
            "(c) For a particle, $K = \\frac{1}{2}mv^2 = \\frac{1}{2}mr^2\\omega^2$. Summing over the body gives $K = \\frac{1}{2}I\\omega^2$.",
            "(d) $L = I_1\\omega_1 = I_2\\omega_2$ and $I = Mk^2$, so $k_1^2\\omega_1 = k_2^2\\omega_2$.",
            "Therefore $\\frac{k_1}{k_2} = \\sqrt{\\frac{\\omega_2}{\\omega_1}}$.",
        ],
        "finalAnswer": "<p>(a) $\\frac{d\\vec l}{dt} = \\vec\\tau$. (b) $I$ and $\\vec\\tau$. (c) $K = \\frac{1}{2}I\\omega^2$. (d) $\\frac{k_1}{k_2} = \\sqrt{\\frac{\\omega_2}{\\omega_1}}$.</p>",
        "tip": "In (d), write I = Mk² first; the mass cancels. The ratio is the square root of the inverse ratio of angular speeds.",
    },

    # ------------------------------------------------------------------ CH 7
    (7, 1): {
        "topic": "ch07-t02",
        "question": "<p>Identify the fundamental force in nature from the following: (i) gravitational force, (ii) elastic force, (iii) restoring force, (iv) frictional force.</p>",
        "steps": [
            "The four fundamental forces are gravitational, electromagnetic, strong nuclear and weak nuclear forces.",
            "Elastic, restoring and frictional forces are all derived from electromagnetic interactions between atoms and molecules.",
            "Gravitational force is itself one of the fundamental forces.",
        ],
        "finalAnswer": "<p>(i) Gravitational force.</p>",
        "tip": "Do not call friction fundamental. It is a contact force arising from electromagnetic interactions.",
    },
    (7, 2): {
        "topic": "ch07-t02",
        "question": "<p>Name the branch of science that deals with the study of stars.</p>",
        "steps": [
            "Astrophysics applies the laws of physics to the study of stars, galaxies and other astronomical objects.",
            "Astronomy is the broader study of celestial objects and phenomena; cosmology studies the universe as a whole.",
        ],
        "finalAnswer": "<p>Astrophysics.</p>",
        "tip": "If both astronomy and astrophysics are options, choose astrophysics for the physics of stars; astronomy is the wider observational subject.",
    },
    (7, 14): {
        "topic": "ch07-t04",
        "question": "<p>Acceleration due to gravity is independent of ______. (mass of the earth / mass of the body)</p>",
        "steps": [
            "Near the Earth's surface, $g = \\frac{GM}{R^2}$, where $M$ and $R$ are the mass and radius of the Earth.",
            "The mass of the falling body does not appear in this expression.",
            "Therefore all bodies, irrespective of their mass, fall with the same acceleration in vacuum.",
        ],
        "finalAnswer": "<p>Mass of the body.</p>",
        "tip": "Explain that g depends on the planet's mass and radius, not on the mass of the object being attracted.",
    },
    (7, 15): {
        "topic": "ch07-t08",
        "question": "<p>(a) Define gravitational potential energy.</p><p>(b) Derive an expression for the gravitational potential energy of a particle on the Earth's surface, and hence derive the gravitational potential.</p><p>(c) Is gravitational potential energy positive or negative? Comment on it.</p>",
        "steps": [
            "(a) The gravitational potential energy at a point is the work done in bringing the body from infinity to that point against the gravitational force.",
            "(b) The force at distance $x$ is $F = \\frac{GMm}{x^2}$. The work done in bringing the body from infinity to $R$ is $W = \\int_{\\infty}^{R}\\frac{GMm}{x^2}dx = -\\frac{GMm}{R}$.",
            "This work is stored as gravitational potential energy: $U = -\\frac{GMm}{R}$.",
            "Gravitational potential is the potential energy per unit mass: $V = \\frac{U}{m} = -\\frac{GM}{R}$.",
            "(c) $U$ is negative. The negative sign shows that the body is bound to the Earth; work must be done on it to take it to infinity.",
        ],
        "finalAnswer": "<p>$$U = -\\frac{GMm}{R}, \\qquad V = -\\frac{GM}{R}$$</p><p>$U$ is negative: the system is bound.</p>",
        "tip": "The zero of potential energy is taken at infinity. Keep the negative sign throughout the integration; it is the reason the final answer is negative.",
    },
    (7, 17): {
        "topic": "ch07-t01",
        "question": "<p>At what height above the Earth's surface is the value of $g$ half of that on the surface?</p>",
        "steps": [
            "The exact variation with height is $g_h = \\frac{GM}{(R + h)^2} = g\\frac{R^2}{(R + h)^2}$.",
            "Set $g_h = \\frac{g}{2}$: $(R + h)^2 = 2R^2$, so $R + h = \\sqrt{2}R$.",
            "Therefore $h = (\\sqrt{2} - 1)R \\approx 0.414R$.",
            "For small heights, the approximation $g_h \\approx g\\left(1 - \\frac{2h}{R}\\right)$ gives $h = \\frac{R}{4}$; the board usually expects this approximate result when the question says 'near the surface'.",
        ],
        "finalAnswer": "<p>Exactly, $h = (\\sqrt{2} - 1)R \\approx 0.414R$; using the small-height approximation, $h = \\frac{R}{4}$.</p>",
        "tip": "The board answer often uses g_h = g(1 − 2h/R) and gets h = R/4. If the question says 'near the surface', that is the expected route; the exact result is (√2 − 1)R.",
    },

    # ------------------------------------------------------------------ CH 8
    (8, 1): {
        "topic": "ch08-t06",
        "question": "<p>State true or false: the stretching of a coil is determined by its shear modulus.</p>",
        "steps": [
            "When a coil is stretched, its wire is twisted and its shape changes; the deformation is primarily a shear deformation.",
            "The shear modulus measures the resistance of a material to a change of shape at constant volume.",
            "Therefore the stretching of a coil is indeed determined mainly by its shear modulus.",
        ],
        "finalAnswer": "<p>True.</p>",
        "tip": "Explain that stretching a coil changes its shape (shear), whereas stretching a straight wire changes its length (Young's modulus).",
    },
    (8, 6): {
        "topic": "ch08-t01",
        "question": "<p>Draw a typical stress-strain curve for a steel wire and identify on it (i) the proportional limit, (ii) the yield point and (iii) the fracture point.</p>",
        "steps": [
            "The proportional limit is the point up to which stress is directly proportional to strain; the curve is a straight line from the origin to this point.",
            "The yield point is the point at which the strain begins to increase rapidly without a proportional increase in stress; beyond it the material deforms plastically.",
            "The fracture point is the end of the curve, where the wire breaks.",
        ],
        "finalAnswer": "<p>Proportional limit: end of the straight-line region. Yield point: start of rapid plastic strain. Fracture point: end of the curve where the wire breaks.</p>",
        "tip": "Mark the points on the curve, not just name them. The straight-line region ends at the proportional limit; the curve then bends towards the yield point.",
    },
    (8, 12): {
        "topic": "ch08-t03",
        "question": "<p>A steel wire of unloaded length $1.5$ m hangs from a rigid support. A $4.0$ kg load is attached to its lower end, and a brass wire of unloaded length $1.0$ m hangs from this load with a further $6.0$ kg load at its lower end. Both wires have diameter $0.25$ cm. Compute the elongations of the steel and the brass wires.</p><p>Take $Y_s = 2.0 \\times 10^{11}$ Pa, $Y_b = 0.91 \\times 10^{11}$ Pa and $g = 9.8\\ \\text{m s}^{-2}$.</p>",
        "steps": [
            "The cross-sectional area of each wire is $A = \\frac{\\pi d^2}{4} = \\frac{\\pi(0.0025)^2}{4} = 4.91 \\times 10^{-6}\\ \\text{m}^2$.",
            "The steel wire carries both loads: $F_s = (4.0 + 6.0) \\times 9.8 = 98$ N. The brass wire carries only the lower load: $F_b = 6.0 \\times 9.8 = 58.8$ N.",
            "For steel: $\\Delta L_s = \\frac{F_s L_s}{A Y_s} = \\frac{98 \\times 1.5}{(4.91 \\times 10^{-6})(2.0 \\times 10^{11})} \\approx 1.50 \\times 10^{-4}$ m.",
            "For brass: $\\Delta L_b = \\frac{F_b L_b}{A Y_b} = \\frac{58.8 \\times 1.0}{(4.91 \\times 10^{-6})(0.91 \\times 10^{11})} \\approx 1.32 \\times 10^{-4}$ m.",
        ],
        "finalAnswer": "<p>$$\\Delta L_s \\approx 1.5 \\times 10^{-4}\\ \\text{m}, \\qquad \\Delta L_b \\approx 1.3 \\times 10^{-4}\\ \\text{m}$$</p>",
        "tip": "The steel wire carries both loads, while the brass wire carries only the lower load. Convert the diameter to metres before finding the area.",
    },
    (8, 13): {
        "topic": "ch08-t02",
        "question": "<p>What is denoted by the points A and B on a stress-strain curve?</p>",
        "steps": [
            "Point A, at the end of the straight-line region, is the proportional limit: up to this point stress is proportional to strain (Hooke's law holds).",
            "Point B is the yield point: beyond it the strain increases rapidly for little increase in stress, and the material shows plastic deformation.",
        ],
        "finalAnswer": "<p>A: proportional limit; B: yield point.</p>",
        "tip": "Link A to Hooke's law and B to plastic deformation. A one-line definition for each is enough.",
    },

    # ------------------------------------------------------------------ CH 9
    (9, 1): {
        "topic": "ch09-t08",
        "question": "<p>Three vessels A, B and C of different shapes contain different amounts of liquid, all up to the same height. This phenomenon is an illustration of ______.</p>",
        "steps": [
            "The pressure at a depth $h$ in a liquid at rest is $P = P_a + \\rho gh$.",
            "It depends only on the depth and the density of the liquid, not on the shape or cross-sectional area of the vessel.",
            "Therefore the liquid surfaces in all three vessels reach the same level; this is the hydrostatic paradox.",
        ],
        "finalAnswer": "<p>Hydrostatic paradox (the pressure at a given depth is independent of the shape of the vessel).</p>",
        "tip": "The key phrase is 'same height, same pressure'. The total force on the base may differ, but the pressure at a given depth does not.",
    },
    (9, 2): {
        "topic": "ch09-t08",
        "question": "<p>(a) The pressure at a depth below the surface of a liquid open to the atmosphere is greater than atmospheric pressure. The excess pressure at that depth is called ______.</p><p>(b) Calculate the pressure on a swimmer $10$ m below the surface of a lake.</p>",
        "steps": [
            "(a) The excess pressure over atmospheric pressure is called gauge pressure: $P_{gauge} = \\rho gh$.",
            "(b) The absolute pressure is $P = P_a + \\rho gh$.",
            "Substitute $P_a = 1.013 \\times 10^5$ Pa, $\\rho = 10^3\\ \\text{kg m}^{-3}$, $g = 9.8\\ \\text{m s}^{-2}$ and $h = 10$ m.",
            "$P = 1.013 \\times 10^5 + (10^3)(9.8)(10) = 1.993 \\times 10^5$ Pa.",
        ],
        "finalAnswer": "<p>(a) Gauge pressure. (b) $P \\approx 1.99 \\times 10^5$ Pa.</p>",
        "tip": "Distinguish gauge pressure (ρgh) from absolute pressure (P_a + ρgh). The question asks for the pressure on the swimmer, so include atmospheric pressure.",
    },
    (9, 14): {
        "topic": "ch09-t04",
        "question": "<p>(a) State Pascal's law.</p><p>(b) A hydraulic lift has two pistons of cross-sectional areas $A_1$ (small) and $A_2$ (large). A force $F_1$ is applied to the small piston. Using Pascal's law, find the force $F_2$ exerted by the large piston in terms of $F_1$, $A_1$ and $A_2$.</p>",
        "steps": [
            "(a) Pascal's law: for a continuous incompressible fluid in equilibrium, the pressure applied at any point is transmitted equally in all directions and in the same amount.",
            "(b) The pressure on the small piston is $\\frac{F_1}{A_1}$; by Pascal's law this equals the pressure on the large piston, $\\frac{F_2}{A_2}$.",
            "Therefore $\\frac{F_1}{A_1} = \\frac{F_2}{A_2}$, which gives $F_2 = F_1\\frac{A_2}{A_1}$.",
            "The factor $\\frac{A_2}{A_1}$ is the mechanical advantage of the lift.",
        ],
        "finalAnswer": "<p>(a) Pressure applied to an enclosed fluid is transmitted equally in all directions. (b) $F_2 = F_1\\frac{A_2}{A_1}$.</p>",
        "tip": "State Pascal's law in words before using it. The mechanical advantage is the ratio of the piston areas.",
    },
    (9, 19): {
        "topic": "ch09-t05",
        "question": "<p>Derive an expression for the height to which a liquid rises in a capillary tube.</p>",
        "steps": [
            "Consider a capillary tube of radius $a$ dipping into a liquid. The liquid surface is concave, and the pressure just below it is less than the pressure just above it by $\\frac{2S\\cos\\theta}{a}$, where $S$ is the surface tension and $\\theta$ the angle of contact.",
            "At the same horizontal level in the liquid outside the tube, the pressure is atmospheric. The column of liquid of height $h$ exerts a hydrostatic pressure $\\rho gh$.",
            "Equating the two pressures: $\\rho gh = \\frac{2S\\cos\\theta}{a}$.",
            "Therefore $h = \\frac{2S\\cos\\theta}{a\\rho g}$.",
        ],
        "finalAnswer": "<p>$$h = \\frac{2S\\cos\\theta}{a\\rho g}$$</p>",
        "tip": "Explain the pressure difference across the curved meniscus first. For a tube of radius a, the radius of curvature is a/cosθ; that is where cosθ enters.",
    },

    # ----------------------------------------------------------------- CH 10
    (10, 1): {
        "topic": "ch10-t03",
        "question": "<p>Name the substance that has the highest specific heat capacity.</p>",
        "steps": [
            "Water has a specific heat capacity of about $4200\\ \\text{J kg}^{-1}\\text{K}^{-1}$, much larger than most common substances.",
            "This means water needs a large amount of heat to raise its temperature, and it releases a large amount when it cools.",
            "This property moderates the climate near large water bodies and is used in cooling systems.",
        ],
        "finalAnswer": "<p>Water.</p>",
        "tip": "One word is enough, but add the approximate value 4200 J kg⁻¹ K⁻¹ and one consequence for the explanation mark.",
    },
    (10, 3): {
        "topic": "ch10-t03",
        "question": "<p>Explain the anomalous behaviour of water related to thermal expansion.</p>",
        "steps": [
            "Most substances expand when heated and contract when cooled. Water behaves differently between $0^\\circ$C and $4^\\circ$C.",
            "When water is heated from $0^\\circ$C to $4^\\circ$C, it contracts instead of expanding. When it is cooled from $4^\\circ$C to $0^\\circ$C, it expands instead of contracting.",
            "Therefore water has its maximum density at $4^\\circ$C. This is called the anomalous expansion of water.",
        ],
        "finalAnswer": "<p>Water contracts when heated from $0^\\circ$C to $4^\\circ$C and expands when cooled from $4^\\circ$C to $0^\\circ$C; its density is maximum at $4^\\circ$C.</p>",
        "tip": "State the two temperature ranges explicitly: 0 → 4°C (contracts) and 4 → 0°C (expands). The maximum-density temperature is the marked result.",
    },
    (10, 9): {
        "topic": "ch10-t03",
        "question": "<p>At what temperature does water have maximum density and minimum volume?</p>",
        "steps": [
            "Due to anomalous expansion, water contracts when heated from $0^\\circ$C to $4^\\circ$C.",
            "Its volume is minimum, and therefore its density is maximum, at $4^\\circ$C.",
            "Above $4^\\circ$C, water expands normally on heating.",
        ],
        "finalAnswer": "<p>$4^\\circ$C.</p>",
        "tip": "Do not say 0°C. The maximum density is at 4°C, which is why ice forms at the surface of a lake and water at the bottom stays at about 4°C.",
    },

    # ----------------------------------------------------------------- CH 11
    (11, 6): {
        "topic": "ch11-t09",
        "question": "<p>The thermodynamic variable whose value is equal for two systems in thermal equilibrium is called ______.</p>",
        "steps": [
            "The zeroth law of thermodynamics states that if two systems are separately in thermal equilibrium with a third system, they are in thermal equilibrium with each other.",
            "The property that is equal for systems in thermal equilibrium is temperature.",
            "A thermometer uses this property to compare temperatures.",
        ],
        "finalAnswer": "<p>Temperature.</p>",
        "tip": "Link the answer to the zeroth law. Temperature is the quantity that decides the direction of heat flow.",
    },
    (11, 12): {
        "topic": "ch11-t03",
        "question": "<p>Derive an expression for the work done in an isothermal process.</p>",
        "steps": [
            "For a quasi-static process, $W = \\int_{V_1}^{V_2} P\\,dV$.",
            "For an ideal gas, $P = \\frac{\\mu RT}{V}$. In an isothermal process $T$ is constant.",
            "Therefore $W = \\mu RT\\int_{V_1}^{V_2}\\frac{dV}{V} = \\mu RT\\ln\\frac{V_2}{V_1}$.",
            "Using Boyle's law, $\\frac{V_2}{V_1} = \\frac{P_1}{P_2}$, so the work can also be written $W = \\mu RT\\ln\\frac{P_1}{P_2}$.",
        ],
        "finalAnswer": "<p>$$W = \\mu RT\\ln\\frac{V_2}{V_1} = \\mu RT\\ln\\frac{P_1}{P_2}$$</p>",
        "tip": "Take T outside the integral because it is constant. The logarithm is natural (ln), not log base 10.",
    },
    (11, 13): {
        "topic": "ch11-t04",
        "question": "<p>Draw the schematic diagram of a heat engine and explain its working.</p>",
        "steps": [
            "A heat engine has three parts: a hot source at temperature $T_1$, a working substance, and a cold sink at temperature $T_2$.",
            "The working substance absorbs heat $Q_1$ from the source, does work $W$, and rejects heat $Q_2$ to the sink.",
            "By conservation of energy, $Q_1 = W + Q_2$.",
            "The efficiency is $\\eta = \\frac{W}{Q_1} = 1 - \\frac{Q_2}{Q_1}$.",
        ],
        "finalAnswer": "<p>Source ($T_1$) → working substance → sink ($T_2$), with $Q_1 = W + Q_2$ and $\\eta = 1 - \\frac{Q_2}{Q_1}$.</p>",
        "tip": "Draw three boxes (source, engine, sink) with arrows for Q1, W and Q2. Label the temperatures and state that Q1 = W + Q2.",
    },

    # ----------------------------------------------------------------- CH 12
    (12, 5): {
        "topic": "ch12-t04",
        "question": "<p>The pressure exerted by a gas is $P = \\frac{1}{3}nm\\overline{v^2}$, where $n$ is the number density, $m$ the mass of a molecule and $\\overline{v^2}$ the mean square speed. Find the average kinetic energy of a molecule.</p>",
        "steps": [
            "Multiply the given expression by the volume $V$: $PV = \\frac{1}{3}Nm\\overline{v^2}$, where $N = nV$ is the total number of molecules.",
            "For an ideal gas, $PV = NkT$.",
            "Equating the two expressions: $\\frac{1}{3}Nm\\overline{v^2} = NkT$.",
            "The average kinetic energy per molecule is $\\frac{1}{2}m\\overline{v^2} = \\frac{3}{2}kT$.",
        ],
        "finalAnswer": "<p>$$\\overline{K} = \\frac{3}{2}kT$$</p>",
        "tip": "Multiply by V to convert number density n into the total number N. Then compare with PV = NkT and multiply by 3/2.",
    },
    (12, 8): {
        "topic": "ch12-t01",
        "question": "<p>(a) State the law of equipartition of energy.</p><p>(b) A box contains equal numbers of hydrogen and oxygen molecules. If there is a fine hole on top, which gas will leak more rapidly? Why?</p><p>(c) When a gas is heated, its temperature increases. Explain this using the kinetic theory of gases.</p>",
        "steps": [
            "(a) In thermal equilibrium, the total energy of a dynamical system is equally distributed among all its degrees of freedom, with $\\frac{1}{2}kT$ per degree of freedom.",
            "(b) The rms speed is $v_{rms} = \\sqrt{\\frac{3kT}{M}}$, so $v_{rms} \\propto \\frac{1}{\\sqrt{M}}$. Hydrogen has the smaller molar mass, so it moves faster and leaks more rapidly.",
            "(c) The temperature of a gas is proportional to the average kinetic energy of its molecules. Heating increases this kinetic energy, so the molecules move faster and the temperature rises.",
        ],
        "finalAnswer": "<p>(a) $\\frac{1}{2}kT$ per degree of freedom. (b) Hydrogen, because $v_{rms} \\propto 1/\\sqrt{M}$. (c) Heating increases the average molecular kinetic energy, hence the temperature.</p>",
        "tip": "For the leak, compare molar masses and use v_rms ∝ 1/√M. For the heating part, link temperature to average kinetic energy, not to the total energy alone.",
    },
    (12, 10): {
        "topic": "ch12-t03",
        "question": "<p>According to the kinetic theory of gases, 'the collisions between gas molecules are elastic'. State whether this statement is true or false.</p>",
        "steps": [
            "The kinetic theory assumes that collisions between gas molecules are perfectly elastic.",
            "In an elastic collision, kinetic energy is conserved; only the directions and speeds of the molecules change.",
            "This assumption is consistent with the observed constancy of temperature in an isolated gas at equilibrium.",
        ],
        "finalAnswer": "<p>True.</p>",
        "tip": "Explain what 'elastic' means here: no loss of kinetic energy in a collision. This is one of the basic postulates of the kinetic theory.",
    },

    # ----------------------------------------------------------------- CH 13
    (13, 2): {
        "topic": "ch13-t02",
        "question": "<p>The condition for simple harmonic motion is ______.</p>",
        "steps": [
            "A motion is simple harmonic if the acceleration is directly proportional to the displacement from the mean position.",
            "The acceleration must be directed towards the mean position, i.e. opposite to the displacement.",
            "In symbols, $a = -\\omega^2 x$ or $F = -kx$.",
        ],
        "finalAnswer": "<p>$a \\propto -x$: acceleration is proportional to displacement and directed towards the mean position.</p>",
        "tip": "Both parts are required: proportional to displacement and directed towards the mean position. The minus sign carries the second part.",
    },
    (13, 4): {
        "topic": "ch13-t01",
        "question": "<p>(a) Derive an expression for the time period of oscillation of a simple pendulum.</p><p>(b) Can a pendulum clock show the correct time inside a spaceship? Why?</p>",
        "steps": [
            "(a) The restoring torque about the point of suspension is $\\tau = -mgL\\sin\\theta$, where $L$ is the length of the pendulum.",
            "Using $\\tau = I\\alpha$ with $I = mL^2$: $mL^2\\alpha = -mgL\\sin\\theta$, so $\\alpha = -\\frac{g}{L}\\sin\\theta$.",
            "For small oscillations, $\\sin\\theta \\approx \\theta$, so $\\alpha = -\\frac{g}{L}\\theta$.",
            "Comparing with the SHM form $\\alpha = -\\omega^2\\theta$ gives $\\omega = \\sqrt{\\frac{g}{L}}$, hence $T = 2\\pi\\sqrt{\\frac{L}{g}}$.",
            "(b) In a spaceship in orbit, the effective gravity is zero (the body is in free fall). A pendulum cannot oscillate without a restoring force, so the clock cannot show the correct time.",
        ],
        "finalAnswer": "<p>(a) $T = 2\\pi\\sqrt{\\frac{L}{g}}$. (b) No: in a spaceship $g_{eff} = 0$, so the pendulum does not oscillate.</p>",
        "tip": "Use the small-angle approximation and say so. For the spaceship part, the key phrase is 'apparent weightlessness' or 'effective g = 0'.",
    },
    (13, 5): {
        "topic": "ch13-t04",
        "question": "<p>(a) Define simple harmonic motion.</p><p>(b) For an SHM with time period $T = 2$ s, calculate the instantaneous acceleration when the displacement from the mean position is $10$ cm.</p>",
        "steps": [
            "(a) SHM is a motion in which the acceleration is proportional to the displacement from the mean position and is directed towards it: $a \\propto -x$.",
            "(b) $\\omega = \\frac{2\\pi}{T} = \\frac{2\\pi}{2} = \\pi\\ \\text{rad s}^{-1}$.",
            "Convert $x = 10$ cm to $0.10$ m. Then $a = -\\omega^2 x = -\\pi^2(0.10) \\approx -0.987\\ \\text{m s}^{-2}$.",
            "The magnitude of the acceleration is $0.987\\ \\text{m s}^{-2}$, directed towards the mean position.",
        ],
        "finalAnswer": "<p>(a) $a \\propto -x$. (b) $a \\approx -0.99\\ \\text{m s}^{-2}$ (magnitude $0.99\\ \\text{m s}^{-2}$).</p>",
        "tip": "Convert 10 cm to 0.1 m before substituting. Keep the minus sign to show the direction, then state the magnitude separately.",
    },
    (13, 8): {
        "topic": "ch13-t05",
        "question": "<p>(a) Derive the expression for the period of oscillation of a simple pendulum.</p><p>(b) What is the length of a seconds pendulum?</p>",
        "steps": [
            "(a) The restoring torque is $\\tau = -mgL\\sin\\theta$. With $I = mL^2$, $\\alpha = -\\frac{g}{L}\\sin\\theta$.",
            "For small $\\theta$, $\\sin\\theta \\approx \\theta$, so $\\alpha = -\\frac{g}{L}\\theta$. This is SHM with $\\omega^2 = \\frac{g}{L}$.",
            "Therefore $T = 2\\pi\\sqrt{\\frac{L}{g}}$.",
            "(b) A seconds pendulum has $T = 2$ s. Then $L = \\frac{gT^2}{4\\pi^2} = \\frac{9.8 \\times 4}{4\\pi^2} \\approx 0.993$ m, i.e. about $1$ m.",
        ],
        "finalAnswer": "<p>(a) $T = 2\\pi\\sqrt{\\frac{L}{g}}$. (b) $L \\approx 1$ m.</p>",
        "tip": "A seconds pendulum has a period of 2 s, not 1 s. Show the rearrangement L = gT²/4π² before substituting.",
    },
    (13, 9): {
        "topic": "ch13-t01",
        "question": "<p>Derive an expression for the period of a simple pendulum.</p>",
        "steps": [
            "The restoring torque about the point of suspension is $\\tau = -mgL\\sin\\theta$.",
            "Using $\\tau = I\\alpha$ and $I = mL^2$: $mL^2\\alpha = -mgL\\sin\\theta$, so $\\alpha = -\\frac{g}{L}\\sin\\theta$.",
            "For small oscillations, $\\sin\\theta \\approx \\theta$, giving $\\alpha = -\\frac{g}{L}\\theta$.",
            "This is SHM with $\\omega^2 = \\frac{g}{L}$, so $T = 2\\pi\\sqrt{\\frac{L}{g}}$.",
        ],
        "finalAnswer": "<p>$$T = 2\\pi\\sqrt{\\frac{L}{g}}$$</p>",
        "tip": "State the small-angle approximation explicitly. The moment of inertia of the bob about the pivot is mL², not the moment of inertia about its own centre.",
    },
    (13, 10): {
        "topic": "ch13-t05",
        "question": "<p>(a) A particle executes simple harmonic motion according to $x = A\\sin\\omega t$. Draw its displacement-time graph and the corresponding velocity-time graph.</p><p>(b) What is the length of a simple pendulum that ticks seconds if $g = 9.8\\ \\text{m s}^{-2}$ at that place?</p>",
        "steps": [
            "(a) If $x = A\\sin\\omega t$, then $v = \\frac{dx}{dt} = A\\omega\\cos\\omega t$. The velocity-time graph is a cosine curve, ahead of the displacement curve by $\\frac{\\pi}{2}$.",
            "(b) A pendulum that ticks seconds has $T = 2$ s.",
            "Using $T = 2\\pi\\sqrt{\\frac{L}{g}}$, $L = \\frac{gT^2}{4\\pi^2} = \\frac{9.8 \\times 4}{4\\pi^2}$.",
            "Therefore $L \\approx 0.993$ m, i.e. about $1$ m.",
        ],
        "finalAnswer": "<p>(a) A cosine curve of amplitude $A\\omega$, shifted by $\\pi/2$ from the displacement curve. (b) $L \\approx 1$ m.</p>",
        "tip": "Differentiate the displacement to get the velocity graph: a sine becomes a cosine. For the seconds pendulum, use T = 2 s.",
    },

    # ----------------------------------------------------------------- CH 14
    (14, 2): {
        "topic": "ch14-t03",
        "question": "<p>What are beats?</p>",
        "steps": [
            "Beats are produced by the superposition of two sound waves of nearly equal frequencies travelling in the same direction.",
            "The resultant intensity at a point rises and falls periodically: the sound is heard loud, then faint, then loud again.",
            "The number of beats heard per second is the beat frequency, equal to the difference of the two frequencies: $f_{beat} = |f_1 - f_2|$.",
        ],
        "finalAnswer": "<p>Beats are the periodic waxing and waning of intensity produced by two waves of nearly equal frequency; beat frequency $= |f_1 - f_2|$.</p>",
        "tip": "Mention that the frequencies must be close. The beat frequency is the difference, not the average.",
    },
    (14, 3): {
        "topic": "ch14-t05",
        "question": "<p>Explain the speed of a longitudinal wave and state the value of the speed of sound in air at $0^\\circ$C after Laplace's correction.</p>",
        "steps": [
            "For a longitudinal wave in a solid, $v = \\sqrt{\\frac{E}{\\rho}} = \\sqrt{\\frac{Y}{\\rho}}$, where $Y$ is Young's modulus.",
            "In a fluid, $v = \\sqrt{\\frac{B}{\\rho}}$, where $B$ is the bulk modulus.",
            "Laplace corrected Newton's formula by assuming the compressions and rarefactions are adiabatic: $v = \\sqrt{\\frac{\\gamma P}{\\rho}}$.",
            "At $0^\\circ$C and 1 atm, this gives $v \\approx 331\\ \\text{m s}^{-1}$ (about $331.3\\ \\text{m s}^{-1}$).",
        ],
        "finalAnswer": "<p>$$v = \\sqrt{\\frac{\\gamma P}{\\rho}} \\approx 331\\ \\text{m s}^{-1}\\ \\text{at }0^\\circ\\text{C}$$</p>",
        "tip": "State Laplace's correction: the process is adiabatic, so use γP/ρ instead of P/ρ. The value 331 m/s is for 0°C, not room temperature.",
    },
    (14, 5): {
        "topic": "ch14-t02",
        "question": "<p>(a) A string is stretched between two fixed supports and a note is heard when it is plucked at its middle.</p><p>(i) How are standing waves produced in the string?</p><p>(ii) Derive expressions for the frequencies of the first two modes of vibration.</p><p>(b) In a stationary wave, where will a person hear a louder sound: at a node or at an antinode?</p>",
        "steps": [
            "(a)(i) The incident wave and its reflection from the fixed ends superpose. For certain frequencies, the superposition produces a standing wave with nodes at the fixed ends.",
            "(ii) For the first mode, $L = \\frac{\\lambda_1}{2}$, so $\\lambda_1 = 2L$ and $f_1 = \\frac{V}{2L}$.",
            "For the second mode, $L = \\lambda_2$, so $\\lambda_2 = L$ and $f_2 = \\frac{V}{L} = 2f_1$.",
            "(b) The displacement is maximum at an antinode and zero at a node, so the sound is louder at an antinode.",
        ],
        "finalAnswer": "<p>(a)(i) By superposition of the incident and reflected waves. (ii) $f_1 = \\frac{V}{2L}$, $f_2 = \\frac{V}{L} = 2f_1$. (b) At an antinode.</p>",
        "tip": "Draw the first two standing-wave patterns: one loop and two loops. Fixed ends are nodes; the middle of a loop is an antinode.",
    },
    (14, 6): {
        "topic": "ch14-t01",
        "question": "<p>(a) A transverse harmonic wave is described by $y = 3.0\\sin(0.018x + 36t)$, where $x$ and $y$ are in cm. What is its amplitude?</p><p>(b) A string of length $L$, fixed at both ends, vibrates in its fundamental mode. Draw the standing-wave patterns for the fundamental and the second harmonic. If $V$ is the wave speed, write the equations for the first and second harmonic frequencies.</p>",
        "steps": [
            "(a) Compare with $y = A\\sin(kx + \\omega t)$: the amplitude is $A = 3.0$ cm.",
            "(b) The fundamental has one loop and the second harmonic has two loops. For the first harmonic, $L = \\frac{\\lambda_1}{2}$, so $f_1 = \\frac{V}{2L}$.",
            "For the second harmonic, $L = \\lambda_2$, so $f_2 = \\frac{V}{L} = 2f_1$.",
        ],
        "finalAnswer": "<p>(a) $3.0$ cm. (b) One loop and two loops; $f_1 = \\frac{V}{2L}$, $f_2 = \\frac{V}{L} = 2f_1$.</p>",
        "tip": "The amplitude is the coefficient of the sine, not the wave number. For the second harmonic, draw two loops with a node at the centre.",
    },
    (14, 7): {
        "topic": "ch14-t05",
        "question": "<p>Write the equation for the speed of a transverse wave on a stretched string.</p>",
        "steps": [
            "For a string under tension $T$ and linear mass density $\\mu$, the speed of a transverse wave is $v = \\sqrt{\\frac{T}{\\mu}}$.",
            "$T$ is the tension in the string and $\\mu$ is its mass per unit length (kg m$^{-1}$).",
            "Increasing the tension increases the speed; a heavier string (larger $\\mu$) has a lower speed.",
        ],
        "finalAnswer": "<p>$$v = \\sqrt{\\frac{T}{\\mu}}$$</p>",
        "tip": "Define both symbols: T is tension, μ is linear mass density. Do not confuse μ with the coefficient of friction.",
    },
    (14, 9): {
        "topic": "ch14-t02",
        "question": "<p>In the case of stationary waves, the displacement of a particle at a node is ______.</p>",
        "steps": [
            "A node is a point of destructive interference, where the two superposing waves are always in opposite phase.",
            "The resultant displacement at a node is always zero.",
            "An antinode is the point of constructive interference, where the displacement is maximum.",
        ],
        "finalAnswer": "<p>Zero.</p>",
        "tip": "Add the contrast with an antinode: zero at a node, maximum at an antinode. That earns the explanation mark.",
    },
    (14, 10): {
        "topic": "ch14-t02",
        "question": "<p>(a) Draw the patterns of the first two modes of vibration in a closed pipe.</p><p>(b) Show that in a closed pipe the frequencies of these two modes are in the ratio $1 : 3$.</p>",
        "steps": [
            "(a) In a closed pipe, the closed end is a node and the open end is an antinode. The first mode has one quarter of a wavelength in the pipe; the next has three quarters.",
            "(b) First mode: $L = \\frac{\\lambda_1}{4}$, so $\\lambda_1 = 4L$ and $f_1 = \\frac{V}{4L}$.",
            "Second mode: $L = \\frac{3\\lambda_2}{4}$, so $\\lambda_2 = \\frac{4L}{3}$ and $f_2 = \\frac{3V}{4L} = 3f_1$.",
            "Therefore $f_1 : f_2 = 1 : 3$.",
        ],
        "finalAnswer": "<p>(a) One quarter-wave, then three quarter-waves. (b) $f_1 = \\frac{V}{4L}$, $f_2 = \\frac{3V}{4L}$, so $f_1 : f_2 = 1 : 3$.</p>",
        "tip": "A closed pipe has only odd harmonics, so its second mode is the third harmonic. Draw the node at the closed end and the antinode at the open end for both patterns.",
    },
    (14, 11): {
        "topic": "ch14-t01",
        "question": "<p>A wave travelling along a string is described by $y(x,t) = 0.005\\sin(80.0x - 3.0t)$, with all quantities in SI units. Calculate (a) the amplitude, (b) the wavelength, and (c) the period and frequency of the wave.</p>",
        "steps": [
            "Compare with the standard form $y = A\\sin(kx - \\omega t)$: $A = 0.005$ m, $k = 80.0\\ \\text{m}^{-1}$ and $\\omega = 3.0\\ \\text{rad s}^{-1}$.",
            "(a) Amplitude $A = 0.005$ m.",
            "(b) Wavelength $\\lambda = \\frac{2\\pi}{k} = \\frac{2\\pi}{80.0} \\approx 0.0785$ m.",
            "(c) Period $T = \\frac{2\\pi}{\\omega} = \\frac{2\\pi}{3.0} \\approx 2.09$ s; frequency $f = \\frac{1}{T} \\approx 0.478$ Hz.",
        ],
        "finalAnswer": "<p>(a) $0.005$ m; (b) $0.0785$ m; (c) $T \\approx 2.09$ s, $f \\approx 0.478$ Hz.</p>",
        "tip": "Write down A, k and ω before calculating. The wavelength uses k, while the period uses ω; do not mix them up.",
    },
}
