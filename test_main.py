
import pytest
from userStat import display_statistics


@pytest.mark.parametrize("health", [100, 80, 50, 25, 10])
def test_health(capsys, health):
    display_statistics(health, 80, 20, 50, 45)
    output = capsys.readouterr().out
    assert f"Health: {health}" in output


@pytest.mark.parametrize("oxygen", [80, 70, 45, 8])
def test_oxygen(capsys, oxygen):
    display_statistics(100, oxygen, 20, 50, 45)
    output = capsys.readouterr().out
    assert f"Oxygen: {oxygen}" in output


@pytest.mark.parametrize("power", [20, 40, 50, 100])
def test_power(capsys, power):
    display_statistics(100, 80, power, 50, 45)
    output = capsys.readouterr().out
    assert f"Power: {power}" in output


@pytest.mark.parametrize("points", [0, 10, 25, 50, 100])
def test_survivalPoints(capsys, points):
    display_statistics(100, 80, 20, points, 45)
    output = capsys.readouterr().out
    assert f"Survival Points: {points}" in output


@pytest.mark.parametrize("time", [45, 30, 15, 5, 1])
def test_timeRemaining(capsys, time):
    display_statistics(100, 80, 20, 50, time)
    output = capsys.readouterr().out
    assert f"Time Remaining: {time}" in output
