from manim import *

class Intro(Scene):
    def construct(self):
        name = Tex("physics", "T\kern-.1667em", "\makebox[0pt]{}\lower.5ex\hbox{E}\kern-.125emX{\sf ercises}")
        name.move_to(ORIGIN)

        self.play(Create(name[0]))
        self.play(Create(name[2]))
        self.add(name[1])
        self.wait(2)
        self.play(name.animate.to_corner(DOWN + LEFT).scale(.5))
        self.wait(2)
