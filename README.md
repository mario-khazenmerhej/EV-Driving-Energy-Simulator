<h1 align="center">⚡ EV Driving & Energy Simulator</h1>

<p align="center">
  An interactive simulation of electric vehicle dynamics, battery performance and energy consumption.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white">
  <img src="https://img.shields.io/badge/Electrical_Engineering-164B73?style=for-the-badge">
  <img src="https://img.shields.io/badge/Physics_Simulation-198754?style=for-the-badge">
</p>

<img width="1787" height="937" alt="download" src="https://github.com/user-attachments/assets/296d623d-30fb-46ee-8da8-60bf27f3b1ca" />


---

## 📖 About the project

I started this project while learning Python and wanted to apply what I was learning to electrical engineering.

The first version was a simple calculator. Given a 75 kWh battery charged to 80% and an energy consumption of 0.15 kWh/km, the estimated driving range was 400 km.

But where does that 0.15 come from?

I decided to calculate energy consumption using the physical forces acting on a moving vehicle and investigate how different driving conditions affect its range.

As the project progressed, I became interested in what happens inside the battery itself.

How much current does the battery supply when the vehicle accelerates? How much energy is lost as heat? Why do some electric vehicles use an 800 V architecture instead of 400 V? How much energy can actually be recovered during braking?

These questions gradually turned a basic driving range calculator into an interactive electric vehicle simulator.

The application now allows users to select different vehicles, modify their electrical and mechanical characteristics, simulate driving conditions and observe how energy flows between the battery, motor and wheels.
<p align="center">
  <a href="https://ev-driving-energy-simulator.streamlit.app/">
    <img src="https://img.shields.io/badge/%E2%9C%93_Launch_Simulator-00C853?style=for-the-badge" alt="Launch Simulator">
  </a>
</p>

## Development process

My main focus was on understanding the mathematical equations behind the simulation and translating them into Python.

I developed the project gradually, starting with basic energy calculations before introducing vehicle dynamics and electrical losses.

Throughout the project, I worked with several programming concepts.

- Variables and mathematical operations
- Conditional statements
- Loops and iterations
- Functions and return values
- Lists and dictionaries
- Input validation and error handling
- Modular programming
- Numerical calculations
- Data visualization

I separated the physical equations from the main application so that individual calculations could be tested and modified independently.

ChatGPT developed most of the graphical user interface, interactive simulations, animations and visual elements, including the real-time driving environment and energy flow diagram.

My objective throughout this project was to understand the engineering principles behind the calculations while developing my programming skills.

---

## ⚙️ How it works

The simulator combines vehicle specifications, environmental conditions and electrical parameters to estimate the energy required to move an electric vehicle.

The application is divided into four interactive sections.

| Section | Function |
|---|---|
| 🚗 Vehicle | Select a vehicle and modify its mechanical characteristics. |
| 🌦️ Road & Weather | Adjust temperature, wind speed, road inclination and climate control. |
| 🔋 Battery | Investigate voltage, current, internal resistance, efficiency and electrical losses. |
| 🏁 Drive Lab | Simulate acceleration, cruising, braking and energy recovery in real time. |

### 🚘 Available vehicles

The simulator includes five electric vehicles with specifications obtained from manufacturer documentation.

| Vehicle | Battery capacity | Vehicle mass | Drag coefficient |
|---|---:|---:|---:|
| BYD SEAL Excellence AWD | 82.5 kWh | 2,185 kg | 0.219 |
| BMW i4 eDrive40 | 80.7 kWh | 2,050 kg | 0.24 |
| Mercedes-Benz EQS 450+ | 107.8 kWh | 2,405 kg | 0.20 |
| Porsche Taycan 4S | 82.3 kWh | 2,170 kg | 0.22 |
| Nissan LEAF Acenta | 39 kWh | 1,518 kg | 0.28 |

Selecting a vehicle automatically updates its battery capacity, mass, voltage, aerodynamic properties and animated body design.

The user can also modify these parameters individually to investigate their influence on vehicle performance.

> [!NOTE]
> Specifications depend on model year, configuration and measurement standards. Some parameters are estimated where exact manufacturer data was unavailable.

### 📚 Vehicle specification sources

- [BYD SEAL Technical Specifications](https://www.byd.com/content/dam/byd-site/hr/pdfs/seal/BYD_SEAL-0224-BPS-EN-V4-web.pdf)
- [BMW i4 Technical Data](https://www.press.bmwgroup.com/mexico/article/attachment/T0334074ES/480974)
- [Mercedes-Benz EQS Environmental Check](https://group.mercedes-benz.com/documents/sustainability/product/mercedes-benz-environmental-check-mb-eqs.pdf)
- [Porsche Taycan 4S Technical Data](https://newsroom.porsche.com/dam/jcr%3A6f919575-99ea-4d5d-8063-dc466e7dfd87/pag-taycan-4s-td-en.pdf.PDF)
- [Nissan LEAF Technical Specifications](https://www.nissan.co.uk/content/dam/Nissan/gb/brochures/Vehicles/Nissan_Leaf_UK.pdf)

Vehicle logos are sourced from the [Car Logos Dataset](https://github.com/filippofilip95/car-logos-dataset) and belong to their respective manufacturers.

### 🔄 Calculation process

| Step | Calculation | Description |
|:---:|---|---|
| 01 | 🔋 Available energy | Calculates the remaining battery energy. |
| 02 | 🌡️ Air density | Determines air density at the selected temperature. |
| 03 | 🌬️ Relative velocity | Accounts for headwind and tailwind. |
| 04 | 💨 Aerodynamic drag | Calculates the force exerted by the surrounding air. |
| 05 | 🛞 Rolling resistance | Estimates resistance caused by tyre deformation. |
| 06 | ⛰️ Slope force | Accounts for gravity on inclined roads. |
| 07 | 🚀 Acceleration force | Calculates the force required to change vehicle speed. |
| 08 | 🚗 Total driving force | Combines the forces acting on the vehicle. |
| 09 | ⚙️ Mechanical power | Calculates the power required at the wheels. |
| 10 | ⚡ Battery power | Accounts for drivetrain efficiency and auxiliary loads. |
| 11 | ♻️ Regenerative braking | Estimates electrical power recovered during braking. |
| 12 | 🔌 Battery current | Determines the current supplied or received by the battery. |
| 13 | 📉 Voltage drop | Calculates the voltage change caused by internal resistance. |
| 14 | 🔋 Terminal voltage | Determines the voltage available at the battery terminals. |
| 15 | 🔥 Heat losses | Calculates power dissipated as heat inside the battery. |
| 16 | ⚡ Total battery power | Includes internal electrical losses. |
| 17 | 📊 Battery efficiency | Determines the efficiency of energy transfer. |
| 18 | 🔌 Maximum battery power | Calculates the theoretical power limit of the battery model. |
| 19 | 📉 Energy consumption | Determines the energy consumed per kilometre. |
| 20 | 🛣️ Driving range | Estimates the distance the vehicle can travel. |
| 21 | 🏁 Driving simulation | Updates vehicle speed, distance and remaining energy over time. |

### 📈 Driving range and optimal speed

The simulator repeats the steady-state calculations for every integer speed between 1 and 250 km/h.

This allows the user to investigate how driving speed affects energy consumption and identify the most energy-efficient speed under the selected conditions.

- 🔴 **Red circle** represents the selected driving speed.
- 🟢 **Green diamond** represents the speed that produces the greatest estimated range.

The graph updates automatically whenever a parameter changes.

### 🔋 Battery simulation

The battery section allows users to investigate the electrical behaviour of an electric vehicle battery.

The following quantities are calculated and displayed.

- Battery current
- Open-circuit voltage
- Terminal voltage
- Voltage drop
- Internal resistance
- Heat losses
- Battery efficiency
- Maximum theoretical power

The simulator also allows users to compare 400 V and 800 V battery architectures under the same power demand.

### ⚡ Real-time energy flow

An animated energy flow diagram illustrates how electrical energy moves through the vehicle.

During acceleration and cruising, energy flows from the battery through the inverter and motor to the wheels.

During regenerative braking, the motor acts as a generator and part of the mechanical energy is converted back into electrical energy.

The diagram also displays energy losses and auxiliary power consumption.

### 🏁 Drive Lab

Drive Lab allows the user to control a virtual electric vehicle and observe its behaviour over time.

The vehicle starts from rest and accelerates towards a selected target speed.

The user can adjust acceleration and braking rates, change the target speed and observe how these changes affect battery performance.

| Live measurement | Unit |
|---|:---:|
| Vehicle speed | km/h |
| Acceleration | m/s² |
| Distance travelled | km |
| Battery charge | % |
| Battery power | kW |
| Net energy consumed | kWh |
| Energy recovered | Wh |
| Elapsed time | min:s |

The simulation also includes animated vehicle movement, wheel rotation, road inclination, weather effects and a day-night cycle.

---

## 📐 Mathematical model

Click on each equation to expand its formula and variable definitions.

### 🚗 Vehicle dynamics

<details>
<summary><b>🔋 01. Available battery energy</b></summary>

```math
E_a = C \times \frac{B}{100}
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| E<sub>a</sub> | Available battery energy | kWh |
| C | Battery capacity | kWh |
| B | Battery charge percentage | % |

</details>

<details>
<summary><b>🌡️ 02. Air density</b></summary>

Air density is estimated using the ideal gas law at constant atmospheric pressure.

```math
\rho = \frac{p}{R_a(T+273.15)}
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| ρ | Air density | kg/m³ |
| p | Atmospheric pressure (101325) | Pa |
| R<sub>a</sub> | Specific gas constant for dry air (287.05) | J/(kg·K) |
| T | Outside temperature | °C |
| 273.15 | Celsius to Kelvin conversion offset | K |

Colder air is denser and increases aerodynamic resistance under otherwise identical conditions.

</details>

<details>
<summary><b>🌬️ 03. Relative velocity</b></summary>

```math
v_{rel} = \frac{v-v_w}{3.6}
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| v<sub>rel</sub> | Vehicle velocity relative to the air | m/s |
| v | Vehicle speed relative to the road | km/h |
| v<sub>w</sub> | Signed wind speed | km/h |
| 3.6 | Conversion factor from km/h to m/s | — |

A headwind is represented by a negative wind speed and a tailwind by a positive wind speed.

For example, a vehicle travelling at 80 km/h against a 20 km/h headwind experiences a relative air speed of 100 km/h.

</details>

<details>
<summary><b>💨 04. Aerodynamic drag</b></summary>

```math
F_d = \frac{1}{2}\rho C_d A v_{rel}|v_{rel}|
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| F<sub>d</sub> | Aerodynamic resistance force | N |
| ρ | Air density | kg/m³ |
| C<sub>d</sub> | Drag coefficient | — |
| A | Frontal area | m² |
| v<sub>rel</sub> | Relative air velocity | m/s |

The absolute value preserves the direction of the aerodynamic force when a tailwind exceeds the vehicle's speed.

</details>

<details>
<summary><b>🛞 05. Rolling resistance</b></summary>

```math
F_r = C_{rr}mg\cos(\theta)
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| F<sub>r</sub> | Rolling resistance force | N |
| C<sub>rr</sub> | Rolling resistance coefficient | — |
| m | Vehicle mass | kg |
| g | Gravitational acceleration (9.81) | m/s² |
| θ | Road inclination | rad |

The user enters the road inclination in degrees, which is converted to radians before calculation.

</details>

<details>
<summary><b>⛰️ 06. Slope force</b></summary>

```math
F_s = mg\sin(\theta)
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| F<sub>s</sub> | Slope force | N |
| m | Vehicle mass | kg |
| g | Gravitational acceleration | m/s² |
| θ | Road inclination | rad |

A positive inclination increases the force required to move uphill.

A negative inclination allows gravity to assist the vehicle.

</details>

<details>
<summary><b>🚀 07. Acceleration force</b></summary>

Using Newton's second law of motion,

```math
F_a = ma
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| F<sub>a</sub> | Force associated with acceleration | N |
| m | Vehicle mass | kg |
| a | Vehicle acceleration | m/s² |

This term is included in Drive Lab when the vehicle accelerates or decelerates.

At constant speed, acceleration is zero.

</details>

<details>
<summary><b>🚗 08. Total driving force</b></summary>

```math
F_{total} = F_d + F_r + F_s + F_a
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| F<sub>total</sub> | Required driving force at the wheels | N |
| F<sub>d</sub> | Aerodynamic resistance | N |
| F<sub>r</sub> | Rolling resistance | N |
| F<sub>s</sub> | Slope force | N |
| F<sub>a</sub> | Acceleration force | N |

For the steady-state range calculation, the acceleration force is zero.

</details>

<details>
<summary><b>⚙️ 09. Mechanical power</b></summary>

```math
P_{mech} = F_{total}v
```

```math
v = \frac{u}{3.6}
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| P<sub>mech</sub> | Mechanical power at the wheels | W |
| F<sub>total</sub> | Total driving force | N |
| v | Vehicle ground speed | m/s |
| u | Vehicle ground speed | km/h |

Mechanical power is calculated using the vehicle's speed relative to the road.

</details>

### ⚡ Electrical power and battery model

<details>
<summary><b>⚡ 10. Battery power demand</b></summary>

When mechanical power is positive, the battery supplies energy to the drivetrain and auxiliary systems.

```math
P_{load} = \frac{P_{mech}}{\eta_d} + P_{aux}
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| P<sub>load</sub> | Electrical power demanded at the battery terminals | W |
| P<sub>mech</sub> | Mechanical power | W |
| η<sub>d</sub> | Drivetrain efficiency | — |
| P<sub>aux</sub> | Auxiliary power | W |

Auxiliary power includes the vehicle's base electrical consumption and air conditioning.

| Air conditioning | Additional power |
|---|---:|
| Off | 0 W |
| Low | 750 W |
| Medium | 1,500 W |
| High | 2,500 W |

The base auxiliary power is assumed to be 500 W.

</details>

<details>
<summary><b>♻️ 11. Regenerative braking</b></summary>

When mechanical power becomes negative, part of the available mechanical energy can be recovered.

```math
P_{load} = P_{mech}\eta_{regen} + P_{aux}
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| P<sub>load</sub> | Net electrical power at the battery terminals | W |
| P<sub>mech</sub> | Negative mechanical power | W |
| η<sub>regen</sub> | Regenerative braking efficiency | — |
| P<sub>aux</sub> | Auxiliary power | W |

A negative net electrical power indicates that energy is being returned to the battery.

Some recovered energy may be consumed directly by auxiliary systems.

</details>

<details>
<summary><b>🔌 12. Battery current</b></summary>

The battery is represented by an ideal voltage source connected in series with an internal resistance.

The electrical power delivered at the battery terminals is given by

```math
P_{load} = I(V_{oc}-IR_i)
```

Rearranging the equation gives

```math
R_iI^2-V_{oc}I+P_{load}=0
```

Solving for the lower-current operating solution gives

```math
I = \frac{2P_{load}}{V_{oc}+\sqrt{V_{oc}^{2}-4R_iP_{load}}}
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| I | Battery current | A |
| P<sub>load</sub> | Electrical power at the terminals | W |
| V<sub>oc</sub> | Open-circuit voltage | V |
| R<sub>i</sub> | Internal battery resistance | Ω |

Positive current represents battery discharge, while negative current represents charging.

If the expression inside the square root becomes negative, the requested power exceeds the theoretical limit of the battery model.

</details>

<details>
<summary><b>📉 13. Voltage drop</b></summary>

Using Ohm's law,

```math
\Delta V = IR_i
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| ΔV | Voltage drop across internal resistance | V |
| I | Battery current | A |
| R<sub>i</sub> | Internal battery resistance | Ω |

During discharge, increasing the current increases the internal voltage drop.

</details>

<details>
<summary><b>🔋 14. Terminal voltage</b></summary>

```math
V_t = V_{oc}-\Delta V
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| V<sub>t</sub> | Battery terminal voltage | V |
| V<sub>oc</sub> | Open-circuit voltage | V |
| ΔV | Internal voltage drop | V |

During discharge, terminal voltage decreases as current increases.

During charging, terminal voltage can exceed the open-circuit voltage.

</details>

<details>
<summary><b>🔥 15. Internal heat losses</b></summary>

Electrical energy is dissipated as heat due to the internal resistance of the battery.

```math
P_{loss} = I^2R_i
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| P<sub>loss</sub> | Power dissipated as heat | W |
| I | Battery current | A |
| R<sub>i</sub> | Internal battery resistance | Ω |

Because heat losses depend on the square of the current, doubling the current produces four times the heat loss for the same resistance.

</details>

<details>
<summary><b>⚡ 16. Total battery power</b></summary>

```math
P_{battery} = P_{load}+P_{loss}
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| P<sub>battery</sub> | Rate of energy withdrawal from the battery | W |
| P<sub>load</sub> | Electrical power at the battery terminals | W |
| P<sub>loss</sub> | Internal heat losses | W |

The internal losses increase the energy required during discharge and reduce the energy stored during charging.

</details>

<details>
<summary><b>📊 17. Battery efficiency</b></summary>

During discharge,

```math
\eta_{discharge} =
\frac{P_{load}}{P_{load}+P_{loss}}\times100
```

During charging,

```math
\eta_{charge} =
\frac{|P_{load}|-P_{loss}}{|P_{load}|}\times100
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| η<sub>discharge</sub> | Battery discharge efficiency | % |
| η<sub>charge</sub> | Battery charging efficiency | % |
| P<sub>load</sub> | Electrical terminal power | W |
| P<sub>loss</sub> | Internal heat losses | W |

Efficiency is undefined when no electrical power is being transferred.

</details>

<details>
<summary><b>🔌 18. Maximum theoretical battery power</b></summary>

For a battery with non-zero internal resistance, the maximum theoretical terminal power is

```math
P_{max} = \frac{V_{oc}^2}{4R_i}
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| P<sub>max</sub> | Maximum theoretical terminal power | W |
| V<sub>oc</sub> | Open-circuit voltage | V |
| R<sub>i</sub> | Internal battery resistance | Ω |

This value represents the mathematical limit of the simplified equivalent circuit.

Real electric vehicles have additional current, temperature and battery management restrictions.

</details>

### 🛣️ Energy consumption and driving range

<details>
<summary><b>📉 19. Energy consumption</b></summary>

```math
E_{consumption} = \frac{P_{battery}}{1000u}
```

Energy consumption per 100 km is calculated using

```math
E_{100} = 100E_{consumption}
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| E<sub>consumption</sub> | Energy consumption per kilometre | kWh/km |
| E<sub>100</sub> | Energy consumption per 100 kilometres | kWh/100 km |
| P<sub>battery</sub> | Total battery power | W |
| u | Vehicle speed | km/h |
| 1000 | Conversion factor from watts to kilowatts | — |

These equations apply when vehicle speed is greater than zero.

</details>

<details>
<summary><b>🛣️ 20. Estimated driving range</b></summary>

```math
R = \frac{E_a}{E_{consumption}}
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| R | Estimated driving range | km |
| E<sub>a</sub> | Available battery energy | kWh |
| E<sub>consumption</sub> | Energy consumption | kWh/km |

When energy consumption is zero or negative, a finite driving range cannot be determined from this equation.

</details>

<details>
<summary><b>🏁 21. Real-time driving simulation</b></summary>

Drive Lab updates the vehicle's speed, distance and remaining battery energy at fixed time intervals.

Vehicle acceleration is calculated using

```math
a = \frac{v_{new}-v_{old}}{\Delta t}
```

The distance travelled during each time interval is calculated using the average velocity.

```math
\Delta x = \frac{v_{old}+v_{new}}{2}\Delta t
```

The change in battery energy is calculated using

```math
\Delta E = \frac{P_{battery}\Delta t}{3600000}
```

The remaining battery energy is then updated.

```math
E_{new}=E_{old}-\Delta E
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| a | Vehicle acceleration | m/s² |
| v<sub>old</sub> | Initial velocity | m/s |
| v<sub>new</sub> | Updated velocity | m/s |
| Δt | Simulation time interval (1/30) | s |
| Δx | Distance travelled during the interval | m |
| ΔE | Net energy withdrawn during the interval | kWh |
| P<sub>battery</sub> | Total battery power | W |
| E<sub>old</sub> | Previous battery energy | kWh |
| E<sub>new</sub> | Updated battery energy | kWh |
| 3600000 | Conversion factor from joules to kilowatt-hours | — |

During regenerative braking, a negative change in energy increases the remaining battery charge.

</details>

---

## 📊 Simulation results

### Effect of air conditioning on driving range

I wanted to see how much air conditioning affects driving range and whether it changes the most efficient driving speed.

I ran two simulations using the following conditions.

| Parameter | Value |
|---|---:|
| Battery capacity | 75 kWh |
| Battery charge | 80% |
| Vehicle mass | 1,800 kg |
| Driving speed | 100 km/h |
| Outside temperature | 20°C |
| Road inclination | 0° |
| Wind speed | 0 km/h |
| Drivetrain efficiency | 90% |
| Drag coefficient | 0.23 |
| Frontal area | 2.3 m² |
| Rolling resistance coefficient | 0.010 |
| Base auxiliary power | 500 W |
| Internal battery losses | Disabled |

### Results

| Parameter | AC off | AC medium |
|---|---:|---:|
| Available energy | 60 kWh | 60 kWh |
| AC power | 0 W | 1,500 W |
| Energy consumption (kWh/100 km) | 13.53 | 15.03 |
| Estimated range | 443.3 km | 399.1 km |
| Most efficient speed | 32 km/h | 51 km/h |
| Maximum estimated range | 770.3 km | 528.9 km |

### 🔍 What I noticed

Turning on the air conditioning reduced the estimated range by approximately 10% at 100 km/h.

What I found more interesting was that the most efficient driving speed increased from 32 km/h to 51 km/h.

At 50 km/h, travelling 100 km takes two hours. An air conditioner drawing 1.5 kW consumes 3 kWh during that trip.

At 100 km/h, the same distance takes one hour, reducing the air conditioning energy consumption to 1.5 kWh.

Driving faster reduces the time during which auxiliary systems consume energy. However, aerodynamic drag increases with the square of relative air speed.

The balance between these two effects determines the most efficient driving speed in the simulation.

> [!NOTE]
> These results are based on a theoretical model under constant driving conditions. Internal battery losses were disabled to isolate the effect of air conditioning.

### Comparing 400 V and 800 V battery architectures

One of the questions that interested me while developing the battery model was why some electric vehicles use higher operating voltages.

To investigate this, the same electrical power demand can be applied to two battery architectures.

Assuming an electrical power demand of 80 kW and an internal resistance of 0.05 Ω, the battery model gives the following approximate results.

| Parameter | 400 V | 800 V |
|---|---:|---:|
| Electrical power demand | 80 kW | 80 kW |
| Internal resistance | 0.05 Ω | 0.05 Ω |
| Battery current | 205.27 A | 100.63 A |
| Voltage drop | 10.26 V | 5.03 V |
| Terminal voltage | 389.74 V | 794.97 V |
| Heat losses | 2,106.72 W | 506.35 W |
| Battery efficiency | 97.43% | 99.37% |

### 🔍 What I noticed

For the same electrical power demand, increasing the battery voltage significantly reduces the current.

Since resistive losses are proportional to the square of the current, the higher-voltage configuration dissipates considerably less power as heat in this comparison.

This helped me understand the relationship between voltage, current and power losses in electrical systems.

> [!NOTE]
> Both configurations use the same assumed internal resistance to isolate the effect of voltage. Actual battery packs may have different internal resistances, cell arrangements and operating limits.

---

## 💻 Running the simulator

### 1. Download the project

Click **Code → Download ZIP** and extract the folder.

Alternatively, clone the repository using Git.

```bash
git clone https://github.com/mario-khazenmerhej/EV-Driving-Energy-Simulator.git
```

```bash
cd EV-Driving-Energy-Simulator
```

### 2. Install the dependencies

Make sure Python is installed, then open a terminal inside the project folder and run the following command.

```bash
python -m pip install -r requirements.txt
```

### 3. Launch the simulator

```bash
python -m streamlit run app.py --server.address 127.0.0.1
```

The simulator should open automatically in your browser.

If it doesn't, open [http://localhost:8501](http://localhost:8501).

---

## 📂 Project structure

| File | Purpose |
|---|---|
| `app.py` | Main Streamlit application, interactive dashboard, driving simulation, graphs and animations. |
| `physics.py` | Mathematical equations, vehicle dynamics and battery calculations. |
| `requirements.txt` | Python dependencies required to run the application. |
| `README.md` | Project documentation, mathematical model and simulation results. |

I separated the physics calculations from the main application to make the code easier to understand, test and modify.

Python handles the physical calculations and generates the data used by the simulator. The interface also uses embedded HTML, CSS and JavaScript to handle interactive controls, animations and real-time calculations in the browser.

---

## ⚠️ Limitations

The simulator uses a simplified mathematical model and makes several assumptions.

| Parameter | Limitation |
|---|---|
| Vehicle specifications | Some parameters are estimated when exact manufacturer data is unavailable. |
| Driving range | Assumes constant driving conditions and speed for the range calculation. |
| Acceleration | Uses a selected acceleration rate without a complete motor torque or traction model. |
| Road inclination | Remains constant during a manual driving session unless the setup is changed. |
| Temperature | Affects air density without modeling temperature-dependent battery chemistry. |
| Wind | Considers longitudinal headwind and tailwind without crosswind effects. |
| Battery voltage | Uses a constant open-circuit voltage for each selected configuration. |
| Internal resistance | Assumes a constant resistance regardless of temperature and battery charge. |
| Battery degradation | Does not account for ageing or capacity loss over time. |
| Thermal behaviour | Calculates heat generation without simulating battery temperature or cooling systems. |
| Drivetrain efficiency | Remains constant regardless of motor speed and torque. |
| Regenerative braking | Uses a fixed recovery efficiency and simplified battery charging limits. |
| Air conditioning | Uses a constant power draw for each intensity level. |
| Weather effects | Rain and snowfall are visual effects and do not modify tyre resistance or road traction. |
| Traffic | Does not include real-world traffic or standardized driving cycles. |
| Vehicle animation | Uses simplified illustrations based on vehicle dimensions and body characteristics. |

> [!IMPORTANT]
> This project was developed for educational purposes. The simulation results are based on theoretical calculations and have not been experimentally validated against real-world vehicle measurements.

---
