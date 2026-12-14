def create_slicer(thickness: float):
    def slicer(items):
        return [f"{item}_sliced_{thickness}mm" for item in items]
    slicer.name = f"slice_{thickness}mm"
    return slicer

def create_marinator(sauce: str):
    def marinator(items):
        return [f"{item}_in_{sauce}" for item in items]

    marinator.name = f"marinate_{sauce}"
    return marinator

def create_heater(temperature: int):
    def heater(items):
        return [f"{item}_heated_{temperature}C" for item in items]

    heater.name = f"heat_{temperature}C"
    return heater

def create_pipeline(operations):
    op_list = list(operations)
    def pipeline_func(items):
        current = list(items)
        for op in op_list:
            current = op(current)
        return current
    op_names = " -> ".join(getattr(op, "name", getattr(op, "__name__", str(op))) for op in op_list)
    pipeline_func.name = f"pipeline({op_names})"
    return pipeline_func