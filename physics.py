import math

GRAVITY = 9.81
AIR_PRESSURE = 101325
GAS_CONSTANT = 287.05


def calculate_energy(battery_capacity, battery_percentage):
    available_energy = battery_capacity * (battery_percentage / 100)
    return available_energy


def calculate_air_density(temperature):
    kelvin = temperature + 273.15
    air_density = AIR_PRESSURE / (GAS_CONSTANT * kelvin)
    return air_density


def calculate_relative_velocity(speed, wind_speed=0):
    relative_velocity = (speed - wind_speed) / 3.6
    return relative_velocity


def calculate_drag(air_density, drag_coefficient, frontal_area, speed, wind_speed=0):
    relative_velocity = calculate_relative_velocity(speed, wind_speed)
    drag_force = 0.5 * air_density * drag_coefficient * frontal_area * relative_velocity * abs(relative_velocity)
    return drag_force


def calculate_rolling_resistance(mass, rolling_coefficient, angle):
    angle_rad = math.radians(angle)
    rolling_force = rolling_coefficient * mass * GRAVITY * math.cos(angle_rad)
    return rolling_force


def calculate_slope_force(mass, angle):
    angle_rad = math.radians(angle)
    slope_force = mass * GRAVITY * math.sin(angle_rad)
    return slope_force


def calculate_total_force(drag_force, rolling_force, slope_force):
    total_force = drag_force + rolling_force + slope_force
    return total_force


def calculate_mechanical_power(total_force, speed):
    velocity = speed / 3.6
    mechanical_power = total_force * velocity
    return mechanical_power


def calculate_battery_power(mechanical_power, efficiency, regen_efficiency, auxiliary_power):
    if mechanical_power >= 0:
        battery_power = mechanical_power / efficiency
    else:
        battery_power = mechanical_power * regen_efficiency

    return battery_power + auxiliary_power


def calculate_consumption(battery_power, speed):
    power_kw = battery_power / 1000
    consumption = power_kw / speed
    return consumption


def calculate_range(available_energy, consumption):
    if consumption <= 0:
        return None

    driving_range = available_energy / consumption
    return driving_range


def calculate_battery_current(battery_power, voltage, internal_resistance):

    if voltage <= 0:
        raise ValueError("Voltage must be positive")

    if internal_resistance < 0:
        raise ValueError("Internal resistance cannot be negative")

    discriminant = voltage**2 - 4 * internal_resistance * battery_power

    if discriminant < 0:
        return None

    battery_current = (2 * battery_power) / (voltage + math.sqrt(discriminant))

    return battery_current


def calculate_voltage_drop(battery_current, internal_resistance):

    voltage_drop = battery_current * internal_resistance

    return voltage_drop


def calculate_terminal_voltage(voltage, voltage_drop):

    terminal_voltage = voltage - voltage_drop

    return terminal_voltage


def calculate_heat_losses(battery_current, internal_resistance):

    heat_losses = battery_current**2 * internal_resistance

    return heat_losses


def calculate_total_battery_power(battery_power, heat_losses):

    total_battery_power = battery_power + heat_losses

    return total_battery_power


def calculate_battery_efficiency(battery_power, heat_losses):

    if battery_power > 0:

        battery_efficiency = battery_power / (battery_power + heat_losses) * 100

    elif battery_power < 0:

        battery_efficiency = (abs(battery_power) - heat_losses) / abs(battery_power) * 100

    else:

        return None

    return battery_efficiency


def calculate_maximum_power(voltage, internal_resistance):

    if voltage <= 0:
        raise ValueError("Voltage must be positive")

    if internal_resistance < 0:
        raise ValueError("Internal resistance cannot be negative")

    if internal_resistance == 0:
        return math.inf

    maximum_power = voltage**2 / (4 * internal_resistance)

    return maximum_power
