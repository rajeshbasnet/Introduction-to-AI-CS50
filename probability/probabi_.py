from model import model

probability = model.probability(X=[
    [0, 1, 0, 0] # Rain: none: 0, Maintenance: no: 1, Train:on time: 0, Appointment: attend: 0
])

probability_i_miss_appointment = model.probability(X=[
    [0, 1, 0, 1] # Rain: none: 0, Maintenance: no: 1, Train:on time: 0, Appointment: delay: 1
])


print(probability)
print(probability_i_miss_appointment)
