
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# --------------------------------
# 1. Define input and output variables
# --------------------------------

traffic = ctrl.Antecedent(np.arange(0, 101, 1), 'traffic')
waiting = ctrl.Antecedent(np.arange(0, 121, 1), 'waiting')
green_time = ctrl.Consequent(np.arange(10, 61, 1), 'green_time')

# --------------------------------
# 2. Define membership functions
# --------------------------------

# Traffic density
traffic['low'] = fuzz.trimf(traffic.universe, [0, 0, 40])
traffic['medium'] = fuzz.trimf(traffic.universe, [20, 50, 80])
traffic['high'] = fuzz.trimf(traffic.universe, [60, 100, 100])

# Waiting time
waiting['short'] = fuzz.trimf(waiting.universe, [0, 0, 40])
waiting['medium'] = fuzz.trimf(waiting.universe, [20, 60, 100])
waiting['long'] = fuzz.trimf(waiting.universe, [80, 120, 120])

# Green signal duration
green_time['short'] = fuzz.trimf(green_time.universe, [10, 10, 30])
green_time['medium'] = fuzz.trimf(green_time.universe, [20, 35, 50])
green_time['long'] = fuzz.trimf(green_time.universe, [40, 60, 60])

# --------------------------------
# 3. Define fuzzy rules
# --------------------------------

rule1 = ctrl.Rule(
    traffic['low'] & waiting['short'],
    green_time['short']
)

rule2 = ctrl.Rule(
    traffic['low'] & waiting['long'],
    green_time['medium']
)

rule3 = ctrl.Rule(
    traffic['medium'] & waiting['short'],
    green_time['medium']
)

rule4 = ctrl.Rule(
    traffic['medium'] & waiting['medium'],
    green_time['medium']
)

rule5 = ctrl.Rule(
    traffic['high'] & waiting['short'],
    green_time['long']
)

rule6 = ctrl.Rule(
    traffic['high'] & waiting['medium'],
    green_time['long']
)

rule7 = ctrl.Rule(
    traffic['high'] & waiting['long'],
    green_time['long']
)

rule8 = ctrl.Rule(
    traffic['low'] & waiting['medium'],
    green_time['medium']
)

rule9 = ctrl.Rule(
    traffic['medium'] & waiting['long'],
    green_time['long']
)

# --------------------------------
# 4. Create control system
# --------------------------------

traffic_control = ctrl.ControlSystem([
    rule1, rule2, rule3, rule4, rule5,
    rule6, rule7, rule8, rule9
])

simulation = ctrl.ControlSystemSimulation(traffic_control)

# --------------------------------
# 5. Take input from user
# --------------------------------

print("INTELLIGENT TRAFFIC CONTROL SYSTEM")
print("----------------------------------")

density = float(input("Enter traffic density (0-100): "))
wait = float(input("Enter waiting time (0-120 seconds): "))

if not (0 <= density <= 100 and 0 <= wait <= 120):
    raise ValueError("Input values are outside the allowed range.")

# --------------------------------
# 6. Apply fuzzy logic
# --------------------------------

simulation.input['traffic'] = density
simulation.input['waiting'] = wait

simulation.compute()

duration = simulation.output['green_time']

print("\n----- TRAFFIC SIGNAL RESULT -----")
print("Traffic Density:", density)
print("Waiting Time:", wait)
print("Recommended Green Signal:", round(duration, 2), "seconds")

# --------------------------------
# 7. Display membership functions
# --------------------------------

traffic.view()
waiting.view()
green_time.view()

plt.show()
