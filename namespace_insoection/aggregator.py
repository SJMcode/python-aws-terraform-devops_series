"""Metrics aggregator demonstrating import styles, namespaces, and function dispatch."""

from transforms import to_mb
from transforms import to_gb as gigabytes
import transforms

# First-class function dispatch table (functions stored without parentheses)
METRIC_REGISTRY = {
    "memory_mb": to_mb,
    "memory_gb": gigabytes,
    "cpu_pct": transforms.to_percentage,
}


def inspect_namespaces() -> None:
    """Print user-defined global symbols and local function symbols."""
    local_flag = "diagnostic_active"

    # Filter out Python's internal dunder keys (__name__, __builtins__, etc.) for readability
    user_globals = [k for k in globals().keys() if not k.startswith("__")]
    function_locals = list(locals().keys())

    print("=== Namespace Inspection ===")
    print("User Globals:", user_globals)
    print("Function Locals:", function_locals)
    print()


def process_metrics() -> None:
    """Transform raw system metrics using the METRIC_REGISTRY dispatch table."""
    bytes_memory = 1073741824
    used_cpu = 4
    total_cpu = 16

    mem_mb = METRIC_REGISTRY["memory_mb"](bytes_memory)
    mem_gb = METRIC_REGISTRY["memory_gb"](bytes_memory)
    cpu_pct = METRIC_REGISTRY["cpu_pct"](used_cpu, total_cpu)

    print("=== Transformed System Metrics ===")
    print(f"Memory (MB): {mem_mb:.2f} MB")
    print(f"Memory (GB): {mem_gb:.2f} GB")
    print(f"CPU Usage:   {cpu_pct:.1f}%")


if __name__ == "__main__":
    inspect_namespaces()
    process_metrics()
