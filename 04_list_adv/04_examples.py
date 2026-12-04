import winsound  # Standard library, csak Windows alatt.
from time import perf_counter
import dis


def compare(size):
    # For ciklus + append
    start = perf_counter()
    numbers = []
    for number in range(size):
        numbers.append(number * 2)
    append_time = perf_counter() - start

    # A régi lista felszabadítását nem mérjük.
    del numbers

    # List comprehension: ugyanazokat az értékeket állítjuk elő.
    start = perf_counter()
    numbers = [number * 2 for number in range(size)]
    comprehension_time = perf_counter() - start

    print(f"\n{size:_} elem:")
    print(f"For + append:  {append_time * 1000:.3f} ms")
    print(f"Comprehension: {comprehension_time * 1000:.3f} ms")


# Egyszeri szemléltető mérés: az idő futásonként változhat.
for size in (100_000, 1_000_000):
    compare(size)

winsound.Beep(880, 200)  # 880 Hz, 200 milliszekundum.


dis.dis("temperature > 30 or humidity < 70 and not rain")
