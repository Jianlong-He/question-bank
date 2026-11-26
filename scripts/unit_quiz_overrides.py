"""Reviewed quiz-only adaptations of worksheet questions.

Phrase answers use selectable options. Source worksheet IDs keep these edits
attached to their original questions if quiz selection order changes.
"""
import re

STANDARD_OVERRIDES = {}


def choice(sheet, question, prompt, correct, *distractors):
    grade, unit = re.match(r'G(\d+)U(\d+)W', sheet).groups()
    source = f'worksheets/Grade {grade}/G{grade}Unit {unit}/{sheet}.csv'
    options = [correct, *distractors]
    assert len(options) == len(set(options)) == 4
    assert all(len(option.split()) <= 8 for option in options)
    # Spread correct positions across the collection, reproducibly.
    offset = len(STANDARD_OVERRIDES) % 4
    options = options[offset:] + options[:offset]
    STANDARD_OVERRIDES[source, str(question)] = {
        'Question Choices': 'Select ' + prompt + ' ~~' + ' | '.join(options) + '~~',
        'Question Answers': correct,
    }


choice('G10U11W4', 1, 'the two tools allowed in a classical Euclidean construction.',
       'compass and unmarked straightedge', 'protractor and marked ruler',
       'compass and protractor', 'marked ruler and set square')

choice('G5U1W2', 6, 'the word form of 6.009.',
       'six and nine thousandths', 'six and nine hundredths',
       'six and nine tenths', 'six thousand nine')
choice('G5U11W2', 3, 'the volume unit when lengths are measured in meters.',
       'cubic meters', 'square meters', 'meters', 'cubic centimeters')

choice('G10U1W1', 1, 'the transformation from y=|x| to y=|x-4|+3.',
       '4 units right and 3 units up', '4 units left and 3 units up',
       '4 units right and 3 units down', '3 units right and 4 units up')
choice('G10U1W2', 6, 'the domain of f(x)=x^2 for x<1 and f(x)=4 for x>=1.',
       'all real numbers', 'x < 1', 'x >= 1', 'x >= 0')
choice('G10U3W10', 1, 'the shift from y=x^2 to y=(x-5)^2+2.',
       '5 units right and 2 units up', '5 units left and 2 units up',
       '5 units right and 2 units down', '2 units right and 5 units up')
choice('G10U6W1', 1, 'the meaning of x^(1/2) for x >= 0.',
       'the square root of x', 'the cube root of x',
       'one half of x', 'the square of x')
choice('G10U9W3', 1, 'the ratio defining sine of an acute angle in a right triangle.',
       'opposite / hypotenuse', 'adjacent / hypotenuse',
       'opposite / adjacent', 'hypotenuse / opposite')
choice('G10U9W3', 3, 'the ratio defining tangent of an acute angle in a right triangle.',
       'opposite / adjacent', 'adjacent / opposite',
       'opposite / hypotenuse', 'adjacent / hypotenuse')
choice('G10U11W3', 1, 'what a radius does to a chord when it meets the chord at a right angle.',
       'divides the chord into two equal parts', 'divides the chord in a 1:2 ratio',
       'makes the chord a diameter', 'makes the chord tangent to the circle')
choice('G10U12W2', 2, 'the position of the vertex of a nondegenerate parabola relative to its focus and directrix.',
       'halfway from the focus to the directrix', 'at the focus',
       'on the directrix', 'twice as far from focus as directrix')
choice('G10U13W1', 1, 'the probability formula for an event with equally likely outcomes.',
       'favorable outcomes / total outcomes', 'total outcomes / favorable outcomes',
       'favorable outcomes + total outcomes', 'total outcomes - favorable outcomes')
choice('G10U13W1', 4, 'the basis of experimental probability.',
       'relative frequencies from observed trials', 'theoretical equally likely outcomes alone',
       'a prediction without observations', 'the largest observed measurement')
choice('G10U13W1', 6, 'the basis of theoretical probability for equally likely outcomes.',
       'a mathematical model of possible outcomes', 'relative frequencies from observed trials only',
       'the most recent outcome only', 'the order in which trials occur')

choice('G11U6W1', 1, 'the transformation from y=f(x) to y=f(x-4)+3.',
       '4 units right and 3 units up', '4 units left and 3 units up',
       '4 units right and 3 units down', '3 units right and 4 units up')
choice('G11U6W3', 1, 'the change from y=f(x) to y=3f(x).',
       'vertical stretch by factor 3', 'vertical compression by factor 1/3',
       'horizontal stretch by factor 3', 'translation 3 units upward')
choice('G11U6W3', 4, 'the change from y=f(x) to y=f(x/4).',
       'horizontal stretch by factor 4', 'horizontal compression by factor 1/4',
       'vertical stretch by factor 4', 'translation 4 units right')
choice('G11U9W3', 1, 'the correct spacing for a linear horizontal axis counting years from 0 to 10.',
       'equal distances for equal time intervals', 'increasing distances for equal time intervals',
       'decreasing distances for equal time intervals', 'spacing determined by the plotted heights')
choice('G11U10W1', 1, 'the meaning of population in a statistical study.',
       'the entire group of interest', 'only the individuals selected for measurement',
       'only individuals who volunteer', 'only individuals with above-average results')
choice('G11U10W1', 2, 'the meaning of sample in a statistical study.',
       'a subset of the population', 'the average of all recorded measurements',
       'the difference between maximum and minimum', 'the number of possible outcomes')
choice('G11U10W1', 4, 'the bias most directly caused by surveying only students leaving the gym about exercise habits.',
       'selection bias from underrepresenting other students', 'measurement bias from an uncalibrated scale',
       'recall bias from forgetting past activities', 'interviewer bias from a leading question')
choice('G11U10W1', 8, 'the design feature that helps separate a treatment effect from other influences.',
       'random assignment with a control group', 'letting participants choose their treatment group',
       'giving everyone the treatment without comparison', 'comparing groups chosen for different starting health')
choice('G11U11W1', 2, 'the binomial condition requiring an unchanged chance of success from trial to trial.',
       'constant probability of success', 'a fixed number of trials',
       'independent trials', 'exactly two possible outcomes per trial')
choice('G11U11W1', 8, 'what the horizontal axis of a binomial probability distribution graph usually represents.',
       'number of successes', 'probability of each success count',
       'cumulative probability', 'the sample mean')
choice('G11U12W1', 1, 'the general shape of a normal distribution.',
       'a symmetric bell-shaped curve', 'a uniform rectangular shape',
       'a curve with a long right tail', 'a curve with two separated peaks')

choice('G12U3W4', 1, 'what happens to the moduli when two nonzero complex numbers in polar form are multiplied.',
       'the moduli are multiplied', 'the moduli are added',
       'the smaller modulus is subtracted', 'the moduli are always unchanged')
choice('G12U5W1', 1, 'the four nondegenerate conic sections.',
       'circle / ellipse / parabola / hyperbola', 'circle / ellipse / triangle / hyperbola',
       'circle / rectangle / parabola / hyperbola', 'sphere / ellipse / parabola / hyperbola')
choice('G12U7W3', 1, 'the condition for the matrix product AB to be defined.',
       'columns of A equal rows of B', 'rows of A equal columns of B',
       'A and B have equal row counts', 'A and B have equal column counts')
choice('G12U8W4', 6, 'the source used to estimate empirical probabilities.',
       'relative frequencies in observed data', 'theoretical equally likely outcomes alone',
       'a prediction without observations', 'the largest possible outcome')
choice('G12U9W1', 1, 'the constant relating consecutive terms of a geometric sequence with nonzero terms.',
       'common ratio', 'common difference', 'common sum', 'common product')
choice('G12U9W3', 1, 'the triangular array containing the coefficients C(n,k) of (x+y)^n for nonnegative integer n.',
       "Pascal's triangle", 'a multiplication table', 'a Fibonacci spiral', 'a unit circle')
choice('G12U9W4', 1, 'the constant relating consecutive terms of an arithmetic sequence.',
       'common difference', 'common ratio', 'common sum', 'common product')
choice('G12U10W1', 1, 'what a finite limit lim x->a f(x) describes.',
       'the value f(x) approaches as x approaches a', 'the function value f(a) in every case',
       'the slope of f at a', 'the maximum value of f near a')
choice('G12U10W6', 1, 'the first continuity condition at an interior point x=a, using the checklist ordered as value, finite limit, agreement.',
       'f(a) is defined', 'f(a) must equal zero',
       'f has a derivative at a', 'f is increasing near a')
choice('G12U10W7', 1, 'the classification when f(x) approaches positive infinity as x approaches a.',
       'an infinite limit', 'a finite positive limit', 'a limit of zero', 'a finite negative limit')
choice('G12U10W8', 1, 'what lim x->infinity f(x) describes.',
       'behavior as x increases without bound', 'behavior as x approaches zero',
       'behavior as x approaches negative infinity', 'the value of f at its maximum')
