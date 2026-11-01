def convert_to_meters(feet: int, inches: int) -> float:
    """Convert feet and inches to meters."""
    return (feet * 0.3048) + (inches * 0.0254)