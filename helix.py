

def helix_script(
        name: str,
        final_radius: float,
        z_start: float,
        z_end: float,
        pitch: float,
        tool_diameter: float,
        thread_depth: float = 0.0,
        is_inside: bool = True,
        x0: float = 0.0,
        y0: float = 0.0,
        start_angle_deg: float = 0.0,
        lead_in: float = 0.0,
        lead_out: float = 0.0,
        tool_no: int | None = None,
        passes: int = 1,
        feed: int = 100,
        rapid: int | None = None,
        spindle: int = 2000,
        z_safe: float | None = None,
        initial_radius: float | None = None,
        left_hand: bool = False
):

    name = name.upper()

    if passes < 1:
        raise ValueError(f"Number of passes must be greater than 0")

    if passes > 1 and (initial_radius is None or thread_depth <= 0):
        raise ValueError("Need an initial radius or thread depth when doing multiple passes")

    # If no initial radius specified, use the thread depth
    if initial_radius is None:
        if thread_depth > 0:
            if is_inside:
                initial_radius = final_radius - thread_depth * (passes - 1) / passes
            else:
                initial_radius = final_radius + thread_depth * (passes - 1) / passes

        else:
            # passes must be 1, else there would have been an error
            initial_radius = final_radius


    if rapid is None:
        rapid = feed

    if z_safe is None:
        z_safe = z_start + 10

    if is_inside:
        correction_amount = - tool_diameter / 2 + thread_depth
    else:
        correction_amount = tool_diameter / 2 - thread_depth

    # Work out radii for multiple passes
    initial_corrected_radius = initial_radius - correction_amount
    final_corrected_radius = final_radius - correction_amount
    radii = np.linspace(initial_corrected_radius, final_corrected_radius, passes)

    turns = (z_end - z_start) / pitch

    start_on_radius = math.sin(math.radians(start_angle_deg)), math.cos(math.radians(start_angle_deg))

    if left_hand:
        lead_in_direction = -math.cos(math.radians(start_angle_deg)), math.sin(math.radians(start_angle_deg))
    else:
        lead_in_direction = math.cos(math.radians(start_angle_deg)), -math.sin(math.radians(start_angle_deg))

    end_angle_deg = (start_angle_deg + turns * 360 * (-1 if left_hand else 1)) % 360
    if left_hand:
        lead_out_direction = -math.cos(math.radians(end_angle_deg)), math.sin(math.radians(end_angle_deg))
    else:
        lead_out_direction = math.cos(math.radians(end_angle_deg)), -math.sin(math.radians(end_angle_deg))



    with open(name+".H", 'w') as file:

        # Header
        file.write(f"BEGIN PGM {name} MM\n")

        # Tool call
        if tool_no is not None:
            file.write(f"TOOL CALL {tool_no} Z S{spindle}\n")

        for radius in radii:

            # Move to starting position


        # Footer
        file.write(f"END PGM {name} MM")