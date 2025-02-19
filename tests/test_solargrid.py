from conftest import run_notebook

NB = "solargrid_energy_monitor.ipynb"


def stations(*capacities):
    inputs = []
    for i, c in enumerate(capacities):
        inputs += [f"S{i + 1}", *map(str, c if isinstance(c, list) else [c])]
    return run_notebook(NB, inputs)


def readings(out):
    rows = []
    for line in out.splitlines():
        parts = line.split(None, 2)
        if len(parts) == 3 and parts[0].isdigit() and len(parts[0]) == 1:
            rows.append((int(parts[0]), float(parts[1]), parts[2]))
    return rows


def totals(out):
    t = [float(l.split(":")[1].split()[0]) for l in out.splitlines() if l.startswith("Total Energy")]
    a = [float(l.split(":")[1].split()[0]) for l in out.splitlines() if l.startswith("Average Energy")]
    return list(zip(t, a))


def test_capacity_8():
    out = stations(8, 1, 1)
    rows = readings(out)[:5]
    assert [r[1] for r in rows] == [8, 16, 24, 32, 40]
    assert [r[2] for r in rows] == ["Low Generation", "Low Generation", "Moderate Generation",
                                    "Moderate Generation", "Moderate Generation"]
    assert totals(out)[0] == (120.0, 24.0)


def test_50_is_high():
    out = stations(12.5, 1, 1)
    assert readings(out)[3] == (4, 50.0, "High Generation")
    assert totals(out)[0] == (187.5, 37.5)


def test_20_is_moderate():
    assert readings(stations(20, 1, 1))[0] == (1, 20.0, "Moderate Generation")


def test_capacity_validated():
    out = stations([0, -3, 8], 1, 1)
    assert out.count("Invalid capacity! Enter a positive value.") == 2
    assert totals(out)[0] == (120.0, 24.0)


def test_totals_reset_per_station():
    out = stations(8, 1, 2)
    assert totals(out) == [(120.0, 24.0), (15.0, 3.0), (30.0, 6.0)]
    assert "END OF MONITORING" in out
