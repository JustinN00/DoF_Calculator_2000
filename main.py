LENS_FOCAL_LENGTH = 0
FOCUS_DISTANCE = 0
F_NUMBER = 0
CIRCLE_OF_CONFUSION = 0



class DoFCalculator:
    def __init__(self):
        self.lens_focal_length = 0
        self.focus_distance = 0
        self.f_number = 0
        self.circle_of_confusion = 0


    @property
    def hyperfocal_distance(self):
        return (
            (self.focal_length * self.focal_length)/
            (self.f_number*self.circle_of_confusion)
            ) + self.focal_length
    
    @property
    def near_acceptable_sharpness(self):
        hyperfocal_distance = self.hyperfocal_distance

        return (
            (self.focus_distance * (hyperfocal_distance - self.lens_focal_length))/
            (hyperfocal_distance + self.focus_distance - (2 * self.focus_distance))
            )


    @property
    def far_acceptable_sharpness(self):
        hyperfocal_distance = self.hyperfocal_distance

        return (
            (self.focus_distance * (hyperfocal_distance - self.lens_focal_length))/
            (hyperfocal_distance - self.focus_distance)
        )

    


if __name__ == "__main__":
    calc = DoFCalculator()
    calc.lens_focal_length = LENS_FOCAL_LENGTH
    calc.focus_distance = FOCUS_DISTANCE
    calc.f_number = F_NUMBER
    calc.circle_of_confusion = CIRCLE_OF_CONFUSION