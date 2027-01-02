import numpy
from itertools import product
from pomegranate.bayesian_network import BayesianNetwork
from pomegranate.distributions import Categorical, ConditionalCategorical

## Categorical doesn't allow string notation like dict
## Given probabilities are under assumptions not calculated

## Rain
## none = 0.7
## light = 0.2
## heavy = 0.1
rain = Categorical([[0.7, 0.2, 0.1]])

## Maintenance
## Since, it has parent Rain and not standalone distribution. We do have
## standalone possible values for its node. i.e. it must have conditional
## probability distribution
maintenance = ConditionalCategorical([[
    [0.4, 0.6],  # Rain none => yes, no => 0.4, 0.6
    [0.2, 0.8],  # Rain light => yes, no => 0.2, 0.6
    [0.1, 0.9],  # Rain heavy => yes, no => 0.1, 0.9
]])

## Train
## Train has 2 parents (Rain, Maintenance)
## O = one time
## D = delayed
train = ConditionalCategorical([
    [
        #    Yes         No
        #  O    D      O    D
        [[0.8, 0.2], [0.9, 0.1]],  # None, {Y/N}, {O/D}
        [[0.6, 0.4], [0.7, 0.3]],  # Light, {Y/N}, {O/D}
        [[0.4, 0.6], [0.5, 0.5]]  # Heavy, {Y/N}, {O/D}
    ]
])

## Appointment
# Attend or Delay
appointment = ConditionalCategorical([
    [
        # A    D
        [0.9, 0.1],  # On time
        [0.6, 0.4]  # Delayed
    ]
])

model = BayesianNetwork()

## Add distributions
model.add_distributions([rain, maintenance, train, appointment])

## Add edges
model.add_edge(rain, maintenance)
model.add_edge(rain, train)
model.add_edge(maintenance, train)
model.add_edge(train, appointment)

### This is not needed for model to generate probability
### These are just possible combinations
X = numpy.array(list(product(
    range(3),
    range(2),
    range(2),
    range(2),
)))  ## all possible combinations in array

print(X)

