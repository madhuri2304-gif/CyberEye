
import psutil


def get_system_stats():

    # Get CPU usage percentage
    cpu_usage = psutil.cpu_percent(interval=None)

    # Get RAM information
    memory = psutil.virtual_memory()

    ram_usage = memory.percent
    ram_used = memory.used / (1024 ** 3)
    ram_total = memory.total / (1024 ** 3)

    return {
        "cpu": cpu_usage,
        "ram": ram_usage,
        "ram_used": ram_used,
        "ram_total": ram_total
    }
