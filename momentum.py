import turtle as trtl
import random as rd
import math
import time

screen = trtl.Screen()
screen.setup(800, 600)
screen.bgcolor("black")
screen.title("Coulomb's Law & Momentum Simulator")
screen.tracer(0)

pen = trtl.Turtle()
pen.hideturtle()
pen.penup()
pen.speed(0)

com_pen = trtl.Turtle()
com_pen.shape("circle")
com_pen.color("yellow")
com_pen.shapesize(0.5)
com_pen.penup()
com_pen.speed(0)

text_pen = trtl.Turtle()
text_pen.hideturtle()
text_pen.color("white")
text_pen.penup()
text_pen.goto(-390, 270)

k = 900.0
mass = 1.0
dt = 1 / 120
e = 0.2

e_field_on = False
e_field_strength = 200.0

blob_list = []

def blob(charge, radius, position, velocity, acceleration, mass):
    return [charge, radius, position, velocity, acceleration, mass]

def force(charge1, charge2, distance):
    return -1 * k * charge1 * charge2 / (distance ** 2)

def toggle_e_field():
    global e_field_on
    e_field_on = not e_field_on

screen.listen()
screen.onkeypress(toggle_e_field, "space")

# if i < num_particles / 2:
#         charge = 1
#     else:
#         charge = -1

# charge = rd.choice([1, -1])

num_particles = 200
for i in range(num_particles):
    radius = 5
    if i < num_particles / 2:
        charge = 1
    else:
        charge = -1
    acceleration = [0, 0]
    velocity = [rd.uniform(-30, 30), rd.uniform(-30, 30)]

    while True:
        position = [rd.randint(-380, 380), rd.randint(-280, 280)]
        is_overlapping = False
        for other_particle in blob_list:
            other_pos = other_particle[2]
            other_rad = other_particle[1]
            dist_x = position[0] - other_pos[0]
            dist_y = position[1] - other_pos[1]
            distance = math.sqrt(dist_x ** 2 + dist_y ** 2)
            if distance < radius + other_rad:
                is_overlapping = True
                break
        if not is_overlapping:
            break
    blob_list.append(blob(charge, radius, position, velocity, acceleration, mass))

while True:

    for i in range(len(blob_list)):
        sum_x = 0
        sum_y = 0
        for j in range(len(blob_list)):
            if i == j:
                continue

            p1 = blob_list[i]
            p2 = blob_list[j]
            x1, y1 = p1[2]
            x2, y2 = p2[2]

            distance_x = x2 - x1
            distance_y = y2 - y1
            distance = math.sqrt(distance_x ** 2 + distance_y ** 2) + 1e-6
            theta = math.atan2(distance_y, distance_x)

            charge_i = p1[0]
            charge_j = p2[0]

            F = force(charge_i, charge_j, distance)
            sum_x += F * math.cos(theta)
            sum_y += F * math.sin(theta)

        if e_field_on:
            charge_i = blob_list[i][0]
            e_force_y = charge_i * e_field_strength
            sum_y += e_force_y

        blob_list[i][4] = [sum_x / mass, sum_y / mass]

    for i in range(len(blob_list)):
        for j in range(i + 1, len(blob_list)):
            p1 = blob_list[i]
            p2 = blob_list[j]
            pos1, pos2 = p1[2], p2[2]
            vel1, vel2 = p1[3], p2[3]
            m1, m2 = p1[5], p2[5]
            r1, r2 = p1[1], p2[1]

            dist_x = pos2[0] - pos1[0]
            dist_y = pos2[1] - pos1[1]
            distance = math.sqrt(dist_x ** 2 + dist_y ** 2)

            if distance < r1 + r2:
                p1[4] = [0, 0]
                p2[4] = [0, 0]

                nx = dist_x / distance
                ny = dist_y / distance
                tx = -ny
                ty = nx

                v1n = vel1[0] * nx + vel1[1] * ny
                v1t = vel1[0] * tx + vel1[1] * ty
                v2n = vel2[0] * nx + vel2[1] * ny
                v2t = vel2[0] * tx + vel2[1] * ty

                v1n_final = (v1n * (m1 - e * m2) + v2n * m2 * (1 + e)) / (m1 + m2)
                v2n_final = (v1n * m1 * (1 + e) + v2n * (m2 - e * m1)) / (m1 + m2)

                v1n_vec = [v1n_final * nx, v1n_final * ny]
                v2n_vec = [v2n_final * nx, v2n_final * ny]
                v1t_vec = [v1t * tx, v1t * ty]
                v2t_vec = [v2t * tx, v2t * ty]

                p1[3] = [v1n_vec[0] + v1t_vec[0], v1n_vec[1] + v1t_vec[1]]
                p2[3] = [v2n_vec[0] + v2t_vec[0], v2n_vec[1] + v2t_vec[1]]

                overlap = (r1 + r2) - distance
                p1[2][0] -= overlap / 2 * nx
                p1[2][1] -= overlap / 2 * ny
                p2[2][0] += overlap / 2 * nx
                p2[2][1] += overlap / 2 * ny

    for particle in blob_list:
        acc_x, acc_y = particle[4]
        vel_x, vel_y = particle[3]
        pos_x, pos_y = particle[2]

        vel_x += acc_x * dt
        vel_y += acc_y * dt
        pos_x += vel_x * dt
        pos_y += vel_y * dt

        particle[3] = [vel_x, vel_y]
        particle[2] = [pos_x, pos_y]

    pen.clear()
    for particle in blob_list:
        pos_x, pos_y = particle[2]
        particle_charge = particle[0]
        pen.goto(pos_x, pos_y)
        pen.pencolor("red" if particle_charge > 0 else "blue")
        pen.dot(10)

    total_mass = 0
    total_mass_x = 0
    total_mass_y = 0

    total_acceleration_x = 0
    total_acceleration_y = 0

    for particle in blob_list:
        m = particle[5]
        pos_x, pos_y = particle[2]
        acc_x, acc_y = particle[4]

        total_mass += m
        total_mass_x += m * pos_x
        total_mass_y += m * pos_y

        total_acceleration_x += m * acc_x
        total_acceleration_y += m * acc_y

    com_x = total_mass_x / total_mass
    com_y = total_mass_y / total_mass

    com_ax = total_acceleration_x / total_mass
    com_ay = total_acceleration_y / total_mass

    com_pen.goto(com_x, com_y)

    text_pen.clear()
    e_field_status = "ON" if e_field_on else "OFF"
    text_pen.write(
        f"Center of Mass (Pos): ({com_x:.1f}, {com_y:.1f})\n"
        f"Center of Mass (Accel): ({com_ax:.1f}, {com_ay:.1f})\n"
        f"E-Field: {e_field_status} (Press Spacebar)",
        align="left", font=("Arial", 12, "normal")
    )

    screen.update()
    time.sleep(1 / 240)

screen.mainloop()