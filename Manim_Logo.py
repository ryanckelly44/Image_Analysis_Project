# The following is an attempt to use the manim package to replicate the CBF logo as a video.
# Really a pointless sideproject but i want to see what can be done

# Following function will produce the CBF logo 

%%manim -qm ComputationalBiologyStyle

from manim import *
import numpy as np

class ComputationalBiologyStyle(Scene):
    def construct(self):

        c1 = Circle(radius=2.0, color=TEAL).shift(LEFT*3 + UP)
        c2 = Circle(radius=1.2, color=TEAL).shift(LEFT*1.5 + DOWN)
        c3 = Circle(radius=0.8, color=TEAL).shift(LEFT*2.5 + DOWN*1.5)
        c4 = Circle(radius=0.5, color=TEAL).shift(LEFT + DOWN*0.5)

        circles = VGroup(c1, c2, c3, c4)

        self.play(Create(circles))

        orbit_center = c1.get_center()
        orbit_radius = 0.6

        particle = Dot(color=PURPLE)
        particle.move_to(orbit_center + RIGHT * orbit_radius)

        theta = ValueTracker(0)

        particle.add_updater(
            lambda m: m.move_to(
                orbit_center +
                orbit_radius * np.array([
                    np.cos(theta.get_value()),
                    np.sin(theta.get_value()),
                    0
                ])
            )
        )

        self.add(particle)

        c2.add_updater(
            lambda m, dt: m.rotate(
                0.3 * dt,
                about_point=c1.get_center()
            )
        )

        c3.add_updater(
            lambda m, dt: m.rotate(
                -0.5 * dt,
                about_point=c2.get_center()
            )
        )

        c4.add_updater(
            lambda m, dt: m.rotate(
                0.8 * dt,
                about_point=c3.get_center()
            )
        )

        label = Text("A wild circle appears!")
        label.next_to(circles, RIGHT, buff=0.7)

        self.play(Write(label))
        self.wait(0.5)

        self.play(
        theta.animate.set_value(12 * PI),
            run_time=10,
            rate_func=linear
)

